# Measurement Report v2

[Open the GitHub form](https://github.com/time4cs/mercedes-ntg6-hu6-research/issues/new?template=measurement-report.yml) or copy the checklist below into a draft. Use one vehicle, one software build and one platform per record. Keep missing fields unknown. A factory observation is useful on its own.

## Vehicle and software

- Vehicle series, model year and market
- API level exactly as displayed
- E_STAND or complete RL_NTG6 build
- FreshUp and the record connecting it to this unit
- Display diagonal, active pixel dimensions and source

## Projection and evidence

- Apple CarPlay or Android Auto, phone OS and app versions
- Wired, adapter, documented factory wireless or unknown receiver
- Factory window and optional comparison window in pixels or percent
- Documented stream size, if available
- Baseline only, unchanged, wider with more content, cropped, stretched or inconclusive
- Cluster behavior during guidance and evidence for the map source
- Observation date, method, zoom, common landmarks, touch alignment and repeatability

## Before posting

Confirm that you measured your own hardware while parked. Remove VINs, personal details, locations and device identifiers. Keep raw logs, access methods, binaries and backups private.

## Review process

New issues appear in the [review queue](https://github.com/time4cs/mercedes-ntg6-hu6-research/issues?q=is%3Aissue+label%3Ameasurement). A maintainer checks the source, separates the visible window from the stream and flags missing evidence. Add a reviewed entry to [the registry data](hu6-registry.json) through a pull request. Preserve leading zeroes in API levels and use null for missing values. Reserve Verified for an independently reproduced observation on the stated build. Never infer compatibility from a shared model name.
