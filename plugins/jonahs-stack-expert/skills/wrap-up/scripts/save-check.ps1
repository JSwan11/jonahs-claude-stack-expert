# save-check.ps1: the PowerShell copy of save-check.sh, for Windows without Git Bash.
# Usage:  powershell -NoProfile -ExecutionPolicy Bypass -File save-check.ps1 [folder] [-FreshMinutes N]
# Same three questions, same answers, same exit codes: 0 = SAFE TO /clear, 1 = NOT YET, 2 = couldn't check.
# Read-only: it never changes, commits or pushes anything.
# Tests: tests/test_kit.py in the plugin's repo.
param([string]$Folder = '.', [int]$FreshMinutes = 180)

[Console]::OutputEncoding = [System.Text.Encoding]::UTF8
if (-not (Test-Path -LiteralPath $Folder -PathType Container)) {
    Write-Output "SAVE CHECK: couldn't check, $Folder isn't a folder."
    exit 2
}
$proj = (Resolve-Path -LiteralPath $Folder).Path
$name = Split-Path -Leaf $proj
$notes = Join-Path $proj 'PROGRESS.md'
$problems = New-Object System.Collections.Generic.List[string]
$info = New-Object System.Collections.Generic.List[string]

# 1. notes
$step = ''; $prompt = ''
if (-not (Test-Path -LiteralPath $notes -PathType Leaf)) {
    $problems.Add("there's no PROGRESS.md in this folder, so the next chat has nothing to pick up from")
} else {
    $age = (Get-Date) - (Get-Item -LiteralPath $notes).LastWriteTime
    if ($age.TotalMinutes -le $FreshMinutes) { $info.Add("Notes: PROGRESS.md was updated in the last $FreshMinutes minutes.") }
    else { $problems.Add("PROGRESS.md hasn't changed in the last $FreshMinutes minutes, so today's work may not be written down") }
    $lines = [System.IO.File]::ReadAllLines($notes)
    $top = New-Object System.Collections.Generic.List[string]
    $on = $false
    foreach ($l in $lines) {
        if ($l -match '^### ') { if ($on) { break }; $on = $true }
        elseif ($on -and $l -match '^#{1,2} ') { break }
        if ($on) { $top.Add($l) }
    }
    if ($top.Count -eq 0) { $top.AddRange([string[]]$lines) }
    $s = $top | Where-Object { $_ -match 'NEXT STEP:' } | Select-Object -First 1
    if ($s) { $step = ($s -replace '.*NEXT STEP:\s*', '').Trim() }
    $p = $top | Where-Object { $_ -match 'NEXT PROMPT:' } | Select-Object -First 1
    if ($p) { $prompt = ($p -replace '.*NEXT PROMPT:\s*', '').Trim(' ', '`', '"', '*', '_') }
    if ($step.StartsWith('<')) { $step = '' }
    if ($prompt.StartsWith('<')) { $prompt = '' }
    if (-not $step) { $problems.Add("the top entry in PROGRESS.md has no NEXT STEP line") }
    if (-not $prompt) { $problems.Add("the top entry in PROGRESS.md has no NEXT PROMPT line, so you wouldn't know what to type after /clear") }
}

# 2. saved and pushed (this folder only)
$git = Get-Command git -ErrorAction SilentlyContinue
$inRepo = $false
if ($git) { & git -C $proj rev-parse --show-toplevel 2>$null | Out-Null; $inRepo = ($LASTEXITCODE -eq 0) }
if ($inRepo) {
    Push-Location -LiteralPath $proj
    try {
        $dirty = @(& git status --porcelain --untracked-files=all -- . 2>$null | Where-Object { $_.Trim() })
        if ($dirty.Count -gt 0) {
            $shown = ($dirty | Select-Object -First 5 | ForEach-Object { Split-Path -Leaf ($_.Substring(3).Trim('"')) }) -join ', '
            $problems.Add("$($dirty.Count) file(s) here aren't saved yet: $shown")
        }
        $ahead = & git rev-list --count '@{u}..HEAD' 2>$null
        $hasUp = ($LASTEXITCODE -eq 0)
        $remotes = @(& git remote 2>$null | Where-Object { $_.Trim() })
        if (-not $hasUp -and $remotes.Count -eq 0) { $info.Add("Saved: this folder uses Git but has no online copy set up, so the saves live on this computer only.") }
        elseif (-not $hasUp) { $problems.Add("this folder's Git copy has no online backup to push to yet") }
        elseif ([int]$ahead -gt 0) { $problems.Add("$ahead save(s) are committed but not pushed, so the online copy is behind") }
        if ($dirty.Count -eq 0 -and $hasUp -and [int]$ahead -eq 0) { $info.Add("Saved: everything in this folder is committed and pushed.") }
    } finally { Pop-Location }
} else {
    $info.Add("Saved: this folder doesn't use Git, so the notes live on this computer only.")
}

# 3. what the next chat gets
if ($step) { $info.Add("Next step written down: $step") }
if ($prompt) { $info.Add("Paste this into the next chat: $prompt") }

Write-Output "SAVE CHECK: $name"
foreach ($l in $info) { Write-Output "  $l" }
if ($problems.Count -gt 0) {
    Write-Output "NOT YET. Fix these first:"
    foreach ($l in $problems) { Write-Output "  - $l" }
    exit 1
}
Write-Output "SAFE TO /clear. Everything's written down and saved."
exit 0
