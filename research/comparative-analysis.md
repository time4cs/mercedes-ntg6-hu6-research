# Comparing two static reviews

Dataset A and Dataset B summarize separate Windows application reviews supplied by a contributor. The labels refer to the reviews, not to the two embedded resources in Dataset B. Neither review measured a live HU6 session.

| Question | Dataset A | Dataset B |
| --- | --- | --- |
| Android Auto | Configuration and width checks reported | Platform-specific state reference reported |
| Apple CarPlay | Configuration and restoration references reported | Platform-specific state reference reported |
| INI names and 1920-pixel target | Present in the report | No matching plaintext in the two resources |
| RemoteUI | Restart reference reported | No matching plaintext in the two resources |
| High-entropy resources | Not assessed | Two observed |
| Fullscreen-related SHA-256 reference | Not assessed | Found outside the two resources |
| Persistent privileged access required | Unknown | Unknown |

## Interpretation

Separate state indicators suggest that the application may track each platform independently. A shared renderer could still serve both. A reference to hashing does not identify what was hashed or establish that a file was changed.

The strongest comparison would use the same head unit build, display and connection mode with separate observations for each platform. See the [display model](display-architecture.md) and [recovery checklist](persistence-and-recovery.md).
