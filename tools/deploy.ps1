#!/usr/bin/env pwsh
<#
.SYNOPSIS
    Builds a game mod and copies its build output into the game's mod-loader folder.

.DESCRIPTION
    Runs on Windows PowerShell 5.1 and on PowerShell 7+ (Windows, Linux, macOS).

    Reads the game's install path from local.config.json (not committed; copy
    local.config.example.json). If games/<id>/deploy.ps1 exists, delegates to it.
    Otherwise builds the first .csproj found under games/<id>/src (if any) and
    copies everything in games/<id>/dist/ into <installPath>/<pluginDir>.

.EXAMPLE
    ./tools/deploy.ps1 -Game hollow-knight
    pwsh ./tools/deploy.ps1 -Game hollow-knight -Configuration Release -NoBuild
#>
param(
    [Parameter(Mandatory = $true)]
    [string]$Game,

    [ValidateSet('Debug', 'Release')]
    [string]$Configuration = 'Debug',

    [switch]$NoBuild
)

$ErrorActionPreference = 'Stop'

# Join-Path only takes two parts on Windows PowerShell 5.1.
function Join-PathParts {
    param([string[]]$Parts)
    $result = $Parts[0]
    foreach ($part in $Parts[1..($Parts.Length - 1)]) {
        $result = Join-Path $result $part
    }
    return $result
}

$root = Split-Path -Parent $PSScriptRoot
$gameDir = Join-PathParts @($root, 'games', $Game)

if (-not (Test-Path $gameDir)) {
    throw "No mod folder at games/$Game."
}

# A game with special needs (Lua mods, asset patches, ...) brings its own script.
$customScript = Join-Path $gameDir 'deploy.ps1'
if (Test-Path $customScript) {
    & $customScript -Configuration $Configuration -NoBuild:$NoBuild
    exit $LASTEXITCODE
}

$configPath = Join-Path $root 'local.config.json'
if (-not (Test-Path $configPath)) {
    throw "local.config.json not found. Copy local.config.example.json and fill in your game paths."
}
$config = Get-Content $configPath -Raw | ConvertFrom-Json
$entry = $config.games.$Game
if ($null -eq $entry) {
    throw "No entry for '$Game' in local.config.json."
}
if (-not (Test-Path $entry.installPath)) {
    throw "Game install path not found: $($entry.installPath)"
}

if (-not $NoBuild) {
    $srcDir = Join-Path $gameDir 'src'
    $project = $null
    if (Test-Path $srcDir) {
        $project = Get-ChildItem $srcDir -Recurse -Filter *.csproj | Select-Object -First 1
    }
    if ($null -ne $project) {
        Write-Host "Building $($project.Name) ($Configuration)..."
        dotnet build $project.FullName -c $Configuration
        if ($LASTEXITCODE -ne 0) { throw "Build failed." }
    }
}

$distDir = Join-Path $gameDir 'dist'
if (-not (Test-Path $distDir) -or -not (Get-ChildItem $distDir -Recurse -File)) {
    throw "Nothing to deploy: games/$Game/dist is empty."
}

# pluginDir is written with forward slashes in the config; normalize for this OS.
$pluginParts = @($entry.installPath) + ($entry.pluginDir -split '[\\/]' | Where-Object { $_ })
$target = Join-PathParts $pluginParts
if (-not (Test-Path $target)) {
    New-Item -ItemType Directory -Force -Path $target | Out-Null
}

Copy-Item -Path (Join-Path $distDir '*') -Destination $target -Recurse -Force
Write-Host "Deployed games/$Game/dist -> $target"
