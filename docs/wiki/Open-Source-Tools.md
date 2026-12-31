## Choose a local tool

| Task | Tool | Output |
|---|---|---|
| Compare numeric display settings | [Configuration Explorer](https://time4cs.github.io/mercedes-ntg6-hu6-research/configuration-explorer.html) | Field differences and estimated coverage |
| Inventory authorized TAR, TGZ or ZIP files | [Backup Analyzer v0.7](https://time4cs.github.io/mercedes-ntg6-hu6-research/configuration-explorer.html#backup) | Component comparison |
| Review release and package fields | [Firmware Metadata Explorer](https://time4cs.github.io/mercedes-ntg6-hu6-research/configuration-explorer.html#metadata) | Field presence and package counts |
| Inspect ELF files | [ELF Metadata Explorer](https://time4cs.github.io/mercedes-ntg6-hu6-research/configuration-explorer.html#elf) | Architecture, GNU Build ID, SHA-256 and JSON or CSV export |
| Compare fit, crop and stretch | [Projection Renderer v0.3](https://time4cs.github.io/mercedes-ntg6-hu6-research/projection-renderer.html) | Two simulated displays and a touch coordinate preview |

### ZIP integrity comparison

In [Backup Analyzer v0.7](https://time4cs.github.io/mercedes-ntg6-hu6-research/configuration-explorer.html#integrity), select one ZIP per side and choose **Compare ZIP contents**. The browser checks each file locally and compares SHA-256 by exact path. A changed ZIP fingerprint with matching files can indicate repacking. Use standard ZIP files up to 64 MiB each. [Limits and privacy](https://github.com/time4cs/mercedes-ntg6-hu6-research/blob/main/research/backup-analyzer.md#zip-integrity-comparison).

The [archive history](https://time4cs.github.io/mercedes-ntg6-hu6-research/archive-review.html#revisions) compares 38 original entries with 43 revised entries. Only the README changed among the original files. Five files were added and none removed. Neither edition provides an independently measured vehicle release.

### First run

Choose **Try sample archives** in Backup Analyzer. The synthetic ELF entries differ, while the sample library matches. Use **Load A** and **Load B** on the two INI entries. Compare the estimated coverage and inspect the changed fields. Choose **Clear all** when finished.

**Verified** — The sample tests local parsing and comparison. Its data is synthetic. Selected files stay in the browser. Review exports before sharing because a fingerprint may identify a particular component.

[Analyzer limits](https://github.com/time4cs/mercedes-ntg6-hu6-research/blob/main/research/backup-analyzer.md) · [Renderer source and offline instructions](https://github.com/time4cs/mercedes-ntg6-hu6-research/tree/main/tools/projection)
