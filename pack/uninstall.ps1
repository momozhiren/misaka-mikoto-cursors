$ErrorActionPreference = 'SilentlyContinue'
$schemeName = '御坂美琴Q版'
$curKey = 'HKCU:\Control Panel\Cursors'
$base = Join-Path $env:LOCALAPPDATA 'Microsoft\Windows\Cursors\MisakaMikoto'
$backup = Join-Path $PSScriptRoot 'backup-cursors.reg'

if (Test-Path $backup) {
  & reg.exe import $backup | Out-Null
} else {
  foreach ($r in 'Arrow','Help','AppStarting','Wait','Crosshair','IBeam','NWPen','No','SizeNS','SizeWE','SizeNWSE','SizeNESW','SizeAll','UpArrow','Hand','Pin','Person') {
    Set-ItemProperty -Path $curKey -Name $r -Value ''
  }
}
Remove-ItemProperty -Path "$curKey\Schemes" -Name $schemeName
Remove-Item -Recurse -Force $base

Add-Type -Namespace Win32 -Name CursorApi2 -MemberDefinition @'
[DllImport("user32.dll", SetLastError = true)]
public static extern bool SystemParametersInfo(uint uiAction, uint uiParam, System.IntPtr pvParam, uint fWinIni);
'@
[Win32.CursorApi2]::SystemParametersInfo(0x0057, 0, [IntPtr]::Zero, 0x0001 -bor 0x0002) | Out-Null
Write-Host '[OK] Previous cursor scheme restored.'
