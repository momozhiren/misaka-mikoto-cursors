$ErrorActionPreference = 'Stop'
$schemeName = '御坂美琴Q版'
$src  = Join-Path $PSScriptRoot 'cursors'
$base = Join-Path $env:LOCALAPPDATA 'Microsoft\Windows\Cursors\MisakaMikoto'
$curKey = 'HKCU:\Control Panel\Cursors'

$roles = [ordered]@{
  Arrow       = 'arrow.cur'
  Help        = 'help.cur'
  AppStarting = 'appstarting.cur'
  Wait        = 'busy.ani'
  Crosshair   = 'crosshair.cur'
  IBeam       = 'ibeam.cur'
  NWPen       = 'nwpen.cur'
  No          = 'no.cur'
  SizeNS      = 'sizens.cur'
  SizeWE      = 'sizewe.cur'
  SizeNWSE    = 'sizenwse.cur'
  SizeNESW    = 'sizenesw.cur'
  SizeAll     = 'sizeall.cur'
  UpArrow     = 'uparrow.cur'
  Hand        = 'hand.cur'
  Pin         = 'pin.cur'
  Person      = 'person.cur'
}

# back up the current scheme once (kept in a stable location, not in the unpack folder)
$backupDir = Join-Path $env:LOCALAPPDATA 'MisakaMikoto'
$backup = Join-Path $backupDir 'backup-cursors.reg'
if (-not (Test-Path $backup)) {
  New-Item -ItemType Directory -Force -Path $backupDir | Out-Null
  & reg.exe export 'HKCU\Control Panel\Cursors' $backup /y | Out-Null
  if ($LASTEXITCODE -ne 0 -or -not (Test-Path $backup)) {
    throw "Failed to back up current cursor settings; aborting. (reg export exit $LASTEXITCODE)"
  }
}

New-Item -ItemType Directory -Force -Path $base | Out-Null
Copy-Item (Join-Path $src '*') $base -Force

if (-not (Test-Path $curKey)) { New-Item -Path $curKey -Force | Out-Null }
foreach ($r in $roles.Keys) { Set-ItemProperty -Path $curKey -Name $r -Value (Join-Path $base $roles[$r]) }
Set-ItemProperty -Path $curKey -Name 'Scheme' -Value $schemeName

$schemeKey = "$curKey\Schemes"
if (-not (Test-Path $schemeKey)) { New-Item -Path $schemeKey -Force | Out-Null }
$schemeValue = ($roles.Keys | ForEach-Object { Join-Path $base $roles[$_] }) -join ','
Set-ItemProperty -Path $schemeKey -Name $schemeName -Value $schemeValue

Add-Type -Namespace Win32 -Name CursorApi -MemberDefinition @'
[DllImport("user32.dll", SetLastError = true)]
public static extern bool SystemParametersInfo(uint uiAction, uint uiParam, System.IntPtr pvParam, uint fWinIni);
'@
[Win32.CursorApi]::SystemParametersInfo(0x0057, 0, [IntPtr]::Zero, 0) | Out-Null
Write-Host '[OK] Misaka Mikoto chibi cursors installed.'
Write-Host 'If you do not see them yet, open Mouse Properties > Pointers and pick the scheme named "御坂美琴Q版".'
