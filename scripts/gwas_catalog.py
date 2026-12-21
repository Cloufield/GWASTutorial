"""Pinned BBJ Japanese GWAS Catalog downloads and GRCh37 allele-aware joins."""
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass
import gzip
from http.client import HTTPException
import math
import os
from pathlib import Path
import shutil
import sys
from tempfile import TemporaryDirectory
import time
from urllib.request import Request, urlopen

from prepare_data import SAMPLE, BBJ, checksum
from dataset_registry import BBJ_STUDIES, RESOURCES

HM3 = RESOURCES["hm3"]["file"]
HM3_URL = RESOURCES["hm3"]["source"]
HM3_HASH = RESOURCES["hm3"]["sha256"]
HEADER = (b"chromosome base_pair_location effect_allele other_allele effect_allele_frequency "
          b"beta standard_error p_value variant_id")
LDSC = "SNP CHR POS A1 A2 EAF BETA SE P N"
CHUNK = 8 * 1024 * 1024


@dataclass(frozen=True)
class Study:
    accession: str
    n: int
    size: int
    md5: str
    filename: str
    url: str


STUDIES = {
    trait: Study(row["accession"], row["n"], row["size"], row["md5"], row["file"], row["url"])
    for trait, row in BBJ_STUDIES.items()
}


def download_ranges(url, dest, total):
    """Retry interrupted ranges without restarting a half-gigabyte download."""
    def fetch(start):
        part = dest.parent / str(start)
        end = min(start + CHUNK, total)
        for attempt in range(12):
            offset = start + (part.stat().st_size if part.exists() else 0)
            if offset == end:
                return part
            request = Request(url, headers={"Range": f"bytes={offset}-{end-1}"})
            try:
                with urlopen(request, timeout=45) as response:
                    expected = f"bytes {offset}-{end-1}/{total}"
                    if response.status != 206 or response.getheader("Content-Range") != expected:
                        raise ValueError(f"Unexpected range response for {url}")
                    with part.open("ab") as out:
                        shutil.copyfileobj(response, out, 65536)
                if part.stat().st_size == end - start:
                    return part
                raise OSError("Incomplete byte range")
            except (OSError, HTTPException) as exc:
                if attempt == 11 or getattr(exc, "code", None) in (403, 404):
                    raise OSError(f"Download failed at byte {offset} of {url}: {exc}") from exc
                time.sleep(60 if getattr(exc, "code", None) == 429 else min(1 + attempt, 5))

    with ThreadPoolExecutor(max_workers=4) as pool, dest.open("wb") as out:
        for part in pool.map(fetch, range(0, total, CHUNK)):
            with part.open("rb") as stream:
                shutil.copyfileobj(stream, out)


def cached(path, url, digest, offline, size=None):
    if path.exists():
        checksum(path, digest)
    elif offline:
        raise FileNotFoundError(f"Supply {path} from {url} for offline use")
    else:
        print(f"Downloading {url}", file=sys.stderr)
        path.parent.mkdir(parents=True, exist_ok=True)
        with TemporaryDirectory(dir=path.parent) as tmp:
            candidate = Path(tmp) / path.name
            if size is None:
                with urlopen(url, timeout=90) as response, candidate.open("wb") as out:
                    shutil.copyfileobj(response, out)
            else:
                download_ranges(url, candidate, size)
            checksum(candidate, digest)
            candidate.replace(path)
    return path


AUTOSOMES = {str(i).encode() for i in range(1, 23)}
PAIRS = {b"AC", b"AG", b"CT", b"GT"}


def key(chrom, pos, a, b):
    pair = a + b if a < b else b + a
    if (chrom in AUTOSOMES and len(a) == len(b) == 1 and pair in PAIRS
            and pos.isdigit() and int(pos) > 0):
        return chrom, pos, pair
    return None


def reference(path, bim):
    lookup, seen = {}, set()
    with (path.open("rb") if bim else gzip.open(path)) as stream:
        if not bim and next(stream, b"").split() != b"rsid A1 A2 #CHROM POS".split():
            raise ValueError("Unexpected HapMap3 header")
        for line in stream:
            if bim:
                chrom, marker, _, pos, a, b = line.split()
            else:
                marker, a, b, chrom, pos = line.split()
                if not marker.startswith(b"rs") or not marker[2:].isdigit():
                    continue
            if marker in seen:
                raise ValueError(f"Duplicate marker {marker!r} in {path}")
            seen.add(marker)
            k = key(chrom, pos, a, b)
            if k:
                lookup[k] = None if k in lookup else marker
    return lookup


def convert(raw, study, ref, dest, *, bim=False, t2d=False):
    lookup = reference(ref, bim)
    n = str(study.n).encode()
    matches = {}
    with gzip.open(raw) as stream:
        if next(stream, b"").split() != HEADER.split():
            raise ValueError(f"Unexpected Catalog header in {raw}")
        for line in stream:
            chrom, pos, ea, oa, freq, beta, se, p, _ = line.split(b"\t")
            k = key(chrom, pos, ea, oa)
            if k not in lookup:
                continue
            marker = lookup[k]
            if marker is None:
                matches.pop(k, None)
                continue
            lookup[k] = None  # A second occurrence invalidates both records.
            try:
                if not (0 <= float(freq) <= 1 and math.isfinite(float(beta))
                        and 0 < float(se) < math.inf and 0 < float(p) <= 1):
                    continue
            except ValueError:
                continue
            fields = ((chrom, pos, marker, oa, ea, freq, n, beta, se, p) if t2d else
                      (marker, chrom, pos, ea, oa, freq, beta, se, p, n))
            matches[k] = b"\t".join(fields) + b"\n"
    if not matches:
        raise ValueError(f"No usable GRCh37 matches between {raw} and {ref}")
    with TemporaryDirectory(dir=dest.parent) as tmp:
        candidate = Path(tmp) / dest.name
        with gzip.open(candidate, "wb", compresslevel=2) as out:
            out.write(b"\t".join((BBJ if t2d else LDSC).encode().split()) + b"\n")
            out.writelines(matches.values())
        candidate.replace(dest)
    print(f"{dest}: {len(matches):,} unique autosomal SNVs matched to {ref}", file=sys.stderr)


def prepare(task, offline):
    root = Path(os.environ.get("GWAS_CATALOG_DIR", Path(__file__).resolve().parents[1] / ".gwas-data"))
    panels = {"t2d": Path("../04_Data_QC/sample_data.clean.bim"),
              "smr": Path("../01_Dataset") / (SAMPLE + ".bim")}
    ref = panels.get(task)
    if ref is None:
        ref = cached(root / HM3, HM3_URL, HM3_HASH, offline)
    elif not ref.is_file():
        raise FileNotFoundError(f"Prepare {ref} before running {task}")
    traits = {"lipids": ("HDLC", "LDLC"), "ra": ("RA",), "catalog": STUDIES}.get(task, ("T2D",))
    for trait in traits:
        study = STUDIES[trait]
        raw = cached(root / study.filename, study.url, study.md5, offline, study.size)
        if task != "catalog":
            dest = Path(f"{study.accession}.{trait}.tsv.gz")
            convert(raw, study, ref, dest, bim=task in panels, t2d=trait == "T2D")

# Correction 2026-12-21 Pin BBJ studies and preserve the Catalog effect allele during conversion.
# Correction 2026-12-21 Load the BBJ releases and GRCh37 map from datasets.yml.
