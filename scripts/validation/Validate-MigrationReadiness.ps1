<#
.SYNOPSIS
    Validates DNS resolution and TCP port reachability prior to migration cutover.
#>
[CmdletBinding()]
param(
    [Parameter(Mandatory = $true)]
    [string[]]$Targets,

    [Parameter(Mandatory = $false)]
    [string]$OutputJson = ".\validation-report.json"
)

$results = foreach ($target in $Targets) {
    $parts = $target.Split(":")
    $targetHost = $parts[0]
    $port = [int]$parts[1]

    $dnsOk = $false
    try {
        $null = [System.Net.Dns]::GetHostAddresses($targetHost)
        $dnsOk = $true
    } catch {
        $dnsOk = $false
    }

    $tcpResult = Test-NetConnection -ComputerName $targetHost -Port $port -WarningAction SilentlyContinue
    [PSCustomObject]@{
        Target       = $target
        DnsResolved  = $dnsOk
        TcpSucceeded = [bool]$tcpResult.TcpTestSucceeded
        CheckedAtUtc = (Get-Date).ToUniversalTime().ToString("o")
    }
}

$results | ConvertTo-Json -Depth 3 | Set-Content -Path $OutputJson -Encoding UTF8
$results | Format-Table -AutoSize

if ($results | Where-Object { -not $_.TcpSucceeded }) {
    Write-Error "One or more migration pre-flight connectivity checks failed."
    exit 1
}

Write-Output "All migration readiness checks passed."
