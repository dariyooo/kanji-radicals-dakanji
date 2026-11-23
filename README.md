# kanji-radicals-dakanji

Kanji radicals (KRADFILE and RADKFILE) for DaKanji's radical search.

The dictionary is in the `dakanji-radicals` format: an `index.json`, `radkfile.json` (the radicals with their stroke count)
and `kradfile.json` (the radicals of every kanji). DaKanji's database build downloads it as `krad-radk-dadb.zip`,
so the asset keeps that name.

## Sources

* [KRADFILE/RADKFILE](https://www.edrdg.org/krad/kradinf.html) by the EDRDG, as JSON from
  [jmdict-simplified](https://github.com/scriptin/jmdict-simplified). Both files are taken as they are from its releases
  (`radkfile-*.json.zip`, `kradfile-*.json.zip`), locked to a release in `sources.lock.json`.

## Installation

Make sure [uv](https://github.com/astral-sh/uv) is installed on your system and run

``` bash
uv sync
```

## Usage

``` bash
uv run build.py
```

This creates `out/krad-radk-dadb.zip` with its `.index.json` and `.manifest.json`.
Downloaded sources are cached in `tmp/sources/`, the uncompressed dictionary is kept in `tmp/krad-radk-dadb/`.

## Development

``` bash
uv run ruff check .          # lint
uv run ruff format .         # format
uv run pyright               # type check
uv run pytest                # tests
```

The repo follows the [DaLang dictionary repo standard](https://github.com/dariyooo/dalang-dict-utils/blob/main/docs/repo-standard.md),
update the shared setup with `uvx copier update --trust`.

## Release

Push a tag with today's date:

``` bash
git tag 2026-11-23 && git push origin 2026-11-23
```

The *Release* workflow runs the checks, builds with the tag as revision and publishes the GitHub release of the tag.
To redo a release, push the tag again with `git tag -f 2026-11-23 && git push -f origin 2026-11-23`.
The *Update* workflow checks the sources weekly and releases on its own if the output changed.

## License

KRADFILE/RADKFILE by the [EDRDG](https://www.edrdg.org/edrdg/licence.html), CC BY-SA 4.0. JSON conversion by jmdict-simplified, CC BY-SA 4.0.
