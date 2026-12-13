<#
Build the case from the generator.
  .\build.ps1                      -> build\case-print.3mf (+ .sc and .step)
Needs Python 3 and SolidCraft (solidcraft-cli.exe). Output files are written to .\build.
#>
param(
  [string]$Name = "case",
  [string]$SolidCraft = "C:\Program Files\SolidCraft\solidcraft-cli.exe",
  [string]$Out = "$PSScriptRoot\build"
)
$ErrorActionPreference = "Stop"
New-Item -ItemType Directory -Force $Out | Out-Null
python "$PSScriptRoot\src\gen_case.py" "$Out\$Name.json"
& $SolidCraft run "$Out\$Name.json" --save "$Out\$Name.sc" --quiet
$parts = @('Base','Lid') + (1..8 | ForEach-Object { "Cap$_" }) + @("Bracket")
foreach ($fmt in @(@{cmd='file.export_3mf'; file="$Name-raw.3mf"}, @{cmd='file.export_step'; file="$Name.step"})) {
  $c = @(@{command=$fmt.cmd; params=@{path="$Out\$($fmt.file)"; bodies=$parts}})
  [IO.File]::WriteAllText("$Out\export.json", (@{commands=$c} | ConvertTo-Json -Depth 6), (New-Object Text.UTF8Encoding $false))
  & $SolidCraft run "$Out\export.json" --in "$Out\$Name.sc" --quiet
}
# SolidCraft exports the parts in their assembled positions; Bambu Studio then merges them into one object.
# layout_3mf.py lays them flat on the bed (lid flipped).
python "$PSScriptRoot\src\layout_3mf.py" "$Out\$Name-raw.3mf" "$Out\$Name-print.3mf"
Write-Host "Done: $Out\$Name-print.3mf"