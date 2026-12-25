$ErrorActionPreference = 'Continue'
$schemeName = '御坂美琴Q版'
$curKey = 'HKCU:\Control Panel\Cursors'
$base = Join-Path $env:LOCALAPPDATA 'Microsoft\Windows\Cursors\MisakaMikoto'
$backupDir = Join-Path $env:LOCALAPPDATA 'MisakaMikoto'
$backup = Join-Path $backupDir 'backup-cursors.reg'

Add-Type -Namespace Win32 -Name CursorApi2 -MemberDefinition @'
[DllImport("user32.dll", SetLastError = true)]
public static extern bool SystemParametersInfo(uint uiAction, uint uiParam, System.IntPtr pvParam, uint fWinIni);
'@

# 1) restore the pre-install registry state (or Windows defaults when there is no backup)
if (Test-Path $backup) {
  & reg.exe import $backup | Out-Null
  $restored = ($LASTEXITCODE -eq 0)
} else {
  $restored = $false
}
if (-not $restored) {
  foreach ($r in 'Arrow','Help','AppStarting','Wait','Crosshair','IBeam','NWPen','No','SizeNS','SizeWE','SizeNWSE','SizeNESW','SizeAll','UpArrow','Hand','Pin','Person') {
    Set-ItemProperty -Path $curKey -Name $r -Value '' -ErrorAction SilentlyContinue
  }
  Set-ItemProperty -Path $curKey -Name 'Scheme' -Value 'Windows 默认' -ErrorAction SilentlyContinue
  Set-ItemProperty -Path $curKey -Name 'CursorBaseSize' -Value 32 -Type DWord -ErrorAction SilentlyContinue
}

# 2) reload cursors first, then delete the copied files
[Win32.CursorApi2]::SystemParametersInfo(0x0057, 0, [IntPtr]::Zero, 0) | Out-Null
[Win32.CursorApi2]::SystemParametersInfo(0x2029, 0, [IntPtr]32, 1) | Out-Null

Remove-ItemProperty -Path "$curKey\Schemes" -Name $schemeName -ErrorAction SilentlyContinue
Start-Sleep -Milliseconds 300
Remove-Item -Recurse -Force $base -ErrorAction SilentlyContinue

# files copied by install.inf live in %windir%\Cursors\MisakaMikoto; remove them if we have rights
$infDir = Join-Path $env:WINDIR 'Cursors\MisakaMikoto'
if (Test-Path $infDir) { Remove-Item -Recurse -Force $infDir -ErrorAction SilentlyContinue }

Write-Host '[OK] Previous cursor scheme restored.'
