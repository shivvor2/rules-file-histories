# Rules-file histories

Commit histories of public AI coding-agent rules files (`CLAUDE.md`, `AGENTS.md`, `.cursorrules`, `GEMINI.md`, `.clinerules`, `SKILL.md`), collected for an HSE524 (Human Automation Interaction, Arizona State University, Fall 2026) final paper by Mark Loo Jun Zing.

Developers write rules files to steer coding agents, and they keep changing them: adding rules, tightening them, loosening them and deleting them. Each commit to a rules file is a small record of how the developer's expectations of the agent changed. The paper reads these records with ideas from human–automation research and proposes a codebook for doing so. This repository holds the data and the code behind it.

**Start here**

- [`FUNNEL.md`](FUNNEL.md): how many files were found, filtered and studied.
- [`readable/index.md`](readable/index.md): the 40 studied histories as readable pages.
- [`manifest.csv`](manifest.csv): one row per rules file, with its funnel stage.
- [`selection.yaml`](selection.yaml): the decisions about which files were studied, and why.

## What is in the repository

| Path | What it holds | Made by |
|---|---|---|
| `manifest.csv` | One row per triaged rules file: repo, path, commit count, content type, whether raw data exists, funnel stage, links to its history and readable page | `build_manifest.py` |
| `manifest_stems.csv` | How each raw file name from the collection run maps to a repo and path | `build_manifest.py` |
| `FUNNEL.md` | Counts for each step of collection and filtering | `build_manifest.py` |
| `selection.yaml` | Human decisions: the derivation set, exclusions, and the rules for the seeded draws | written by hand |
| `selection/draws.json` | The test-set draw and the re-coding order, reproduced from `selection.yaml` | `build_manifest.py` |
| `histories/<owner>/<repo>/<file-id>/` | `history.patch` (full change history of the file, newest commit first) and `commits.tsv` (one row per commit, oldest first), with people replaced by labels | `sanitize.py` |
| `readable/<owner>/<file-id>.md` | A readable page per studied file: timeline, then every commit with word-level changes | `build_readable.py` |
| `analysis/deep-dives/` | First-pass notes on the 30 most-revised files, with corrections | `prepare_deep_dives.py` |
| `analysis/annotations/` | Our coding of individual histories (added as coding is done) | written by hand or by a recorded coding run |
| `scripts/` | Everything that produces the files above | |

`<file-id>` is `<repo>__<path, with / replaced by _>`, for example `dotfiles__dotfiles_.claude_CLAUDE.md`. Very long paths are shortened and given a hash. File IDs do not change once published.

## How the data was collected

1. **Search.** GitHub code search for the six rules-file names, in October 2026. The search index only covers each repository's default branch and files under 384 KB.
2. **Triage.** Each candidate was cloned without file contents, its rules-file commits were counted, and its content was labeled **conduct** (R: mostly rules for how the agent should behave), **project** (P: mostly describes the codebase) or **mixed** (M).
3. **Extraction.** For files with 3 or more commits, the full patch history of the rules file was saved (`git log -p`).
4. **Selection.** The 30 most-revised conduct and mixed files form the derivation set, from which the codebook is built. Ten more files with 10 to 20 commits were drawn at random as a test set. See `selection.yaml` and the notes below.

Counts for every step are in [`FUNNEL.md`](FUNNEL.md), which is generated from the data, so it is the reference for any number quoted in the paper.

### Selection notes

- **Project files are excluded by design.** The derivation set ranks only conduct and mixed files. Several project files have more commits than the cutoff; each one is noted in `manifest.csv`.
- **One mirror was removed.** `johanzander/bess-manager-beta` mirrors `johanzander/bess-manager` (same rules, same commits), so only `bess-manager` is kept.
- **A tie at the cutoff.** After that removal, three files tie for the last place with 24 commits. The tie is broken by earliest first commit, which selects `zw3rk/hyper-linux`.
- **Test set.** A seeded random sample (`random.Random(seed).sample`, Python) of 10 files from the 74 conduct and mixed files with 10 to 20 commits, outside the derivation set.
- **Re-coding order.** A seeded random order of the 29 original derivation files, used to pick the files the human analyst re-codes blind.

