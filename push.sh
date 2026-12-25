#!/usr/bin/env bash
# Stage everything, commit with a message you type, and push to GitHub.
# Usage:  ./push.sh   (run "chmod +x push.sh" once on Ubuntu first)
set -e
cd "$(dirname "$0")"

read -rp "Commit message: " msg
if [ -z "${msg// }" ]; then
    echo "Aborted: commit message can't be empty."
    exit 1
fi

git add .
git commit -m "$msg"
git push -u origin main
