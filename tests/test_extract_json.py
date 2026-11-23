import zipfile

import pytest

from kanji_radicals.build import extract_json


def test_extracts_the_json_file(tmp_path):
    archive = tmp_path / "radkfile.json.zip"
    with zipfile.ZipFile(archive, "w") as zipf:
        zipf.writestr("radkfile-3.6.2.json", '{"radicals": {}}')
    assert extract_json(archive, tmp_path / "out" / "radkfile.json").read_text() == '{"radicals": {}}'


def test_fails_without_exactly_one_json_file(tmp_path):
    archive = tmp_path / "radkfile.json.zip"
    with zipfile.ZipFile(archive, "w") as zipf:
        zipf.writestr("README.md", "")
    with pytest.raises(ValueError, match="0 JSON files"):
        extract_json(archive, tmp_path / "radkfile.json")
