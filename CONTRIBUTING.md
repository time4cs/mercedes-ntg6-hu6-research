# Contributing

## Pick a task

Browse [open issues](https://github.com/time4cs/mercedes-ntg6-hu6-research/issues) and comment with the task you want to take. Check for work already in progress. For a question or early idea, use [Discussions](https://github.com/time4cs/mercedes-ntg6-hu6-research/discussions).

## Code and documentation

Open a pull request against `main` and link the relevant issue. For Python changes, show a command that works offline with synthetic input and the expected result. For research changes, distinguish observations from hypotheses and link redacted evidence. Use the [tool bug form](https://github.com/time4cs/mercedes-ntg6-hu6-research/issues/new?template=tool-bug.md) for ordinary software errors. Follow [SECURITY.md](SECURITY.md) for sensitive findings.

## Owner reports

Use the [measurement template](https://github.com/time4cs/mercedes-ntg6-hu6-research/issues/new?template=projection.md) in English, with one report per platform. Observe an existing setup while parked. No vehicle changes are needed. Mark unavailable values unknown.

- Head unit build, FreshUp label and source of each value
- Panel dimensions, phone OS, projection platform and connection mode
- Factory or modified setup, including any adapter
- Projected dimensions, remaining controls and repeat observations
- Limitations and a redacted reference that others can check

Remove VINs, serial numbers, locations, notifications and photo metadata. Share only material you have permission to publish. For tool changes, include a synthetic input and the expected output. Read [SECURITY.md](SECURITY.md) before submitting.

Omit application names, vendor-specific identifiers, versions of commercial tools, file hashes and exact resource sizes from public reports.


### Synthetic example

A straight-on photo shows a panel measuring 1280 × 720 image pixels. A factory sidebar occupies 320 pixels on the right, leaving 960 × 720 for projection. The visible width is 75% and the visible height is 100%. These measurements describe the photo. The negotiated stream resolution remains unknown.

```sh
python3 tools/viewport.py 1280 720 960 720
```

Expected output is `Width 75.00% | Height 100.00% | Rectangular area 75.00%`. Do not enter this illustrative example in the compatibility matrix.
