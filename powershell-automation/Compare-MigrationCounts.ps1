# Local synthetic CSV only; columns Mailbox,SourceCount,TargetCount
param([Parameter(Mandatory)][string]$Path)
$ErrorActionPreference = 'Stop'
Import-Csv -LiteralPath $Path | ForEach-Object {
 $s=[long]$_.SourceCount; $t=[long]$_.TargetCount
 [pscustomobject]@{Mailbox=$_.Mailbox; Difference=($t-$s); ReviewRequired=($s -ne $t)}
}
