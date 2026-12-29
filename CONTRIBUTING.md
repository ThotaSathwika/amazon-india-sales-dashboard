# Contributing

This is an educational, Excel-first analytics project.

- Report a reproducible issue with the worksheet, active filter selections and expected versus observed figures.
- Do not modify the original input dataset. Keep preparation changes in a separate cleaned copy.
- Preserve formula links, dropdown validation, chart references and source records when editing the workbook.
- Reset all filters before saving the release copy. Run `python3 scripts/validate_repository.py` and complete the separate desktop acceptance test described in [docs/DYNAMIC_FILTER_GUIDE.md](docs/DYNAMIC_FILTER_GUIDE.md).
- Update the preview image, PDF, findings and validation documentation when changing calculations or layout.
- Respect the source data rights described in [NOTICE.md](NOTICE.md). Do not include credentials, personal information, unrelated files or proprietary material in contributions.
