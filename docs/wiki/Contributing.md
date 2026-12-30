## Choose a contribution

- **Owners** can [submit a parked measurement](https://github.com/time4cs/mercedes-ntg6-hu6-research/issues/new?template=measurement-report.yml). A stock observation is useful even when the image stays narrow.
- **Developers** can reproduce a [tool issue](https://github.com/time4cs/mercedes-ntg6-hu6-research/issues) using synthetic input. Include browser version, viewport width, expected behavior and actual output.
- **Writers** can propose an edit to the [Wiki source](https://github.com/time4cs/mercedes-ntg6-hu6-research/tree/main/docs/wiki). Link the source for each factual change and state what remains uncertain.

[Firmware Compatibility Registry](https://time4cs.github.io/mercedes-ntg6-hu6-research/firmware-registry.html) · [Community Research Board](https://time4cs.github.io/mercedes-ntg6-hu6-research/community-research.html) · [Measurement Report v2](https://github.com/time4cs/mercedes-ntg6-hu6-research/issues/new?template=measurement-report.yml)

### Before sharing

Remove VINs, account names, serial numbers, pairing codes, locations and device identifiers. Keep private backups, binaries and diagnostic logs local. Inspect the exported text before posting it. Use the [security policy](https://github.com/time4cs/mercedes-ntg6-hu6-research/blob/main/SECURITY.md) for sensitive findings.

### Run the checks

From the repository root with Python 3 and Node.js 24 installed, run the following commands.

```sh
python3 -m unittest discover -s tests
node tools/projection/test.cjs
python3 tools/gen_i18n.py
python3 tools/check_pages.py
```

[Contribution guide](https://github.com/time4cs/mercedes-ntg6-hu6-research/blob/main/CONTRIBUTING.md) · [Discussions](https://github.com/time4cs/mercedes-ntg6-hu6-research/discussions)

### How updates reach the Wiki

Edit the [English Markdown sources](https://github.com/time4cs/mercedes-ntg6-hu6-research/tree/main/docs/wiki) through a pull request. After merge, [Sync Wiki](https://github.com/time4cs/mercedes-ntg6-hu6-research/actions/workflows/wiki.yml) checks the chapter links and publishes changes automatically. Include new chapters in Home and the sidebar. Direct Wiki edits can conflict with the reviewed sources.
