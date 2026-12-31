# Backup Analyzer v0.7

[Open the analyzer](https://time4cs.github.io/mercedes-ntg6-hu6-research/configuration-explorer.html#backup). Use **Try sample archives**, then **Load A** on the first result and **Load B** on the second. The example uses fabricated INI data. On a 1920 × 720 panel the two rectangles cover 65.6% and 100% of the area. A larger rectangle does not establish that more content is visible.

## ZIP integrity comparison

[Compare two ZIP archives](https://time4cs.github.io/mercedes-ntg6-hu6-research/configuration-explorer.html#integrity) by selecting one authorized ZIP in A and one in B and choosing **Compare ZIP contents**. This optional check reads every regular file, including files outside the normal component scan. It checks each CRC and calculates SHA-256 for the ZIP bytes and the decompressed contents of each exact path. Changing compression, timestamps or order can change the outer fingerprint alone. Renaming a file counts as removal and addition. Empty directories are excluded.

The browser needs Web Crypto and support for the ZIP compression method. Use standard stored or deflated ZIP files with UTF-8 paths, up to 64 MiB per archive, 2,000 entries, 32 MiB per file and 128 MiB expanded per side. Unsupported entries, duplicate file paths and damaged data stop comparison. Nothing is executed or written to disk. Paths stay in this tab. The sample TAR pair demonstrates the regular scan only.

The [reference comparison](archive-review.md#archive-revisions) has 37 unchanged, one changed, five added and zero removed files. File equality does not authenticate a contributor's vehicle claim.

## ELF Metadata Explorer

[Open ELF Metadata Explorer](https://time4cs.github.io/mercedes-ntg6-hu6-research/configuration-explorer.html#elf). Select standalone ELF files or backups in A and B. Use **Scan & compare**, then choose a component. The example uses fabricated ELF headers with no executable payload. The viewer reads metadata without loading code for execution.

Standalone ELF files can have any name. Archive scanning is limited to RemoteUI, libconn_carplay.so and .elf entries. Limits are 64 MiB per binary and 128 MiB of hashed input per archive including INI files. ELF32 and ELF64 in either byte order are supported. The parser checks standard program and section note tables for four-byte-aligned GNU Build IDs. Extended numbering, compressed sections and unusual note layouts may leave IDs unknown. Multiple distinct IDs are flagged. The reader limits table entries and note counts to 16,384 each and note data to 4 MiB.

Comparison uses case-insensitive basenames. Duplicate matches remain unresolved. The SHA-256 covers the entire file. A Build ID can remain unchanged after editing. Neither value establishes E_STAND, provenance or compatibility without independent records. See the [archive review](archive-review.md#what-the-archive-establishes).

**Download JSON** and **Download CSV** include the selected component's metadata for both sides, including full fingerprints. File names, paths and binary contents are excluded. Review exports before sharing.

## Firmware Metadata Explorer

[Explore local manifests](https://time4cs.github.io/mercedes-ntg6-hu6-research/configuration-explorer.html#metadata) or read the [E-Class example, supported formats and limitations](firmware-metadata.md). The example deliberately leaves FreshUp unknown.

## Inspect an existing backup

1. Use only archives you are authorized to inspect. Select the original parts under A and the comparison parts under B, then choose **Scan & compare**. One side alone produces an inventory. Use a current browser with the Compression Streams API.
2. Check the displayed paths. The expected runtime file is under `var/opt/remoteui/configuration/CarPlay/`. The renderer is normally reported under `opt/remoteui/bin/`. A separate component archive may omit the runtime settings. Duplicate basenames or a symlink can be misleading.
3. For a comparison, load the same INI from two known sessions, one on each side. Check the local source labels, platform, full head unit build, display, section names and skipped fields. Record unknowns. Review the numeric Markdown report before sharing a redacted result in [issue #13](https://github.com/time4cs/mercedes-ntg6-hu6-research/issues/13).

## Scope

The page runs locally in the browser. It lists matching names and sizes, reads selected types of INI into memory, and never executes or writes archive contents to disk. The browser streams through TAR entries, including binary regions. Web Crypto compares SHA-256 of uncompressed component bytes on HTTPS or localhost. Binaries are processed one at a time, up to 64 MiB each and 128 MiB of total hashed data per archive. No binary is exported. Only one regular, readable match per basename per side can yield Identical or Changed. Check the paths and exact build yourself. Missing or duplicate entries are Unknown. Failed scans suppress comparison.

**Download component summary** exports component names and results without file paths, sizes, hashes or contents. The synthetic example changes RemoteUI and carplay25.ini and keeps the CarPlay library identical. This is a demonstration only. [Contribute reviewed observations](https://github.com/time4cs/mercedes-ntg6-hu6-research/issues/16).

To run offline, save `configuration-explorer.html`, `backup-analyzer.js`, `home.css`, `style.css` and `main.js` from `_site/` in the same folder and open the HTML file.

The parser accepts regular TAR, TAR.GZ/TGZ and single-volume ZIP with stored or deflated entries. It skips nested archives, ignores unsafe paths, and does not follow links. It checks TAR header checksums and CRCs of loaded ZIP entries. It cannot certify integrity of the entire backup or prove which files the vehicle uses. Unsupported formats include sparse TAR, ZIP64 and encrypted entries. A failed scan is inconclusive.

Limits per file include 8 GiB input, 8 GiB streamed TAR, 250,000 TAR headers, 32 MiB ZIP directory, 200 matches, 1 MiB per INI and 4 MiB total retained INI bytes. The browser accepts at most 12 archives across both sides. Never upload an entire backup. Use **Clear all** to reset the page.

Run `python3 -m unittest discover -s tests` with Python 3 and Node.js 22+ for offline regression tests. Archive fixtures are synthetic and generated at test time.

Edit `site/templates/explorer.template.html` and run `python3 tools/gen_i18n.py` to rebuild the English page with the shared site navigation and theme.
