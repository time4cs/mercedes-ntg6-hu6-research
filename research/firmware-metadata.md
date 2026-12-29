# Firmware Metadata Explorer · Backup Analyzer v0.6

[Open the local viewer](https://time4cs.github.io/mercedes-ntg6-hu6-research/configuration-explorer.html#metadata) · [Download the offline kit](https://time4cs.github.io/mercedes-ntg6-hu6-research/hu6-offline-tools.zip)

## What Mercedes-Benz discloses for the W213

The [2022 E-Class MBUX manual, p. 48](https://static.oneweb.mercedes-benz.com/css-oom-assets/en-mt/pdf/mercedes-e-class-sedan-2022-july-w213-mbux-owners-manual-1.pdf#page=48) points owners to the vehicle documentation and online license information. The [Mercedes-Benz license portal](https://www.mercedes-benz.com/opensource) supplies an [E-Class 213 license document](https://moba.i.mercedes-benz.com/bai-cars/ba/foss/content/en/Cars/pdfs/FOSS_License_E-Class_213.pdf).

The **Headunit** column on pages 4–6 marks the following examples. These are license entries across model configurations. Mercedes cautions on page 4 that equipment and country can affect applicability.

| Page | Selected entries marked for the head unit |
| --- | --- |
| [4](https://moba.i.mercedes-benz.com/bai-cars/ba/foss/content/en/Cars/pdfs/FOSS_License_E-Class_213.pdf#page=4) | Boost, bzip2, curl, DejaVu Fonts |
| [5](https://moba.i.mercedes-benz.com/bai-cars/ba/foss/content/en/Cars/pdfs/FOSS_License_E-Class_213.pdf#page=5) | Expat, FLAC, Fontconfig, ICU, libjpeg, libpng, libtiff, libxml2, Lua |
| [6](https://moba.i.mercedes-benz.com/bai-cars/ba/foss/content/en/Cars/pdfs/FOSS_License_E-Class_213.pdf#page=6) | OpenSSL, Pixman, FreeType, X11, zlib |

Page 1583 contains the document label `FOSS_RL_NTG6_E811.209_19401AC2_Global_v1.0`. We found no mapping from this label to ECE API 081, FUP3 or FUP4. It does not identify a particular car. A license entry cannot establish that Mercedes offers RemoteUI, CarPlay or an entire firmware image as open source.

Page 7 describes requests for corresponding source where the license provides for it, within three years of delivery of the relevant vehicle, application, function or service. Consult the current notice for the applicable contact and terms. No source request was submitted.

Reviewed PDF fingerprint (SHA-256): `c37a9ba4f7440884dbf3c2b4d976b887384411b1bbf39dd110099cd10a842bb1` (1,665 pages).

## Inspect a local manifest

1. Select the original files in A and, optionally, comparison files in B. Choose **Scan & compare**. One side is enough for inventory.
2. Check field values and their local sources. Each recognized field is reported as declared. Differing values on the same side are marked **Multiple values**. The first three distinct values are shown. A missing or unrecognized field remains **Unknown**. Check any skipped files before drawing conclusions.
3. Filter by field or package name. **Download presence report** includes field names, presence, comparison outcomes and counts of distinct package names. It omits individual values, names of packages, paths and hashes. The screen may display private information. Review reports before sharing.

### Accepted inputs

- Standalone files or regular members of supported TAR, TGZ or ZIP archives. Limit of 12 inputs, 1 MiB per manifest, 4 MiB of manifest bytes per archive, 500 distinct rows per manifest and 1,000 per archive.
- `os-release` or names built from `build`, `firmware`, `version`, `release`, `manifest`, `metadata`, `buildinfo`, `build-info`, `sw-version` or `software-version` with extensions txt, json, prop, ini or properties.
- Flat JSON objects or key/value lines. Supported fields include apiLevel, freshUp, buildId, buildDate, manufacturer, region, softwareVersion, firmwareVersion, softwarePartNumber, hardwarePartNumber, PRETTY_NAME and VERSION_ID. OS fields describe the OS only. Duplicate keys inside a single JSON object follow the browser parser's last-value behavior.
- SPDX 2.x JSON packages and CycloneDX JSON top-level components from `sbom.json`, `bom.json`, `cyclonedx.json`, `spdx.json`, `*.spdx.json` or `*.cdx.json`. Matching uses the package name. Declared licenses are not independently validated.
- No PDF parsing, firmware image extraction, private log decoding or vehicle access. The viewer does not determine compatibility. The sample uses fabricated data.

Try saving this example as `firmware.json`. FreshUp intentionally stays unknown.

```json
{"apiLevel":"081","buildId":"DEMO-01","region":"ECE","manufacturer":"Example"}
```

[Backup formats and limits](backup-analyzer.md) · [Build observation form](hu6-build-evidence.md)
