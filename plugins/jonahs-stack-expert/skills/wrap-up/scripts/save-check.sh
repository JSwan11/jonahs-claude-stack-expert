#!/bin/sh
# save-check.sh: the receipt to show before anyone types /clear.
#
# Usage:  sh save-check.sh [project folder] [--fresh-minutes N]
#         (no folder = the current folder; N defaults to 180)
#
# Answers three plain questions about ONE project folder:
#   1. Notes written?  PROGRESS.md exists, changed in the last N minutes, and its top entry has a
#                      NEXT STEP line and a NEXT PROMPT line.
#   2. Saved?          If the folder uses Git: nothing unsaved in this folder, and nothing committed
#                      but not pushed. Other folders in the same repo never block this one.
#                      No Git: says the notes live on this computer only, and doesn't block.
#   3. Next chat?      Prints the NEXT STEP and the NEXT PROMPT, ready to paste after /clear.
# Exit 0 = SAFE TO /clear, 1 = NOT YET (with the reasons), 2 = couldn't check.
# Read-only: it never changes, commits or pushes anything.
# Runs on Mac and Linux with sh, and on Windows with Git Bash. PowerShell copy: save-check.ps1.
# Tests: tests/test_kit.py in the plugin's repo.

folder=.
fresh=180
while [ $# -gt 0 ]; do
    case $1 in
        --fresh-minutes) fresh=$2; shift 2 ;;
        *) folder=$1; shift ;;
    esac
done
if [ ! -d "$folder" ]; then
    echo "SAVE CHECK: couldn't check, $folder isn't a folder."
    exit 2
fi
proj=$(cd "$folder" && pwd)
name=$(basename "$proj")
notes="$proj/PROGRESS.md"
problems=""
info=""
add_problem() { problems="${problems}  - $1
"; }
add_info() { info="${info}  $1
"; }

# 1. notes
step=""
prompt=""
if [ ! -f "$notes" ]; then
    add_problem "there's no PROGRESS.md in this folder, so the next chat has nothing to pick up from"
else
    if [ -n "$(find "$notes" -mmin -"$fresh" 2>/dev/null)" ]; then
        add_info "Notes: PROGRESS.md was updated in the last $fresh minutes."
    else
        add_problem "PROGRESS.md hasn't changed in the last $fresh minutes, so today's work may not be written down"
    fi
    top=$(awk '{ sub(/\r$/, "") } /^### / { if (on) exit; on = 1 } on && /^##? / { exit } on { print }' "$notes")
    [ -n "$top" ] || top=$(awk '{ sub(/\r$/, ""); print }' "$notes")
    step=$(printf '%s\n' "$top" | grep -m1 'NEXT STEP:' | sed 's/.*NEXT STEP:[[:space:]]*//')
    prompt=$(printf '%s\n' "$top" | grep -m1 'NEXT PROMPT:' | sed 's/.*NEXT PROMPT:[[:space:]]*//; s/^[`"*_ ]*//; s/[`"*_ ]*$//')
    case $step in '<'*) step="" ;; esac
    case $prompt in '<'*) prompt="" ;; esac
    [ -n "$step" ] || add_problem "the top entry in PROGRESS.md has no NEXT STEP line"
    [ -n "$prompt" ] || add_problem "the top entry in PROGRESS.md has no NEXT PROMPT line, so you wouldn't know what to type after /clear"
fi

# 2. saved and pushed (this folder only)
if command -v git >/dev/null 2>&1 && git -C "$proj" rev-parse --show-toplevel >/dev/null 2>&1; then
    dirty=$(git -C "$proj" status --porcelain --untracked-files=all -- . 2>/dev/null)
    if [ -n "$dirty" ]; then
        count=$(printf '%s\n' "$dirty" | wc -l | tr -d ' ')
        shown=$(printf '%s\n' "$dirty" | head -5 | sed 's/^...//; s/"//g' | sed 's#.*/##' | tr '\n' ',' | sed 's/,$//; s/,/, /g')
        add_problem "$count file(s) here aren't saved yet: $shown"
    fi
    ahead=$(git -C "$proj" rev-list --count '@{u}..HEAD' 2>/dev/null)
    if [ -z "$ahead" ]; then
        if [ -z "$(git -C "$proj" remote 2>/dev/null)" ]; then
            add_info "Saved: this folder uses Git but has no online copy set up, so the saves live on this computer only."
        else
            add_problem "this folder's Git copy has no online backup to push to yet"
        fi
    elif [ "$ahead" -gt 0 ]; then
        add_problem "$ahead save(s) are committed but not pushed, so the online copy is behind"
    fi
    if [ -z "$dirty" ] && [ -n "$ahead" ] && [ "$ahead" -eq 0 ]; then
        add_info "Saved: everything in this folder is committed and pushed."
    fi
else
    add_info "Saved: this folder doesn't use Git, so the notes live on this computer only."
fi

# 3. what the next chat gets
[ -n "$step" ] && add_info "Next step written down: $step"
[ -n "$prompt" ] && add_info "Paste this into the next chat: $prompt"

echo "SAVE CHECK: $name"
printf '%s' "$info"
if [ -n "$problems" ]; then
    echo "NOT YET. Fix these first:"
    printf '%s' "$problems"
    exit 1
fi
echo "SAFE TO /clear. Everything's written down and saved."
exit 0
