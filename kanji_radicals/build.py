import zipfile
from pathlib import Path

from dalang_dict import GitHubReleaseAsset, build_index, fetch, package_dictionary

GITHUB_REPO = "dariyooo/kanji-radicals-dakanji"
# DaKanji's database build downloads `krad-radk-dadb.zip`, so the asset keeps its name
ASSET = "krad-radk-dadb"
TITLE = "Kanji Radicals"
UPSTREAM_REPO = "scriptin/jmdict-simplified"
TMP_DIR = Path("tmp/jmdict-simplified")

# Locked to an upstream release in sources.lock.json, updated by the Update workflow.
# The asset names contain the release, e.g. `radkfile-3.6.2+20261116213322.json.zip`.
RADKFILE = GitHubReleaseAsset(
    "radkfile.json.zip",
    repo=UPSTREAM_REPO,
    asset="radkfile-*.json.zip",
    used_for="RADKFILE: the radicals with their stroke count",
)
KRADFILE = GitHubReleaseAsset(
    "kradfile.json.zip",
    repo=UPSTREAM_REPO,
    asset="kradfile-*.json.zip",
    used_for="KRADFILE: the radicals of every kanji",
)

INDEX_FIELDS = {
    "sourceLanguage": "ja",
    "author": "EDRDG (KRADFILE/RADKFILE), Dmytro Sorokin (jmdict-simplified)",
    "url": f"https://github.com/{GITHUB_REPO}",
    "description": "Radicals of the kanji (KRADFILE and RADKFILE) for DaKanji's radical search.",
    "attribution": "KRADFILE/RADKFILE: the Electronic Dictionary Research and Development Group (EDRDG), CC BY-SA 4.0. "
    "JSON conversion: scriptin/jmdict-simplified (CC BY-SA 4.0).",
}


def extract_json(archive: Path, target: Path) -> Path:
    """Extracts the single JSON file of an upstream `*.json.zip` to `target`."""
    with zipfile.ZipFile(archive) as zipf:
        names = [name for name in zipf.namelist() if name.endswith(".json")]
        if len(names) != 1:
            raise ValueError(f"'{archive}' has {len(names)} JSON files, expected one")
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(zipf.read(names[0]))
    return target


def main() -> None:
    radkfile = extract_json(fetch(RADKFILE), TMP_DIR / "radkfile.json")
    kradfile = extract_json(fetch(KRADFILE), TMP_DIR / "kradfile.json")

    index = build_index(TITLE, GITHUB_REPO, ASSET, **INDEX_FIELDS)
    package_dictionary(
        ASSET,
        index,
        {},
        extra_files={"radkfile.json": radkfile, "kradfile.json": kradfile},
        format="dakanji-radicals",
    )
