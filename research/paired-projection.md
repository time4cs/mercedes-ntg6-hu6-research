# NTG6 fullscreen evidence report | 28 December 2026

**Finding.** We can distinguish more visible map content from a wider rectangle using two matching landmarks. This is a tested measurement method. A native fullscreen change on HU6 API 081 remains unverified.

![Synthetic map with a factory sidebar, two extra blue squares in the wider view, missing triangles after cropping and an oval after stretching.](projection-comparison.svg)

## Evidence and limits

The [compatibility matrix](firmware-compatibility.md) records a contributor's CarPlay observation of 1280 × 708 on a 1920 × 720 panel. If both measurements share a coordinate system, the window covers 66.7% of the width and 65.6% of the area. The report does not establish how the remaining space is used. The vehicle series is unknown. The reported 900 × 540 value has no confirmed role.

A separate Windows bench observation found that a desktop client completed a board firmware download before a failed write with the board absent. Two local copies, collected eleven days apart, matched byte for byte. The same client displayed separate projection and fullscreen options for each platform. With no vehicle session the fullscreen option could not be selected. A short observation of selected directories and connection states showed no new matching file or new connection during the attempted selection. An existing connection remained open. No traffic contents were examined. No vehicle changes were made.

| Observation | What remains unknown |
|---|---|
| The board image was unchanged between two downloads. | Whether the image has any role in screen geometry. |
| Two releases of another client had separate platform state labels. | Whether those labels describe independent rendering paths. |
| No original and modified CarPlay configuration pair was available. | Which configuration is read, and whether a rendering change is required. |

The desktop observations come from a single bench. Independent confirmation is pending. No proprietary files or private logs accompany this report.

## First field study

Start with any parked NTG6 vehicle with working phone projection. Record its region, hardware revision, API, panel resolution and connection type. Seek another owner with an existing wider setup. A documented before/after pair on the same unit is stronger than two different cars. Record the full build and FreshUp source. Mark unknown values explicitly. Use a separate report for Android Auto.

1. Choose a public place away from home. Use a flat north-up map with no navigation, traffic, auto-zoom or overlays. Keep the app, phone, zoom, center, orientation and UI state fixed.
2. Take a straight-on panel photo and a phone projection screenshot where supported. Repeat after reconnecting. Compare panel photos with panel photos and screenshots with screenshots. Exclude photos taken at an angle or resized unevenly.
3. In each photo measure the active panel and unobscured rectangular map. Record left and right margins separately, including any factory controls. Pick two fixed map features far apart diagonally in both images. Measure their absolute horizontal and vertical separations. Avoid screen-fixed controls. Repeat with another pair.
4. Redact personal information. Share measurements and a cropped illustration only if safe. Use [the owner report](../.github/ISSUE_TEMPLATE/projection.md) and link the two observations. Do not upload logs or device files.

## Offline check

From the repository root, use Python 3 and the standard library. Each group gives panel width, panel height, map width, map height, landmark X separation and landmark Y separation in that image's pixels. Use the two dark dots in the synthetic drawing. A uniform resize cancels within each ratio.

~~~sh
python3 tools/compare_view.py --before 480 180 320 180 120 90 --after 480 180 480 180 120 90
~~~

~~~text
Map area: 66.7% -> 100.0%
Visible span: horizontal 1.500x, vertical 1.000x
Relative X/Y scaling: 1.000x
~~~

| Synthetic case relative to A | After X, Y separation | Horizontal span | Vertical span | Relative X/Y scale |
|---|---|---:|---:|---:|
| B. More map | 120, 90 | 1.500 | 1.000 | 1.000 |
| C. Zoom and crop | 180, 135 | 1.000 | 0.667 | 1.000 |
| D. Horizontal stretch | 180, 90 | 1.000 | 1.000 | 1.500 |

For each axis divide visible map extent by landmark separation, then divide the second result by the first. Relative X/Y scale compares the ratios of the two landmark separations. It detects a **change** in distortion. It cannot certify absolute geometry or negotiated video resolution.

Use repeat measurements of the unchanged setup to estimate normal variation. If the result falls inside that variation, the two landmark pairs disagree, or camera angle or zoom is uncertain, report it as inconclusive. A convincing wider view adds lateral landmarks, preserves vertical landmarks and keeps circles round. Even that result cannot identify a changed HU6 file.

## What to contribute next

- [#4](https://github.com/time4cs/mercedes-ntg6-hu6-research/issues/4) and [#5](https://github.com/time4cs/mercedes-ntg6-hu6-research/issues/5) need repeatable wired baselines. [#6](https://github.com/time4cs/mercedes-ntg6-hu6-research/issues/6) compares both platforms on one panel.
- For existing authorized service reports, share a redacted table of changed display settings, original and resulting values, and whether the renderer version changed. Record unknowns. A file timestamp alone is insufficient.
- Request independent replication with the same build and display before updating the compatibility matrix.

Regression checks for [#1](https://github.com/time4cs/mercedes-ntg6-hu6-research/issues/1) and the [#2 illustration](https://github.com/time4cs/mercedes-ntg6-hu6-research/issues/2) use synthetic inputs only. Run `python3 -m unittest discover -s tests` from the repository root. Expected result is nine passing tests.
