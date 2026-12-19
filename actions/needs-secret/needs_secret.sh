#!/usr/bin/env bash
# needs_secret.sh NAME VALUE: fail, and say why in the job summary, when VALUE (a secret) is empty.
# A fork's pull request gets no secret: its run fails here, plainly, instead of passing without the checks it skipped.
name=$1 value=$2
[ -n "$value" ] && exit 0
line="needs a secret a fork does not get ($name); runs after a maintainer approves or on merge"
echo "::error::$line"
[ -n "${GITHUB_STEP_SUMMARY:-}" ] && echo "**${GITHUB_JOB:-this job}**: $line." >> "$GITHUB_STEP_SUMMARY"
exit 1
