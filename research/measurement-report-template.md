# Measurement report template

Copy this block into a new issue or pull request and fill it in. Report **facts you measured on hardware you own**. Do not include exploit code, access methods, ports, vendor or tool names, download links, or any third-party firmware or binary. See [SECURITY.md](../SECURITY.md) and [finding the fullscreen change](finding-the-fullscreen-change.md).

Prefer the structured [measurement report form](https://github.com/time4cs/mercedes-ntg6-hu6-research/issues/new?template=measurement-report.yml) if you can; this file is for pull requests and offline drafting.

```markdown
## Fullscreen measurement report

- Platform: Android Auto | Apple CarPlay | Both
- Model and series code: (e.g. E-Class W213)
- Model year / build date:
- Display size: 10.25" | 12.3"
- Head-unit API level / software build: (exactly as the unit reports it)

### Stock behaviour
- Stock projection size: (e.g. 1280x720 inside a 1920x720 panel)

### Config-only test (reversible, no binary patch)
- Result: not tested | fullscreen | wider but letterboxed | no effect | rejected/reverted
- Values changed (names and numbers only):
  - displayWidth: 1280 -> 1920
  - density: 360 -> 240
  - actualDensity: 300 -> 200
  - pixelAspectRatio: 1.5 -> 1.0

### Binary patch (only if config alone was not enough)
- Needed: unknown | no | yes
- Redacted diff summary from tools/remoteui_diff.py (offsets + nature of change ONLY):
  - (paste redacted summary; never the binary)

### Evidence
- Result photo link (optional, blur anything identifying):
- Notes (facts only):

### Confirmation
- [ ] No exploit code, access method, vendor/tool name, or third-party firmware in this report.
- [ ] Measured on hardware I own.
```
