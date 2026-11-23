# Annotations

Our interpretation of a history lives here, never in `readable/` or `histories/`.
One YAML file per rules file: `analysis/annotations/<owner>/<file-id>.yaml`, where `<file-id>` is the
`file_id` column of `manifest.csv`.

`scripts/build_readable.py` reads two optional fields and adds them to the readable page:

```yaml
file_id: ScCsgoKnives__AGENTS.md
summary: >-
  Free text shown under "Analyst notes" at the top of the readable page.
commit_notes:
  - commit: e8ea20d          # 7+ characters of the commit ID
    text: Gate removed 21 minutes after it was added; no reason recorded.
```

Any other fields (the coding worksheet: rule registry, episode log, provenance) are kept as data and
ignored by the page builder. The worksheet format will be documented here once the codebook is frozen.
Pages for files without an annotation file come out in the same format, without the notes.
