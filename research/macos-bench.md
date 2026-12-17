# macOS bench observations

**Scope.** A contributor used an Apple Silicon Mac, a Windows 11 ARM64 virtual machine and isolated tests. No HU6 was connected during the observations below. The Windows application opened in the guest. Native macOS support, physical USB passthrough and in-vehicle compatibility remain unverified.

## What worked, and where each test stopped

| Test | Observation | Limit |
| --- | --- | --- |
| Desktop workflow | A UF2 file was present on disk after the application reported that writing to the absent board failed. | File delivery and board programming had different outcomes. No successful board write was observed. |
| Isolated image startup | Two runs stopped during early initialization before USB or network behavior could be observed. Only virtual RAM writes were reported in that interval. | The test cannot answer whether a physical device acts autonomously when connected. |
| Separate demonstration programs | Two synthetic programs produced their expected results in a partial RP2350 model. An empty-image control did not produce either result. | These controls validate only the demonstration. They do not establish that the reviewed image completed startup. |
| Generic USB devices | The Windows guest exposed a serial port and a readable, write-protected storage volume at the same time. The desktop application still reported no board after restart. | Operating-system visibility and application recognition are separate outcomes. No specific cause was established. |

The virtual USB devices were separate test fixtures. They did not demonstrate a USB connection from the reviewed image to Windows or a vehicle. In particular, the serial and storage observations do not verify [USB Ethernet](usb-architecture.md).

## A separate desktop observation

A second application displayed pending states for both projection platforms while the board and vehicle were disconnected. The first observation began with the panel already open. A follow-up covered closing and reopening the panel in the same process.

| Signal during the follow-up | Reported change |
| --- | --- |
| Process read-transfer counter | No increase |
| Process write-transfer counter | About 1 KiB increase |
| Resident memory at the sampled endpoints | Less than 1 MB increase |
| New files in the monitored cache | None observed |
| New fullscreen references in the inspected log | None observed |

The write counter does not identify a destination or content. The readings cannot establish that a specific file changed. These are endpoint comparisons, not a trace of every allocation. Data already in memory, short-lived allocations and activity outside the monitored locations remain possible.

The observation did not establish whether either [embedded resource](embedded-resources.md) was used. Reopening a panel is different from starting a fresh process. A pending state with no head unit connected is not evidence that fullscreen is disabled.

## What to report in a replication

Record host and guest architecture, physical or synthetic hardware, and whether the panel was opened for the first time or reopened. Keep operating-system detection, application recognition and actual projection in separate fields. Report aggregate changes only. Omit raw logs, device IDs, paths, account details and timestamps.
