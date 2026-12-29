# Product page pictures: the main view, a full turn and four close-ups for every model. Resumable: finished files are skipped.
param([Parameter(Mandatory)]$Out, [Parameter(Mandatory)]$Hdri, [string[]]$Only, $Blender = "$env:LOCALAPPDATA\Programs\blender-portable\blender-5.2.6-windows-x64\blender.exe")
[Diagnostics.Process]::GetCurrentProcess().PriorityClass = 'BelowNormal'
# GS Fine has no 3D model: its page uses the catalogue photos only.
$models = @(
  @('gs-8000', 'rickshaw.py', @('--paint', 'red'), 'front,cabin,dash,rear'), @('gs-raafel', 'rickshaw.py', @('--paint', 'purple', '--word', 'RAAFEL'), 'front,cabin,dash,rear'),
  @('gs-garbage', 'rickshaw.py', @('--paint', 'green', '--cargo'), 'front,body,dash,rear'), @('gs-loader', 'rickshaw.py', @('--paint', 'white', '--load'), 'front,body,dash,rear'))
foreach ($m in $models) {
  if ($Only -and $Only -notcontains $m[0]) { continue }
  $pose = if ($m[1] -eq 'scooter.py') { 'scooter' } else { 'hero' }; $near = ($m[3] -split ',' | ForEach-Object { "near:$_" }) -join ','
  foreach ($job in @(@($pose, 1280, 28), @($near, 960, 22), @("spin:24:$pose", 800, 12))) {
    & $Blender -b --factory-startup -P "$PSScriptRoot\$($m[1])" -- --out "$Out\$($m[0])" --hdri $Hdri --shots $job[0] --w $job[1] --spp $job[2] --threads 2 @($m[2]) | Select-String 'Traceback|Error:' | Where-Object { $_ -notmatch 'CUEW' }
  }
  "$($m[0]) done $(Get-Date -Format T)"
}