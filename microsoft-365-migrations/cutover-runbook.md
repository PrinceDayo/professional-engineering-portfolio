# Mail migration cutover runbook
## Preparation
Inventory mailboxes, aliases, delegates, groups, archives and source retention. Confirm destination licensing and domain ownership. Export existing DNS records and agree on downtime and rollback authority.
## Pilot
Migrate representative mailboxes; compare item counts and investigate discrepancies. Test calendar sharing, delegates, mobile access and external mail.
## Cutover
Freeze source changes as agreed, complete incremental synchronization, update MX and Autodiscover according to the target design, and validate SPF, DKIM and DMARC alignment. Avoid deleting source data.
## Acceptance
Test inbound/outbound messages, replies, shared mailboxes and Outlook profiles. Record timestamps, evidence and exceptions.
## Rollback
If acceptance criteria fail, consult the change owner before restoring routing; reconcile messages delivered to either system. Preserve both copies until reconciliation is complete.
