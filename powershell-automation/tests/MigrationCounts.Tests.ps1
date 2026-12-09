Describe 'Migration reconciliation demo' {
 It 'flags count mismatch' {
  $rows = & "$PSScriptRoot/../Compare-MigrationCounts.ps1" -Path "$PSScriptRoot/../sample-migration.csv"
  ($rows | Where-Object Mailbox -eq 'LAB-002').ReviewRequired | Should -BeTrue
 }
}
