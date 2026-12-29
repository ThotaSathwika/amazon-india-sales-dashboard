#!/usr/bin/env bash
# Run from an extracted release. Never push from the user's current working tree.
set -euo pipefail
fail() { printf '%s\n' "$*" >&2; exit 1; }
src=$(cd "$(dirname "$0")/.." && pwd -P)
for tool in git python3 gh; do
  command -v "$tool" >/dev/null || fail "Missing $tool. See docs/PUBLISH.md."
done
unset GIT_DIR GIT_WORK_TREE GIT_INDEX_FILE
python3 "$src/scripts/validate_repository.py"
printf 'Paste the main GitHub repository URL (https://github.com/OWNER/REPO)\n> '
IFS= read -r url
url=${url%/}
url=${url%.git}
[[ "$url" =~ ^https://github\.com/[A-Za-z0-9][A-Za-z0-9-]*/[A-Za-z0-9_.-]+$ ]] || fail 'Use the HTTPS repository home URL.'
repo=${url#https://github.com/}
[[ "${repo#*/}" != "." && "${repo#*/}" != ".." ]] || fail 'Invalid repository name.'
if ! gh auth status --hostname github.com >/dev/null 2>&1; then
  gh auth login --hostname github.com --git-protocol https --web --scopes workflow
fi
# Classic OAuth tokens require the workflow scope to include .github/workflows.
scopes=$(gh api --hostname github.com -i user | awk 'tolower($1)=="x-oauth-scopes:" {print tolower($0)}')
if [[ -n "$scopes" && "$scopes" != *workflow* ]]; then
  gh auth refresh --hostname github.com --scopes workflow
fi
login=$(gh api --hostname github.com user --jq .login)
uid=$(gh api --hostname github.com user --jq .id)
info=$(gh api --hostname github.com "repos/$repo" --jq '[.full_name,.visibility,.default_branch,.permissions.push] | @tsv')
IFS=$'\t' read -r dest visibility branch writable <<<"$info"
[[ "$writable" == true ]] || fail "Account $login cannot push to $dest."
[[ "$(printf '%s' "$dest" | tr '[:upper:]' '[:lower:]')" == "$(printf '%s' "$repo" | tr '[:upper:]' '[:lower:]')" ]] || fail 'Repository redirected. Enter the current URL.'
git check-ref-format --branch "$branch" >/dev/null
printf '\nAccount: %s\nDestination: %s (%s)\nBranch: %s\n' "$login" "$url" "$visibility" "$branch"
if [[ "$visibility" != public ]]; then
  printf 'The course requires a public repository. This script leaves visibility unchanged.\n'
fi
remote_git() {
  git -c credential.helper= -c 'credential.helper=!gh auth git-credential' "$@"
}
work=$(mktemp -d "$HOME/amazon-dashboard.XXXXXX")
printf 'Local clone: %s\n' "$work"
remote_git clone "$url.git" "$work"
cd "$work"
if git rev-parse --verify HEAD >/dev/null 2>&1; then
  [[ "$(git symbolic-ref --short HEAD)" == "$branch" ]] || fail 'The default branch changed. Check the destination.'
  if ! git ls-files | grep -Ei '(^|/)[^/]*amazon[^/]*\.xlsx$' >/dev/null; then
    unknown=$(git ls-files | grep -Ev '^(README\.md|LICENSE(\.md)?|\.gitignore|\.gitattributes)$' || true)
    [[ -z "$unknown" ]] || fail 'This does not look like an Amazon dashboard repository. Check the URL.'
  fi
else
  git symbolic-ref HEAD "refs/heads/$branch"
fi
if [[ -n "$(find . -path ./.git -prune -o -type l -print)" ]]; then
  fail 'The repository contains symbolic links. Inspect it manually before publishing.'
fi
git config --local user.name "$login"
git config --local user.email "$uid+$login@users.noreply.github.com"
copy_group() {
  local message="$1" path
  shift
  for path in "$@"; do
    [[ -f "$src/$path" && ! -L "$src/$path" && ! -d "$path" ]] || fail "Unexpected path: $path"
    mkdir -p "$(dirname "$path")"
    cp "$src/$path" "$path"
    git add -- "$path"
  done
  if ! git diff --cached --quiet; then
    git commit -m "$message"
  fi
}
copy_group 'Document the source and cleaned Amazon India order data' \
  data/Amazon_Sales_Data_India.xlsx data/cleaned_data.xlsx data/README.md
git rm --ignore-unmatch -- dashboard/Amazon_India_Dashboard.xlsx \
  dashboard/Amazon_India_Dashboard_Final.xlsx dashboard/Amazon_India_Dashboard_Dynamic.xlsx
copy_group 'Update management workbook, dynamic filters and dashboard previews' \
  dashboard/Amazon_India_Management_Dashboard.xlsx screenshots/dashboard.png \
  screenshots/dashboard.pdf screenshots/dashboard-2025.png screenshots/insights.png screenshots/slicers.png
git rm --ignore-unmatch -- docs/Excel_Slicer_Setup.md
copy_group 'Explain KPIs, comparable periods, recommendations and submission checks' \
  README.md LICENSE NOTICE.md CHANGELOG.md CITATION.cff CONTRIBUTING.md GITHUB_SUBMISSION_CHECKLIST.md \
  docs/CHART_GUIDE.md docs/DYNAMIC_FILTER_GUIDE.md docs/VALIDATION_REPORT.md docs/PUBLISH.md
copy_group 'Verify the workbook and data on GitHub and provide a publishing helper' \
  .gitignore .gitattributes scripts/validate_repository.py scripts/publish.sh .github/workflows/validate.yml
python3 "$src/scripts/validate_repository.py" "$work"
if git rev-parse --verify "refs/remotes/origin/$branch" >/dev/null 2>&1; then
  if git diff --quiet "origin/$branch" HEAD; then
    printf 'Repository already up to date. %s\n' "$url"
    exit 0
  fi
  git diff --stat "origin/$branch" HEAD
else
  git ls-files
fi
printf '\nReview the changes and dataset permissions. Type PUSH to publish to %s on %s\n> ' "$url" "$branch"
IFS= read -r answer
[[ "$answer" == PUSH ]] || fail 'Stopped before upload. The prepared clone is available locally.'
remote_git push -u origin "HEAD:refs/heads/$branch"
tip=$(remote_git ls-remote origin "refs/heads/$branch" | awk '{print $1}')
[[ "$tip" == "$(git rev-parse HEAD)" ]] || fail 'Check the remote branch. Its latest commit differs from this copy.'
printf 'Verified the remote commit.\nRepository: %s\nCheck workflow: %s/actions\n' "$url" "$url"
