# Renders every picture the site needs. Resumable: finished files are skipped.
param([Parameter(Mandatory)]$Out, [Parameter(Mandatory)]$Hdri, $Blender = "$env:LOCALAPPDATA\Programs\blender-portable\blender-5.2.6-windows-x64\blender.exe")
[Diagnostics.Process]::GetCurrentProcess().PriorityClass = 'BelowNormal'   # Blender inherits this
function Run($file, $opts) { & $Blender -b --factory-startup -P "$PSScriptRoot\$file" -- --out $Out --hdri $Hdri @opts | Select-String 'Error|DONE' | Where-Object { $_ -notmatch 'CUEW' } }
Run rickshaw.py @('--shots', 'hero,motor,battery,chassis,cabin,ready', '--w', 1280, '--spp', 32, '--prefix', 'key-')
# the same pictures with the wheels turned (wheel areas only)
Run rickshaw.py @('--shots', 'hero,motor,battery,chassis,cabin,ready', '--w', 1280, '--spp', 32, '--prefix', 'key-', '--wheels', 6)
Run rickshaw.py @('--shots', 'hero', '--w', 1000, '--spp', 28, '--paint', 'pink', '--prefix', 'gs8000-')
Run rickshaw.py @('--shots', 'hero', '--w', 1000, '--spp', 28, '--paint', 'blue', '--prefix', 'ranger-')
Run rickshaw.py @('--shots', 'hero', '--w', 1000, '--spp', 28, '--paint', 'green', '--cargo', '--prefix', 'garbage-')
Run scooter.py @('--shots', 'scooter', '--w', 1000, '--spp', 28, '--paint', 'red', '--prefix', 'move-')
Run scooter.py @('--shots', 'scooter', '--w', 1000, '--spp', 28, '--paint', 'white', '--prefix', 'easy-')
Run scooter.py @('--shots', 'scooter', '--w', 1000, '--spp', 28, '--paint', 'grey', '--prefix', 'moon-')
Run rickshaw.py @('--shots', 'seq:0:141:1', '--w', 960, '--spp', 18)
# the dealership road is a night scene; its road itself comes from night.py (see README)
Run rickshaw.py @('--shots', 'drive:5', '--w', 960, '--spp', 18, '--night')
Run rickshaw.py @('--shots', 'part:battery,part:motor,part:wheel,part:plug', '--w', 720, '--spp', 40)
'ALL DONE'