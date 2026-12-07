param(
    [string]$TargetDir = "",
    [switch]$Interactive
)

$ErrorActionPreference = "Stop"
$ProjectDir = (Resolve-Path (Join-Path $PSScriptRoot "..")).Path
$LauncherPath = Join-Path $ProjectDir "Abrir Job Radar.bat"

if (-not (Test-Path $LauncherPath)) {
    Write-Error "No se encontro Abrir Job Radar.bat en $ProjectDir"
    exit 1
}

if ($Interactive -and [string]::IsNullOrWhiteSpace($TargetDir)) {
    Write-Host ""
    Write-Host "=== Crear acceso directo de Job Radar ===" -ForegroundColor Cyan
    Write-Host "1) Escritorio (recomendado)"
    Write-Host "2) Elegir otra carpeta..."
    $choice = Read-Host "Elige una opcion (1 o 2)"

    if ($choice -eq "2") {
        Add-Type -AssemblyName System.Windows.Forms
        $dialog = New-Object System.Windows.Forms.FolderBrowserDialog
        $dialog.Description = "Elige la carpeta donde quieres crear el acceso directo de Job Radar"
        $dialog.ShowNewFolderButton = $true
        if ($dialog.ShowDialog() -eq [System.Windows.Forms.DialogResult]::OK) {
            $TargetDir = $dialog.SelectedPath
        } else {
            Write-Host "Operacion cancelada."
            exit 0
        }
    } else {
        $TargetDir = [Environment]::GetFolderPath("Desktop")
    }
}

if ([string]::IsNullOrWhiteSpace($TargetDir)) {
    $TargetDir = [Environment]::GetFolderPath("Desktop")
}

if (-not (Test-Path $TargetDir)) {
    New-Item -ItemType Directory -Path $TargetDir -Force | Out-Null
}

$ShortcutPath = Join-Path $TargetDir "Job Radar.lnk"
$IconPath = Join-Path $ProjectDir "static\radar.ico"
$WshShell = New-Object -ComObject WScript.Shell
$Shortcut = $WshShell.CreateShortcut($ShortcutPath)
$Shortcut.TargetPath = $LauncherPath
$Shortcut.WorkingDirectory = $ProjectDir
$Shortcut.Description = "Abrir Job Radar (panel local de candidaturas)"
$Shortcut.WindowStyle = 7  # Minimized console window
if (Test-Path $IconPath) {
    $Shortcut.IconLocation = "$IconPath,0"
} else {
    $Shortcut.IconLocation = "$env:SystemRoot\System32\SHELL32.dll,13"
}
$Shortcut.Save()

Write-Host "Acceso directo creado correctamente en: $ShortcutPath" -ForegroundColor Green
