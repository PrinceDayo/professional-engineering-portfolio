# SLA tracking — reported project scope
Previously described work includes Power Automate and SharePoint or Dataverse tracking. Exact production architecture remains unverified.

## Reference design
A ticket identifier serves as the unique tracking key. Store creation time, due time, owner and state. A scheduled flow identifies approaching deadlines and records notification status.

## Failure handling
Validate required fields, distinguish transient errors from invalid input, and prevent duplicate notifications. Record run identifiers for troubleshooting.

## Acceptance
Use synthetic tickets covering closed, overdue, reopened and duplicate events. Confirm timezone and business-calendar rules with the service owner.
## Evidence required
Sanitized flow export, run history and approved SLA definitions.
