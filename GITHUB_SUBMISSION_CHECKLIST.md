# GitHub submission checklist

## Before publishing

- [ ] Use a single project repository with a clear lowercase name such as `amazon-india-sales-dashboard`.
- [ ] Confirm the dataset may be shared publicly, including embedded records and the cleaned copy. See [NOTICE](NOTICE.md).
- [ ] Review the [README](README.md). Explain the findings and recommendations in your own words as the course requires.
- [ ] Open the [management workbook](dashboard/Amazon_India_Management_Dashboard.xlsx) in Excel. Test 2025, Show all orders, Apply filters and reset using the [filter guide](docs/DYNAMIC_FILTER_GUIDE.md).
- [ ] Confirm the four sections, units and labels are readable on the [whole dashboard](screenshots/dashboard.png) and [one-page PDF](screenshots/dashboard.pdf).
- [ ] Run `python3 scripts/validate_repository.py`. Confirm the original data is unchanged and the release starts with all orders.
- [ ] Follow the [publishing instructions](docs/PUBLISH.md). Check the proposed changes for old workbook copies, exported web pages and unrelated files.

## After publishing

- [ ] Open the public repository home page in a private browser window without signing in. Confirm the README and inline dashboard are visible.
- [ ] Verify the workbook downloads, both datasets open, all previews load and the latest GitHub Actions run succeeds.
- [ ] Review the commit history. Make subsequent improvements as separate, descriptive commits.
- [ ] Submit only the public repository home URL on the LMS. Exclude branch, file, archive and cloud-storage links.
