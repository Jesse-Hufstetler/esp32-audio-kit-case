# Minimal MCP client for a running SolidCraft GUI (Preferences > Assistant > Let AI agents connect).
# Usage: .\solidcraft_bridge.ps1 open '{"path":"C:\\work\\case.sc"}'   (set $env:SC_IMG to save screenshots)
# AllowPath = folder the bridge may open files from.
param([string]$Tool, [string]$ArgsJson = '{}', [string]$AllowPath = (Get-Location).Path)
$cli = 'C:\Program Files\SolidCraft\solidcraft-cli.exe'
$tok = (Get-Content "$env:LOCALAPPDATA\SolidCraft\control\27878.token" -Raw).Trim()
$psi = New-Object System.Diagnostics.ProcessStartInfo
$psi.FileName = $cli
$psi.Arguments = "mcp --connect 127.0.0.1:27878 --allow-path `"$AllowPath`""
$psi.RedirectStandardInput = $true
$psi.RedirectStandardOutput = $true
$psi.RedirectStandardError = $true
$psi.UseShellExecute = $false
$psi.StandardOutputEncoding = [Text.Encoding]::UTF8
$psi.StandardInputEncoding = New-Object Text.UTF8Encoding($false)
$psi.EnvironmentVariables['SOLIDCRAFT_CONTROL_TOKEN'] = $tok
$p = [System.Diagnostics.Process]::Start($psi)
$w = $p.StandardInput
function Send($o) { $w.WriteLine(($o | ConvertTo-Json -Depth 50 -Compress)); $w.Flush() }
function Rpc($id, $method, $params) {
  Send @{jsonrpc='2.0'; id=$id; method=$method; params=$params}
  while ($true) {
    $line = $p.StandardOutput.ReadLine()
    if ($null -eq $line) { throw "closed: " + $p.StandardError.ReadToEnd() }
    $m = $line | ConvertFrom-Json
    if ($m.id -eq $id) { return $m }
  }
}
$null = Rpc 1 'initialize' @{protocolVersion='2025-06-18'; capabilities=@{}; clientInfo=@{name='t';version='1'}}
Send @{jsonrpc='2.0'; method='notifications/initialized'}
$a = $ArgsJson | ConvertFrom-Json
$r = Rpc 2 'tools/call' @{name=$Tool; arguments=$a}
foreach ($c in $r.result.content) { if ($c.type -eq 'text') { $c.text } else { "<$($c.type) $($c.data.Length) bytes mime=$($c.mimeType)>"; if ($c.type -eq 'image' -and $env:SC_IMG) { [IO.File]::WriteAllBytes($env:SC_IMG, [Convert]::FromBase64String($c.data)) } } }
if (-not $r.result) { $r | ConvertTo-Json -Depth 10 }
$w.Close(); $null = $p.WaitForExit(5000)
