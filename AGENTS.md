# ovos-tts-plugin-mimic

OVOS TTS and G2P plugins that run the `mimic` (Mimic 1) command-line program.
User documentation: `README.md` and `docs/index.md`.

## Map

| Path | Holds |
| :--- | :--- |
| `ovos_tts_plugin_mimic/__init__.py` | All code: `MimicTTSPlugin`, `MimicTTSValidator`, `MimicPhonemesPlugin`, `MimicTTSPluginConfig` |
| `ovos_tts_plugin_mimic/locale/en-US/phonetic_spellings.txt` | `word: spelling` replacements |
| `ovos_tts_plugin_mimic/version.py` | Version block. The release workflows write it. Do not edit it |
| `pyproject.toml` | Metadata, dependencies and the `opm.tts`, `opm.tts.config`, `opm.g2p` entry points |
| `test/unittests/` | Unit tests. Some of them run the real `mimic` program |
| `test/end2end/` | Speech intelligibility test with `ovoscope[tts]` |
| `test/license_tests.py` | Dependency license audit with `lichecker`. No workflow runs it |
| `Dockerfile`, `docker-compose.yml` | Container with `ovos-tts-server` |
| `compile_mimic.sh`, `generate_samples.py` | Helper scripts, not in the package |
| `docs/check_examples.py` | Compares the documentation with the source |

## Setup

The tests need `mimic` on `PATH`. `.github/workflows/build-tests.yml` installs a `.deb`
file with a checked sha256 (see `docs/mimic-binary.md`).

```bash
uv venv
uv pip install --python .venv/bin/python --prerelease=allow -e '.[test]'
```

## Checks

| Command | Workflow |
| :--- | :--- |
| `pytest test/unittests` | `build-tests.yml`, `coverage.yml` (with `--cov=ovos_tts_plugin_mimic`) |
| `pytest test/end2end/test_tts_intelligibility.py` | `tts-intelligibility.yml` (`TTS_MAX_WER=0.5`) |
| `ruff check . --exclude _gh_automations` | `lint.yml` |
| `python3 docs/check_examples.py` | No workflow. Run it after a change to code or docs |

Pull requests also run `license_check.yml`, `locale_check.yml`, `opm-check.yml`,
`pip_audit.yml`, `repo-health.yml`, `release-preview.yml` and `conventional-label.yml`.
`docker.yml` runs on a pull request that changes `Dockerfile`, `.dockerignore`,
`pyproject.toml` or the workflow.
`locale_check.yml` reports in a comment if the built package holds the locale files.
Missing files do not fail the check.

## Rules that a test or a workflow enforces

- The package raises no `DeprecationWarning` from `find_premium_mimic` or from the
  `MimicPhonemesPlugin` constructor (`test/unittests/test_no_deprecated_helpers.py`).
- `available_languages` holds `en-gb` and `en-us` (`test/unittests/test_mimic.py`).

## Releases

A merged pull request to `dev` publishes an alpha (`release_workflow.yml`).
A merge that changes only documentation publishes nothing. Documentation means the Markdown
files in the root, and the Markdown files and images in `docs/`. `CHANGELOG.md` is not
documentation.
A push to `master` publishes a stable release (`publish_stable.yml`).
