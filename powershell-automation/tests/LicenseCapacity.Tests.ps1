Describe 'License capacity demo' {
 It 'reports two available seats' {
  $rows = & "$PSScriptRoot/../Get-LicenseCapacity.ps1" -Path "$PSScriptRoot/../sample-licenses.csv"
  ($rows | Where-Object SKU -eq 'LAB-A').Available | Should -Be 2
 }
}
