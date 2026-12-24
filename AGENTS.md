# AGENTS.md

`ovos-skill-ddg` is an OpenVoiceOS skill that answers factual questions with DuckDuckGo Instant Answers. The request and the parsing are in the `ovos-ddg-plugin` package.

## Map

| Path | Content |
| :--- | :--- |
| `ovos_skill_ddg/__init__.py` | `DuckDuckGoSkill`: the intent, common query, fallback and image code |
| `ovos_skill_ddg/locale/<lang>/` | intent, required words, entity, dialog and vocabulary files |
| `ovos_skill_ddg/gui/` | the images, and one QML file that the skill does not show |
| `ovos_skill_ddg/version.py` | the version, written by the release workflows |
| `pyproject.toml` | dependencies and the `opm.skill` entry point `ovos-skill-ddg.openvoiceos` |
| `test/unittests/` | handler, GUI message and locale keyword tests |
| `test/end2end/` | ovoscope tests, golden and negative utterances by language |
| `docs/` | user pages and `check_examples.py` |

## Setup and tests

The workflow files in `.github/workflows/` call reusable workflows of `OpenVoiceOS/gh-automations`, except `conventional-label.yml`.

```bash
uv venv
uv pip install --python .venv/bin/python --prerelease=allow -e ".[test]" pytest
.venv/bin/python -m pytest test/unittests   # coverage.yml
.venv/bin/python -m pytest test/end2end     # ovoscope.yml
ruff check                                  # lint.yml
python3 docs/check_examples.py              # pages against the source
```

`build-tests.yml` runs `pytest` on the whole `test` folder.

## Rules that a test or a workflow enforces

- The set of `golden_utterances_<lang>.jsonl` files equals the set of locales that have an intent file (`test_golden_utterances.py`).
- Each locale has each intent file that `en-US` has (`test_golden_utterances.py`).
- Each locale with `search_duck.intent` has `search_duck.required`, except `ja-JP` and `zh-CN` (`test_required.py`).
- Each intent sample and each golden `search_duck` row of those locales contains a required word (`test_required.py`).
- A golden row routes to its intent, and a negative row reaches no intent of this skill (`test_golden_utterances.py`). The minimum routing rate is `ovoscope_min_routing_rate` in `pyproject.toml`.
- The `en-US` locale must exist (`skill-check.yml`).

## Docs

When you change an intent file, a dialog, a vocabulary file or the fallback priority, run `python3 docs/check_examples.py` and correct the pages.
