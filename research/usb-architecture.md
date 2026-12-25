# USB architecture

CDC-ECM is a candidate Ethernet-over-USB interface. Its presence would establish a transport capability alone. The connection to display layout remains an open question.

For each authorized bench observation, record the host, peripheral, interface class and subclass, and whether the operating system reports a network interface. Compare against the [USB-IF document library](https://www.usb.org/documents). Keep each device pair separate so a development board observation cannot be mistaken for a factory phone connection.

No descriptors have been verified for the reviewed image. Share a sanitized summary only.

## Open questions about data flow

The contributor reports hotspot configuration storage, automatic reconnection and link monitoring. Record separately what is known about the board, the head unit, the Windows client and any external service. A client download alone cannot establish that vehicle information was uploaded. Distinguish configuration strings from observed traffic and identify the basis for each claim. Exclude network addresses, identifiers and raw captures from public reports.

## Reported USB gadget access

A contributor reports reaching a shell on a parked vehicle over the projection USB port, as an unprivileged user (reported account name `phone`), using a single-board computer configured as a USB CDC-NCM gadget rather than a specific flashed board. From that unprivileged account the contributor reports browsing the filesystem, reading logs and copying a few binaries. This is consistent with the [RemoteUI and configuration](remoteui-and-config.md) paths being readable, but it is **not** root and does not by itself enable any layout change.

The reported network entry point relies on a **publicly disclosed vulnerability, [CVE-2023-34404](https://nvd.nist.gov/vuln/detail/CVE-2023-34404)**, affecting a service reachable on the gadget network. This repository documents the existence and research relevance of that public CVE only. It does **not** publish an exploit chain, a reverse-shell recipe, scripts, credentials or any step-by-step procedure, and it will not. Contributors must work only on their own authorized hardware in a controlled environment, and should handle anything that looks like a new vulnerability through [responsible disclosure](../SECURITY.md).

Two questions matter more than access itself: whether a configuration-only change is sufficient once the relevant files can be read and written, and whether any change survives a full head unit reboot without a persistent privileged service. Record both separately from the fact of access.
