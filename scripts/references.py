"""Public Zenodo files only. The published MD5 values detect transfer errors."""
import filecmp
import gzip
from pathlib import Path
import tarfile
import tempfile

from prepare_data import source, checksum, copy
from dataset_registry import RESOURCES

WEIGHTS = RESOURCES["weights"]["target"]
FILES = {
    entry["file"]: (entry["url"], entry["md5"], entry["target"], entry["pattern"])
    for entry in RESOURCES.values() if "record" in entry
}


def unpack(path, dest, pattern):
    if not pattern:
        copy(gzip.open(path), dest)
        with dest.open() as table:
            if table.readline().split() != ["SNP", "A1", "A2"] or not table.readline():
                raise ValueError("Need HapMap3 SNP IDs and both alleles")
        return
    dest.mkdir()
    with tarfile.open(path, "r:gz") as archive:
        for member in archive:
            if member.isfile():
                copy(archive.extractfile(member), dest / Path(member.name).name)
    for chrom in range(1, 23):
        if not (dest / pattern.format(chrom)).stat().st_size:
            raise ValueError(f"Empty chromosome {chrom} file in {path.name}")


def prepare(offline):
    for name, (url, digest, target, pattern) in FILES.items():
        dest = Path(target)
        with tempfile.TemporaryDirectory(dir=".") as tmp, source(name, url, offline) as path:
            checksum(path, digest)
            stage = Path(tmp) / target
            unpack(path, stage, pattern)
            if dest.exists():
                for f in stage.iterdir() if pattern else [stage]:
                    current = dest / f.name if pattern else dest
                    if not current.is_file() or not filecmp.cmp(f, current, shallow=False):
                        raise ValueError(f"Move incomplete or conflicting {dest} aside and retry")
            else:
                stage.rename(dest)
        print(f"Verified {target}")

# Correction 2026-12-21 Pin the public LDSC inputs and verify extracted paths.
# Correction 2026-12-21 Read Zenodo files and verification rules from datasets.yml.
