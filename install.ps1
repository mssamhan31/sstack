# Links sstack skills and personal instructions into the folders the agents load from.
# Uses directory junctions (no admin needed), so edits in this repo are live.
# Never overwrites a real folder: it skips it and tells you.

$ErrorActionPreference = 'Stop'
$root = $PSScriptRoot
$ops = Join-Path $root '1 - Operations'

# Skills that were renamed or removed. Their old junctions would load a dead or duplicate skill, so they are cleared.
$staleSkills = @('rubber-duck')

function Link-Folder($link, $target) {
    $parent = Split-Path -Parent $link
    if (-not (Test-Path -LiteralPath $parent)) { New-Item -ItemType Directory -Path $parent | Out-Null }
    if (Test-Path -LiteralPath $link) {
        $item = Get-Item -LiteralPath $link -Force
        if ($item.LinkType -eq 'Junction') {
            if (@($item.Target)[0] -eq $target) { Write-Host "Already linked: $link"; return }
            # Deletes only the junction, never the folder it points to.
            [System.IO.Directory]::Delete($link)
        } else {
            Write-Warning "Skipped (real folder exists, move it first): $link"
            return
        }
    }
    New-Item -ItemType Junction -Path $link -Target $target | Out-Null
    Write-Host "Linked $link -> $target"
}

$skillHomes = @(
    (Join-Path $env:USERPROFILE '.agents\skills'),
    (Join-Path $env:USERPROFILE '.claude\skills'),
    (Join-Path $env:USERPROFILE '.copilot\skills')
)

# Runs before linking, so a stale name that still exists in the repo is simply re-linked.
foreach ($skillHome in $skillHomes) {
    foreach ($name in $staleSkills) {
        $link = Join-Path $skillHome $name
        if (-not (Test-Path -LiteralPath $link)) { continue }
        $item = Get-Item -LiteralPath $link -Force
        if ($item.LinkType -eq 'Junction') {
            # Deletes only the junction, never the folder it points to.
            [System.IO.Directory]::Delete($link)
            Write-Host "Removed stale junction: $link"
        } else {
            Write-Warning "Skipped stale skill (real folder, remove it by hand): $link"
        }
    }
}

Get-ChildItem -LiteralPath (Join-Path $ops 'skills') -Directory | ForEach-Object {
    foreach ($skillHome in $skillHomes) { Link-Folder (Join-Path $skillHome $_.Name) $_.FullName }
}

Link-Folder (Join-Path $env:USERPROFILE '.copilot\instructions\sstack') (Join-Path $ops 'instructions')

# Copilot reads custom agents from ~/.copilot/agents directly, so the folder itself is the junction.
Link-Folder (Join-Path $env:USERPROFILE '.copilot\agents') (Join-Path $ops 'agents')

git -C $root config core.hooksPath .githooks
Write-Host 'Pre-push hook enabled for this repo.'
