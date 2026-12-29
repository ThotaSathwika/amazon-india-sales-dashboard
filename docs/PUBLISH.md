# Publish from macOS

Use a dedicated GitHub repository. If you need to [create one](https://github.com/new), choose a lowercase name such as `amazon-india-sales-dashboard`. For a new repository, leave the initialization boxes unchecked. The course requires public access. Confirm that the provider allows the original records to be shared before publishing them.

## Prepare

Extract the archive in Downloads and open the resulting folder. Read [NOTICE](../NOTICE.md) and [the submission checklist](../GITHUB_SUBMISSION_CHECKLIST.md). Review the analysis and write the findings and recommendations in your own words. Keep the folder structure intact.

You need Git, Python 3 and the [GitHub CLI](https://cli.github.com/). If Git or Python is missing on your Mac, run `xcode-select --install` and finish installation. If gh is missing, install it using `brew install gh` with Homebrew or download its installer from the official CLI site.

## Publish

Run in Terminal from the extracted project folder.

```bash
bash scripts/publish.sh
```

1. Paste the HTTPS URL of your repository’s home page. Use the repository you want to update, without a branch or file suffix. Complete browser sign-in if prompted. GitHub may request workflow access because this package includes an Actions workflow.
2. Check the account, destination, visibility and branch. The helper creates a fresh local clone under your home folder and prints its path. It leaves previous local checkouts alone. Include any unpublished edits from another checkout before you start.
3. The helper copies only the listed project files, including hidden GitHub configuration. It replaces matching paths and retires these earlier files if tracked.
   - `dashboard/Amazon_India_Dashboard.xlsx`
   - `dashboard/Amazon_India_Dashboard_Final.xlsx`
   - `dashboard/Amazon_India_Dashboard_Dynamic.xlsx`
   - `docs/Excel_Slicer_Setup.md`
4. It creates up to four commits for changed data, workbook and previews, documentation, and tooling. It uses the signed-in GitHub login and GitHub noreply email in the new clone. Existing Git history remains intact.
5. Review the summary. Enter **PUSH** only when the destination, changes and publication rights are correct. Any other response stops before upload. The helper makes a regular push to the default branch, compares the remote commit ID and prints the links. It leaves repository visibility unchanged.

## If the push is blocked

- **Wrong account or insufficient permissions.** Use `gh auth status` and `gh auth switch` to choose a login with write access. For a missing workflow scope, use `gh auth refresh -h github.com -s workflow` with your GitHub CLI login.
- **New remote commits.** Rerun from the extracted folder to use a fresh clone after reviewing the new changes. Avoid force pushing.
- **Protected default branch.** In the prepared clone, run `git switch -c dashboard-v4`, then `git push -u origin dashboard-v4` with your configured Git credentials. Open a pull request and merge it after approval.
- **Unexpected files.** Inspect the repository manually. The helper refuses unfamiliar nonempty repositories and symbolic links. Unrecognized older artifacts are preserved. Remove obsolete work only after review.

Open the Actions tab and confirm the run for the latest commit. Check that a signed-out viewer sees the project and can download the Excel workbook. Use the repository home URL for the LMS.
