# RemoteUI and projection configuration

This note collects contributor reports about where projection layout appears to be controlled on HU6. It combines an offline static review of a Windows application with a separate live bench observation on a parked vehicle. No modification was applied to a head unit for this note, and no proprietary payload is reproduced here. Treat every path and field as a reported observation, not a verified write procedure.

## A reported two-layer model

A contributor's static review suggests that the sold fullscreen change is not a single edit but two layers applied together:

1. **Configuration files** for the projected image geometry.
2. **A binary change** to the component that renders projection.

The review reports that the application orchestrates the process but delegates the binary change to an external AArch64 helper, invoked with separate modes for Apple CarPlay and Android Auto activation and deactivation. The helper itself was not available for inspection. A reference to a file or an operation cannot establish that it runs on any particular HU6 build.

## Reported filesystem locations

The following paths were reported by contributors from a live filesystem and from a static review. They describe the HU6 Linux layout, not any third-party tool.

| Path | Reported role |
| --- | --- |
| `/opt/remoteui/bin/RemoteUI` | Projection rendering component |
| `/opt/remoteui/lib/` | Projection transport and platform libraries |
| `/opt/remoteui/etc/configuration/AndroidAuto/aap.ini` | Master template for Android Auto configuration |
| `/var/opt/remoteui/configuration/AndroidAuto/aap.ini` | Runtime Android Auto configuration |
| `/var/opt/remoteui/configuration/AndroidAuto/aap39.ini` | Runtime Android Auto configuration |
| `carplay25.ini` | Apple CarPlay configuration, includes a resolution section |

Reported libraries under `/opt/remoteui/lib/`:

- `libconn_aap.so`
- `libconn_aap_transport_usb.so`
- `libconn_aap_transport_wifi.so`
- `libconn_carplay.so`

The presence of a dedicated Android Auto Wi-Fi transport library is noted. Whether wireless Android Auto is operational on these units is unverified.

## Reported Android Auto configuration fields

A static review reports the following candidate changes in the runtime Android Auto configuration. These are reported values, not a tested coding procedure. Record both the original and the modified value when observed.

| Field | Reported original | Reported modified |
| --- | --- | --- |
| `screenWidth` | 1200 or 1280 | 1920 |
| `displayWidth` | 1280 | 1920 |
| `density` | 360 | 240 |
| `actualDensity` | 300 | 200 |
| `pixelAspectRatio` | 1.5 | 1.0 |

The master template reportedly receives only the density and pixel-aspect-ratio changes, not the width changes. The application logging suggests the runtime configuration can be regenerated from the template. This raises an open question: how would a width change persist if the runtime file is regenerated from a template that never carried it?

## Reported Apple CarPlay observation

On a parked vehicle with a 12.3-inch panel, a contributor reports a panel resolution of 1920x720, a CarPlay window of 1280x708 served by the rendering component, and a separate destination resolution of 900x540 whose role is unclear. The CarPlay configuration file was present and had a recent modification date that coincided with a routine map-data update, so a timestamp alone does not establish that the file is read when projection starts.

## Reported behavioral quirks

A static review reports several inconsistencies in the sold implementation that are worth verifying independently:

- Deactivation restores the display width to 1280 but does not restore all density and pixel-aspect-ratio values.
- In one activation path, configuration changes are applied before the binary change, with no described rollback if the binary change fails.
- Fullscreen status appears to be reported by checking for `displayWidth=1920` rather than by verifying the binary.

## Firmware-specific patching hypothesis

A static review reports a routine that, when it meets an unrecognized version of the rendering component, computes a hash of that component and submits the component, its hash and the head unit serial to a server, after which the user is told to retry once a supported-version table has been updated.

If accurate, this implies the binary change is tied to known builds, binary signatures or firmware-specific offsets rather than a universal edit. The practical consequence for an open-source effort: **the same NTG6 API level does not guarantee an identical rendering binary.** Build, panel and component version should be recorded together.

## Suggested next step

The most useful offline step would be a byte-level comparison of an original rendering binary and a legitimately modified one from the **same firmware build**, to establish whether the change targets a hardcoded width, a rendering viewport, a layout constraint, a touch-coordinate mapping or something else. The repository includes an offline helper for exactly this comparison, `tools/remoteui_diff.py`, which reports the differing byte regions (and, with `--disasm`, the AArch64 around them). Contributors with access to both files should share only a redacted summary of the difference, never the binaries themselves. See [security reporting](../SECURITY.md).

See also the [display model](display-architecture.md), the [fullscreen state analysis](fullscreen-state.md) and the [USB architecture note](usb-architecture.md).
