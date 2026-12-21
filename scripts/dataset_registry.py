"""Single source for the dataset page and the offline-capable CLI."""
from datetime import date
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "datasets.yml"


def unique_keys(items):
    result = {}
    for key, value in items:
        if key in result:
            raise ValueError(f"Duplicate datasets.yml key: {key}")
        result[key] = value
    return result


def load_registry(path=MANIFEST):
    # JSON is a subset of YAML 1.2. Keep standalone downloads dependency-free.
    db = json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=unique_keys)
    if db["format"] != 1 or db["bbj"]["build"] != "GRCh37":
        raise ValueError("Expected registry v1 and GRCh37 BBJ coordinates")
    bbj = db["bbj"]
    studies = bbj["studies"]
    identifiers = set()
    for trait, entry in studies.items():
        acc = entry["accession"]
        if not re.fullmatch(r"GCST[0-9]+", acc) or acc in identifiers:
            raise ValueError(f"Invalid or repeated accession for {trait}")
        identifiers.add(acc)
        if entry["size"] <= 0 or entry["n"] <= 0 or not entry["md5"]:
            raise ValueError(f"Missing study size or checksum for {acc}")
        if "cases" in entry or "controls" in entry:
            if (not entry.get("cases") or not entry.get("controls")
                    or entry["cases"] + entry["controls"] != entry["n"]):
                raise ValueError(f"Case and control counts disagree for {acc}")
        entry["file"] = f"{acc}_build{bbj['build']}.tsv.gz"
        entry["source"] = f"https://www.ebi.ac.uk/gwas/studies/{acc}"
        entry["url"] = f"{bbj['base']}{acc}/{entry['file']}"
        entry["checked"] = bbj["checked"]
        entry["status"] = bbj["status"]

    for entry in [*studies.values(), db["koges"], *db["resources"].values()]:
        if "record" in entry:
            entry["source"] = f"https://zenodo.org/records/{entry['record']}"
            entry["url"] = f"{entry['source']}/files/{entry['file']}?download=1"
        if "url" in entry and not entry["url"].startswith("https://"):
            raise ValueError(f"Expected HTTPS for {entry['file']}")
        if "checked" in entry:
            date.fromisoformat(entry["checked"])
        for algorithm, length in (("md5", 32), ("sha256", 64)):
            if algorithm in entry and not re.fullmatch(f"[0-9a-f]{{{length}}}", entry[algorithm]):
                raise ValueError(f"Invalid {algorithm} for {entry['file']}")
        for chapter in entry["chapters"]:
            if chapter not in db["chapters"]:
                raise ValueError(f"Missing chapter link for {chapter}")
    return db


REGISTRY = load_registry()
BBJ_STUDIES = REGISTRY["bbj"]["studies"]
RESOURCES = REGISTRY["resources"]

# Correction 2026-12-21 Share identifiers, sources and checksums with the data reference page.
