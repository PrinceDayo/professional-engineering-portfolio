# Service desk SLA workflow
```mermaid
flowchart TD
 A[Ticket created] --> B[Validate required fields]
 B --> C[Calculate due date]
 C --> D[Store tracking record]
 D --> E[Scheduled review]
 E --> F{Due soon?}
 F -->|Yes| G[Notify owner]
 F -->|No| H[Continue monitoring]
```
Use a unique ticket ID to prevent duplicate records. Define timezone, business hours and holidays explicitly. Store notification status to prevent repeat alerts. Test missing owners, reopened tickets and connector failures using synthetic records.
