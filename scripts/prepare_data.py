"""Prepare tutorial inputs in the current chapter directory. Python 3.10+."""
import argparse
from contextlib import contextmanager
import filecmp
import gzip
import hashlib
import math
from pathlib import Path
import shutil
import subprocess
import sys
import tarfile
import tempfile
import zipfile

from dataset_registry import BBJ_STUDIES, REGISTRY, RESOURCES

SAMPLE = Path(RESOURCES["sample"]["file"]).stem
SAMPLE_HASH = RESOURCES["sample"]["sha256"]
T2D = BBJ_STUDIES["T2D"]["accession"] + ".T2D.tsv.gz"
BBJ = "CHR POS SNPID Allele1 Allele2 AF_Allele2 N BETA SE p.value"
KOGES = "rsids alt ref beta sebeta af pval"


def checksum(path, expected):
    digest = hashlib.new("sha256" if len(expected) == 64 else "md5", usedforsecurity=False)
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            digest.update(chunk)
    if digest.hexdigest() != expected:
        raise ValueError(f"{path.name}: checksum mismatch, expected {expected}")


@contextmanager
def source(name, url, offline):
    """Publish only after the caller has checked the entire candidate."""
    path = Path(name)
    if path.exists():
        yield path
        return
    if offline:
        raise FileNotFoundError(f"Supply {path.absolute()} for offline use")
    with tempfile.TemporaryDirectory(dir=".") as tmp:
        candidate = Path(tmp) / path.name
        print(f"Downloading {path.name}", file=sys.stderr)
        subprocess.run(["curl", "-fsSL", "--proto", "=https", "--connect-timeout", "12",
                        "--max-time", "3600", "--speed-time", "60", "--speed-limit", "1024",
                        "--retry", "1", "-o", str(candidate), url], check=True)
        yield candidate
        candidate.rename(path)


def copy(stream, dest):
    dest.parent.mkdir(parents=True, exist_ok=True)
    with stream, dest.open("xb") as out:
        shutil.copyfileobj(stream, out)


def install_files(staged, files):
    for dest in files:
        if dest.exists() and not filecmp.cmp(staged / dest, dest, shallow=False):
            raise ValueError(f"{dest} differs from archive. Move it aside before retrying.")
    for dest in files:
        if not dest.exists():
            dest.parent.mkdir(parents=True, exist_ok=True)
            (staged / dest).rename(dest)


def sample(offline):
    name = RESOURCES["sample"]["file"]
    url = RESOURCES["sample"]["url"].format(file=name)
    with tempfile.TemporaryDirectory(dir=".") as tmp, source(name, url, offline) as path:
        checksum(path, SAMPLE_HASH)
        outputs = [Path(f"{SAMPLE}.{ext}") for ext in ("bed", "bim", "fam")]
        with zipfile.ZipFile(path) as archive:
            for dest in outputs:
                copy(archive.open(f"{SAMPLE}/{dest}"), Path(tmp) / dest)
        install_files(Path(tmp), outputs)


def rows(path, required, *, coordinates_first=False):
    """Read through gzip EOF to check CRC. Reject duplicate columns and ragged rows."""
    with gzip.open(path, "rt", encoding="utf-8-sig") as f:
        header = next(f, "").strip().lstrip("#").split()
        missing = set(required.split()) - set(header)
        if missing or len(set(header)) != len(header):
            raise ValueError(f"{path.name}: missing {sorted(missing)} or duplicate columns")
        if coordinates_first and header[:2] != ["CHR", "POS"]:
            raise ValueError("Expected CHR POS first for SMR")
        count = 0
        for count, line in enumerate(f, 1):
            fields = line.split()
            if len(fields) != len(header):
                raise ValueError(f"{path.name} line {count + 1}: wrong number of columns")
            yield dict(zip(header, fields))
        if not count:
            raise ValueError(f"{path.name}: no data rows")


def number(value, low=-math.inf, high=math.inf):
    x = float(value)
    if not math.isfinite(x) or not low <= x <= high:
        raise ValueError(f"Out of range: {value}")
    return x


def check_koges(path):
    for r in rows(path, KOGES):
        number(r["beta"])
        number(r["pval"], 0, 1)
        number(r["af"], 0, 1)
        if number(r["sebeta"]) <= 0 or r["alt"] == r["ref"]:
            raise ValueError(f"Check KoGES row {r['rsids']}")


@contextmanager
def compressed_tar(path):
    # Tar readers can stop at the end marker before gzip checks the trailer.
    with gzip.open(path, "rb") as stream:
        with tarfile.open(fileobj=stream, mode="r|") as archive:
            yield archive
        while stream.read(1024 * 1024):
            pass


def mqtl_prefix(folder):
    files = [p for p in folder.rglob("*") if p.suffix in (".besd", ".esi", ".epi")]
    if (len(files) != 3 or len({p.with_suffix("") for p in files}) != 1
            or any(not p.is_file() or not p.stat().st_size for p in files)):
        raise ValueError(f"{folder}: expected one nonempty BESD/ESI/EPI set")
    return files[0].with_suffix("")


def mqtl(offline):
    folder = Path("EAS_mQTL")
    if not folder.exists():
        resource = RESOURCES["mqtl"]
        with tempfile.TemporaryDirectory(dir=".") as tmp, source(resource["file"], resource["url"], offline) as path:
            stage = Path(tmp) / "EAS"
            with compressed_tar(path) as archive:
                for m in archive:
                    if m.isfile() and Path(m.name).suffix in (".besd", ".esi", ".epi"):
                        copy(archive.extractfile(m), stage / Path(m.name).name)
            mqtl_prefix(stage)
            stage.rename(folder)
    print(mqtl_prefix(folder).resolve())


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("task", choices=["sample", "lipids", "ra", "t2d", "mr", "smr", "catalog", "mqtl", "references"])
    parser.add_argument("--offline", action="store_true")
    args = parser.parse_args()
    if args.task == "sample":
        sample(args.offline)
    elif args.task in ("catalog", "lipids", "ra", "t2d", "mr", "smr"):
        from gwas_catalog import prepare
        prepare(args.task, args.offline)
        if args.task == "mr":
            resource = REGISTRY["koges"]
            with source(resource["file"], resource["url"], args.offline) as path:
                check_koges(path)
    elif args.task == "mqtl":
        mqtl(args.offline)
    else:
        from references import prepare
        prepare(args.offline)


if __name__ == "__main__":
    try:
        main()
    except (ValueError, OSError, EOFError, KeyError, tarfile.TarError,
            zipfile.BadZipFile, subprocess.CalledProcessError) as error:
        sys.exit(f"{error}\nCheck the chapter's input names and release. Move any bad file "
                 "aside, supply the original locally and retry with --offline.")

# Correction 2026-12-21 Validate staged and offline inputs before analysis.
# Correction 2026-12-21 Use the GWAS Catalog cache for all four BBJ traits.
# Correction 2026-12-21 Resolve sample, KoGES and mQTL sources from datasets.yml.
