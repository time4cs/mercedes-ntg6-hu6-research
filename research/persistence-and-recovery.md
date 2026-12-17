# Persistence and recovery

Use existing authorized records from the same HU6 build. A change in the visible layout, the presence of a background service and privileged access are three separate observations.

| Stage | Evidence to request |
| --- | --- |
| Factory baseline | Build, display, connection mode and original projection area |
| Each platform separately | Redacted list of affected settings and files, plus measured projection area |
| After a complete restart | Layout, active services and independently documented access state |
| After documented restoration | Remaining differences from baseline and any missing functionality |
| After a later factory update | Build change and repeat measurements, if already available |

Keep file fingerprints private. Report only whether comparable files changed. A difference alone cannot explain its purpose. A missing service alone cannot prove that all privileged access was removed.

The reports mention license backups, file archives and individual rollback options. Full recovery after an unusable head unit has not been demonstrated. A reported irreversible board security setting is a separate issue from HU6 recovery.

## What counts as a backup?

| Available evidence | What it can document | What it cannot establish alone |
| --- | --- | --- |
| User settings export | Preferences included in that export | Recovery of system software |
| Redacted diagnostic baseline | Build and reported configuration at one point in time | A restorable system image |
| License backup or file archive | The subset of data included | Recovery of an unresponsive head unit |
| Successful rollback of projection settings | A specific layout was restored | All other changes were reversed |

A contributor's static review found backup-related references in a status-check workflow. A button label alone is insufficient evidence that an operation is read-only. No connected-vehicle write was verified by the [disconnected bench tests](macos-bench.md).
