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

# back up the current scheme once, so Uninstall can restore it
$backup = Join-Path $PSScriptRoot 'backup-cursors.reg'
if (-not (Test-Path $backup)) { & reg.exe export 'HKCU\Control Panel\Cursors' $backup /y | Out-Null }

New-Item -ItemType Directory -Force -Path $base | Out-Null
Copy-Item (Join-Path $src '*') $base -Force

if (-not (Test-Path $curKey)) { New-Item -Path $curKey -Force | Out-Null }
foreach ($r in $roles.Keys) { Set-ItemProperty -Path $curKey -Name $r -Value (Join-Path $base $roles[$r]) }

$schemeKey = "$curKey\Schemes"
if (-not (Test-Path $schemeKey)) { New-Item -Path $schemeKey -Force | Out-Null }
$schemeValue = ($roles.Keys | ForEach-Object { Join-Path $base $roles[$_] }) -join ','
Set-ItemProperty -Path $schemeKey -Name $schemeName -Value $schemeValue

Add-Type -Namespace Win32 -Name CursorApi -MemberDefinition @'
[DllImport("user32.dll", SetLastError = true)]
public static extern bool SystemParametersInfo(uint uiAction, uint uiParam, System.IntPtr pvParam, uint fWinIni);
'@
[Win32.CursorApi]::SystemParametersInfo(0x0057, 0, [IntPtr]::Zero, 0x0001 -bor 0x0002) | Out-Null
Write-Host '[OK] Misaka Mikoto chibi cursors applied.'
Write-Host 'If you do not see them yet, open Mouse Properties > Pointers and pick the scheme named with "Q" (Yu Ban Mei Qin Q Ban).'
