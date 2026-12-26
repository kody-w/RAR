# RAR has no installer of its own. This published address hands over to the Brainstem's own installer.
#
#   irm https://raw.githubusercontent.com/kody-w/RAR/main/scripts/install.ps1 | iex
#
# Until 26 December 2026 this file put a different program into .brainstem\src and could not start it.
# What that left behind would block the real install, so it is set aside first. Nothing is deleted.
$ErrorActionPreference = "Stop"

$src = Join-Path $env:USERPROFILE ".brainstem\src"
$config = Join-Path $src ".git\config"
if ((Test-Path $config) -and -not (Test-Path (Join-Path $src "rapp_brainstem")) -and
    (Select-String -Path $config -Pattern "kody-w/CommunityRAPP" -SimpleMatch -Quiet)) {
    $kept = "$src.before-" + (Get-Date -Format "yyyyMMdd-HHmmss")
    Move-Item -Path $src -Destination $kept
    Write-Host "An earlier install line from RAR left another program here. It now lies in $kept"
}

Invoke-RestMethod https://raw.githubusercontent.com/kody-w/rapp-installer/main/install.ps1 | Invoke-Expression
