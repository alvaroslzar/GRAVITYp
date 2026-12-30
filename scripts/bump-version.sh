#!/usr/bin/env bash
# Set the version and release date in pyproject.toml and CITATION.cff.
#
# Usage:
#   bash scripts/bump-version.sh 0.2.0               # released today
#   bash scripts/bump-version.sh 0.2.0 2027-01-15    # another date
#
# It only edits the files: review, commit and tag the changes afterwards.
# gravityp.__version__ is read from the installed package metadata, so it needs
# no change here, but it is only updated when the package is reinstalled.
set -eu

die() {
  echo "Error: $1" >&2
  exit 1
}

if [ $# -lt 1 ] || [ $# -gt 2 ]; then
  die "usage: bash scripts/bump-version.sh X.Y.Z [YYYY-MM-DD]"
fi
version=$1
release_date=${2:-$(date +%Y-%m-%d)}

[[ $version =~ ^[0-9]+\.[0-9]+\.[0-9]+$ ]] \
  || die "'$version' is not of the form X.Y.Z, e.g. 0.2.0"
# Python checks that the date exists, since `date` differs in Linux and macOS
[[ $release_date =~ ^[0-9]{4}-[0-9]{2}-[0-9]{2}$ ]] \
  && python3 -c 'import sys, datetime; datetime.date.fromisoformat(sys.argv[1])' \
    "$release_date" 2>/dev/null \
  || die "'$release_date' is not a valid date of the form YYYY-MM-DD"

cd "$(dirname "${BASH_SOURCE[0]}")/.."

# Check every line before editing, so that an error changes no file
check_line() {  # file, pattern
  local count
  count=$(grep -cE "$2" "$1") || true
  [ "$count" = 1 ] \
    || die "$1: expected 1 line matching '$2', found ${count:-0}. No file was changed."
}
check_line pyproject.toml '^version = ".*"$'
check_line CITATION.cff '^version: '
check_line CITATION.cff '^date-released: '

replace_line() {  # file, pattern, new line
  local text
  echo "$1: $(grep -E "$2" "$1")  ->  $3"
  # Not `sed -i`, which differs in Linux and macOS. The final x keeps the
  # trailing newlines, which $(...) would remove
  text=$(sed -E "s/$2/$3/" "$1"; echo x)
  printf '%s' "${text%x}" > "$1"
}
replace_line pyproject.toml '^version = ".*"$' "version = \"$version\""
replace_line CITATION.cff '^version: .*$' "version: $version"
replace_line CITATION.cff '^date-released: .*$' "date-released: $release_date"
