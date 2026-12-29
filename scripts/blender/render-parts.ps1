# Turning parts and short actions for the light sections. Resumable: finished files are skipped.
# Then:  node scripts/product-images.mjs --parts <Out>
param([Parameter(Mandatory)]$Out, [Parameter(Mandatory)]$Hdri, $Workers = 4, $Blender = "$env:LOCALAPPDATA\Programs\blender-portable\blender-5.2.6-windows-x64\blender.exe")
$queue = New-Object Collections.Queue
foreach ($n in 'garbage', 'loader', 'axle', 'motor', 'battery', 'lithium', 'set4', 'set5', 'wheel', 'phone') { $queue.Enqueue($n) }
New-Item -ItemType Directory -Force $Out | Out-Null
$busy = @()
while ($queue.Count -or $busy.Count) {
  $busy = @($busy | Where-Object { -not $_.HasExited })
  while ($queue.Count -and $busy.Count -lt $Workers) {
    $n = $queue.Dequeue()
    $set = switch ($n) { 'loader' { '--w 640 --spp 9 --load --paint white' } 'garbage' { '--w 640 --spp 9 --cargo --paint green' } default { '--w 480 --spp 13' } }
    $p = Start-Process $Blender -ArgumentList "-b --factory-startup -P `"$PSScriptRoot\rickshaw.py`" -- --out `"$Out`" --hdri `"$Hdri`" --shots prop:${n}:30 --threads 1 $set" -PassThru -WindowStyle Hidden -RedirectStandardOutput "$Out\$n.log" -RedirectStandardError "$Out\$n.err"
    $p.PriorityClass = 'BelowNormal'; $busy += $p
  }
  Start-Sleep 3
}
"$((Get-ChildItem "$Out\*.png").Count)/300 $(Get-Date -Format T)"