## Reading a readable page

Each page starts with a short table (repository, number of commits, content type, study role, authors, links to the raw data), then a timeline with one row per commit, then every commit in order from oldest to newest:

- <del>struck text</del> was removed, <ins>underlined text</ins> was added, and plain text was unchanged;
- each changed paragraph starts with **+** (added), **−** (removed) or **~** (edited);
- hard-wrapped lines are joined, so a rule appears as one paragraph;
- every commit ID links to the original commit on GitHub, so any line can be checked against its source.

Pages are generated by a script with no AI model involved, so the same history always gives the same page. Our interpretation is kept separately in `analysis/annotations/` and shown on a page only as clearly marked "Analyst notes".

## People and privacy

The histories are public on GitHub. This repository makes them easier to read, not harder to trace: every commit links to the original. What it does change:

- **Commit authors are shown as labels.** People are numbered in the order they first appear in a file's history, as "Author 1 [a1b2c3]", "Author 2 [d4e5f6]", and so on. The bracketed tag is a hash of the person's email address, so the same address gets the same tag in every repository. Numbers restart for each file.
- **Email addresses of people are removed** everywhere, including inside commit messages and rule text, and replaced with `[email]`.
- **Committers' names and GitHub logins are replaced** by their label inside commit messages and rule text.
- **Bots and AI tools keep their names**, including AI co-author lines such as `Co-Authored-By: Claude …`, because who wrote a rule matters for interpreting it.

Limits of this process:

- Names of people who never committed to the file (for example a colleague mentioned in a rule) are not detected and may remain.
- Nicknames that are also ordinary words (listed in `scripts/generic_words.txt`, for example "Pilot") are replaced in author fields but not in free text, so that text such as "pilot study" is not corrupted.
- Repository owner names are public and appear in every link, so they are not replaced.

If you are an author of one of these files and would like it removed, please open an issue.

## Reproducing the files

Requirements: Python 3.11 or newer and PyYAML (`pip install -r requirements.txt`).

Anyone can rebuild the readable pages from the published histories and confirm they match:

```bash
python scripts/build_readable.py   # rebuild readable/
bash scripts/check.sh              # rebuild in a scratch copy and compare with the committed files
```

The maintainer can rebuild everything from the private collection folder, which holds the unsanitized raw data and so is not published:

```bash
bash scripts/build_all.sh /path/to/pilot   # manifest, histories, deep dives, readable pages, leak scan
bash scripts/check.sh /path/to/pilot       # the same, compared with the committed files
```

All steps are deterministic: no randomness except the two seeded draws, no network access, no timestamps. The hash used for author tags has a fixed, public key (`scripts/common.py`). `scripts/leak_scan.py` checks that no committer's email, name or login from the raw data appears in the published files.

To add a history: put its raw files in the collection folder, add it to the triage tables, and rerun `build_all.sh`. The manifest, funnel counts and pages update automatically; existing labels and file IDs do not change.

## Coding

The codebook and the coding of each history will be added to `analysis/`. Coding runs done by an AI model are recorded with their exact prompt, model and input hash, so they can be repeated; human coding is marked as such. Agreement between the model's codes and the human analyst's codes will be reported there.

## Third-party content

The rules files, commit messages and diffs in `histories/` and `readable/` were written by the authors of the repositories listed in `manifest.csv` and remain theirs, under the terms of their own repositories. They are reproduced here for research and teaching. The MIT license in [`LICENSE`](LICENSE) covers only the original work in this repository: the scripts, manifest, selection rules, page formatting and analysis.

## Citation

Loo, M. J. Z. (2026). *Rules-file histories* [Data set and code]. GitHub. [ADD URL ONCE PUBLISHED]
