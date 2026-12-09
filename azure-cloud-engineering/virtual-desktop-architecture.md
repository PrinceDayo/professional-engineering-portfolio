# Virtual desktop architecture reference
```mermaid
flowchart LR
 U[Authorized users] --> I[Identity and access]
 I --> B[Virtual desktop service]
 B --> H[Session hosts]
 H --> P[Profile storage]
 H --> M[Monitoring]
```
## Design decisions
Compare pooled and personal desktops against application compatibility, concurrency and licensing. Size using pilot measurements rather than assumed utilization. Define network access, profile storage permissions, backup and recovery objectives.
## Acceptance
Measure sign-in time, application launch, profile persistence and session reconnect. Test recovery and document ongoing costs. This is a conceptual design, not a deployed architecture.
