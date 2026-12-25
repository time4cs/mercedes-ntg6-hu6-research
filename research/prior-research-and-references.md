# Prior public research and references

Much of how the MBUX head unit works is already documented in **public, responsibly disclosed security research** and in **existing open-source projection projects**. An open-source effort should build on that published work rather than rediscover it. This page is a reading list and a map of what is already known, with citations. It contains no exploit, payload or reproduction steps.

For a plain-language summary, see [Published security research](https://time4cs.github.io/mercedes-ntg6-hu6-research/security-research.html) on the project website.

## Published security research

Independent researchers have analyzed the first-generation MBUX head unit and disclosed their findings to Mercedes-Benz through a coordinated process. These are the authoritative public sources for the head unit's internal architecture.

- **Kaspersky — "Mercedes-Benz Head Unit security research report"** (Securelist, 2025). Describes the head unit's boards (MMB / Base Board / CSB), the Linux system on the MMB, the internal Ethernet network between boards, the diagnostic stack (DoIP / UDS), the inter-service messaging (thriftme, MoCCA, GCF), and the USB data import/export path. <https://securelist.com/mercedes-benz-head-unit-security-research/115218/>
- **Keen Security Lab (Tencent) — "Mercedes-Benz Security Research Report"** (whitepaper). Earlier research on the same platform. <https://keenlab.tencent.com/en/whitepapers/Mercedes_Benz_Security_Research_Report_Final.pdf>
- **Coverage:** SecurityWeek, "Details Disclosed for Mercedes-Benz Infotainment Vulnerabilities." <https://www.securityweek.com/details-disclosed-for-mercedes-benz-infotainment-vulnerabilities/>
- **Advisories:** the researchers state that per-CVE details are published at <https://github.com/klsecservices/Advisories>.

During disclosure, **13 CVE IDs** were assigned (CVE-2024-37600 through -37603, CVE-2023-34397 through -34404, and CVE-2023-34406). Two are directly relevant to how privileged access is reportedly reached by the commercial tools:

- **CVE-2023-34404** — a command-injection class issue in a monitoring service on the head unit's internal network, documented by Kaspersky. This repository references its **existence and research relevance only**; it publishes no injection, payload, port recipe or reproduction steps.
- **CVE-2021-4034 ("pwnkit")** — a well-known Polkit local privilege-escalation bug. Kaspersky reports the head unit shipped a vulnerable Polkit, which is the documented route from an unprivileged account to higher privileges.

### Why this matters for an open project, and the limits

- The access mechanism the paid tools use is **built from already-published vulnerabilities**, not from a secret. That is exactly why documenting the *fullscreen change* — not the exploit — is the useful open contribution.
- The published research targets **first-generation MBUX** and names **no software versions**. Mercedes-Benz was notified and is credited for prompt handling, and has publicly stated the issues were addressed. **On newer builds the access path may already be closed.** Any open work should record the exact build it was observed on and must not assume a vulnerability is present.
- Handle anything that looks like a new or still-unpatched issue through [responsible disclosure](../SECURITY.md), not a public exploit.

## Open-source projects worth reusing

Two different open-source directions already exist and are directly relevant.

### Exploit-free route: aftermarket projection on an external device

These projects run open software on a small external computer (for example a Raspberry Pi with a CarPlay/Android Auto dongle) and render projection at a resolution you control — full width — **without modifying or rooting the factory head unit.** For many owners this is the cleanest, fully legal, fully shareable way to get a full-width experience.

- **hudiy** — build-your-own head unit software with configurable projection geometry. <https://hudiy.eu/>
- **open-headunit** and **headunit-revived** (A. Knieriem). <https://github.com/andreknieriem/open-headunit> · <https://github.com/andreknieriem/headunit-revived>
- **pi-carplay**. <https://github.com/RGreeneRI/pi-carplay>

### Reference for the factory-modification route

- **BMW / MINI NBT Evo CarPlay** and the **BMW MGU store** show how a comparable factory infotainment platform was opened transparently and reproducibly — a model for method and documentation, though BMW head units differ from HU6. See [public projects](public-projects.md).

## Where the gap still is

No public source reviewed here provides a reproducible, openly licensed, native full-width change for HU6 on both platforms. The community reports coders beginning to unlock the Android Auto aspect ratio on NTG6, but no public coding-only method is confirmed. The open contributions that would close the gap are the ones in [finding the fullscreen change](finding-the-fullscreen-change.md): a config-only test and redacted binary-diff results, reported per build.
