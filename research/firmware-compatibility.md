# HU6 compatibility matrix

All regions and NTG6 vehicle series are included. Match the hardware revision, full firmware build and native resolution before applying any finding to another vehicle. Unknown hardware or build details leave compatibility unresolved. Record USB, direct wireless and adapter behavior separately.

| Reported build | FreshUp | Display | CarPlay | Android Auto | Evidence |
|---|---|---|---|---|---|
| 080 | Unknown | Unknown | Untested | Untested | Pending |
| 081 | Unknown | Unknown | Untested | Untested | Pending |
| 081 | Unknown | 12.3″, panel reported 1920×720 | Factory window reported 1280×708 | Untested | Contributor live observation, parked vehicle |

**ECE API 081 · msg153** remains untested. The [RemoteUI evidence review](remoteui-and-config.md#api-081-evidence-review) explains why the stock window measurement cannot establish compatibility.

These rows are starting examples. Add any NTG6 / HU6 configuration, including other API levels and display sizes.

For the 12.3″ row, a contributor reported that the Apple CarPlay window rendered at 1280×708 inside a 1920×720 panel, measured against a phone screenshot taken during projection. A separate destination resolution of 900×540 was reported with an unknown role. This describes a factory session, not a modified one. See [RemoteUI and configuration](remoteui-and-config.md).

Record FreshUp 3.7 or FreshUp 4 only when independently observed alongside a build. Keep separate rows for different panels and connection modes. Link each result to a redacted report. Mark a result replicated only after a second independent observation on the same configuration.

## Contributor-supplied · unverified

The [revised archive](archive-review.md#identifier-provenance) names RL_NTG6_E420.502_19185AC2 without a matching vehicle record. Keep it separate from confirmed firmware matches. Do not infer FreshUp or API level from this claim.

## European API 081 evidence

| FreshUp | Stock build verified | msg139 | msg153 |
| --- | --- | --- | --- |
| FUP3 family | No matched sample | Untested | Untested |
| FUP4 | No matched sample | Untested | Untested |

These are separate research questions. Neither row establishes that a particular car runs that release. Record the exact minor version when available in the [build form](hu6-build-evidence.md). See the [archive review](archive-review.md).
