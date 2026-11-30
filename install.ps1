# Links sstack skills and personal instructions into the folders the agents load from.
# Uses directory junctions (no admin needed), so edits in this repo are live.
# Never overwrites a real folder: it skips it and tells you.

$ErrorActionPreference = 'Stop'
$root = $PSScriptRoot
$ops = Join-Path $root '1 - Operations'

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
    (Join-Path $env:USERPROFILE '.claude\skills')
)
Get-ChildItem -LiteralPath (Join-Path $ops 'skills') -Directory | ForEach-Object {
    foreach ($skillHome in $skillHomes) { Link-Folder (Join-Path $skillHome $_.Name) $_.FullName }
}

Link-Folder (Join-Path $env:USERPROFILE '.copilot\instructions\sstack') (Join-Path $ops 'instructions')

git -C $root config core.hooksPath .githooks
Write-Host 'Pre-push hook enabled for this repo.'
