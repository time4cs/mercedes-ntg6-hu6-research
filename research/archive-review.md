# HU6 archive review

The recovered record describes an attempt to display native Apple CarPlay across a 1920 × 720 panel. Its final report leaves the vehicle test pending. No matched stock and modified RemoteUI pair was supplied. Compatibility with European API 081 remains unknown.

## Archive revisions

The updated ZIP contains 43 entries with 42 distinct contents. Comparing exact paths and uncompressed SHA-256 digests found 37 unchanged files, one revised README, five additions under revisions/ and no removals. All 35 files in toolchain/, verification/ and record/ match the original. Each ZIP passed entry CRC checks. No supplied code was run.

| Archive | ZIP bytes | Files | SHA-256 |
| --- | --- | --- | --- |
| Original | 2,428,089 | 38 | 97782aef77661683740cfd569cfafb52ea5c4c795f5ed145f23b33add21e4778 |
| Revised | 2,468,748 | 43 | 9eebf94272c1ddec79753eb857fc1f5c43f37c7b26f63b73594a6d8e7b85ff21 |

## Identifier provenance

| Evidence level | Observation | Limits |
| --- | --- | --- |
| Measured locally | Archive sizes, file counts, CRC and SHA-256 | Checks file identity only. |
| Recorded in source | Six Build ID and size pairs appear in the revised README. RemoteUI is listed as b131e418742c7c1b8b68b391ba5f8f4bc068a1c6 and 17,815,712 bytes. | No original ELF was available for independent measurement. |
| Contributor-supplied · unverified | RL_NTG6_E420.502_19185AC2 appears in the revised README. | The original record lacks SoftwareVersion contents. The proposed E_STAND association remains unconfirmed. |

A Build ID identifies a build artifact. An archive hash describes the ZIP bytes. Neither establishes the vehicle software release, FreshUp, API level or working fullscreen and wireless features. Keep the supplied release string outside verified build matches until a separate record links it to the same unit.

## What the archive establishes

A local review of ntg6_full_package.zip found 38 entries with 37 distinct contents. All entries passed their ZIP integrity checks. Those checks cannot establish authorship, safety or vehicle compatibility. The archive attributes the material to Dr.Binary. We could not independently verify that attribution or identify a redistribution license for the collection.

The inventory below preserves the original reference numbers. Sizes refer to uncompressed bytes. This review does not reproduce code, conversation text, private identifiers or raw attachments. The project’s MIT tools are separate from the contributed material. No supplied code was executed for this review.

The contributor clarified that they reconstructed the package from an archived discussion and did not develop or test it on their own hardware. They reported that the SoftwareVersion contents were unavailable in both the thread and the BR_167 diagnostic record. The exact RL_NTG6 and E_STAND remain unknown. The transcript and the verification report repeat a RemoteUI identifier and size. Both derive from the same material. No original ELF was available to measure those values independently.

The original Google Drive copy matched the repository ZIP byte for byte. Both files measured 2,428,089 bytes with SHA-256 97782aef77661683740cfd569cfafb52ea5c4c795f5ed145f23b33add21e4778. This establishes that the two copies examined were identical. It provides no independent evidence of installation or compatibility.

## Credits and provenance

- **Radu Motspan (Kaspersky)** discovered [CVE-2023-34404](https://github.com/klsecservices/Advisories/blob/master/K-Mercedes-Benz-2023-009.md), according to Kaspersky advisory K-Mercedes-Benz-2023-009. The advisory names NetworkService. It does not document a fullscreen change or validate an API 081 build.
- **Dr.Binary** is the name used by the archive overview and README for the source conversation. This attribution does not establish who wrote each script, who assembled the ZIP or whether the authors approved redistribution.
- **ninja-** described a possible link between RemoteUI and CarPlay geometry in [CatPlay issue 30](https://github.com/catplay-labs/catplay/issues/30#issuecomment-6881552471). The comment names MonitorService. The discrepancy with the advisory remains unresolved.
- **time4cs and project contributors** prepared this independent inventory, assessment and local measurement tools. No endorsement by the people named above is implied.

## Reading the inventory

The original collection has 26 Python files, nine Markdown documents including the transcript, two JSON records and one compressed HTML page. One pair of Python files is byte-identical. Multiple copies of a conversation or script do not provide independent corroboration.

| Category | Entries | What the record can show |
| --- | --- | --- |
| Recovery notes | 1–3 | The compiler’s account of the collection and its history. |
| Conversation material | 4–7 | Several representations of a single conversation. Private details are excluded from this review. |
| Display proposals | 8–9 | Two descriptions of intended CarPlay stream behavior. Neither supplies a measured ECE result. |
| Configuration and system scripts | 10–27 | Eighteen artifacts covering configuration, system activation and storage changes. Their presence cannot establish which changes are necessary for fullscreen. Entries 23 and 25 are identical. |
| Verification utilities | 28–33 | Six Python files associated with comparison and internal checks. Static checks do not measure display behavior. |
| Written reports | 34–38 | Five reports on compatibility, file changes, regions, outcomes and verification. The final report leaves the display test open. |

## How projection fits together

The phone and head unit negotiate a video stream. The head unit displays that stream inside a window on the physical panel. These three sizes can differ. The recovered scripts focus on RemoteUI and the proposed stream size. Neither directly edits carplay25.ini or libconn_carplay.so. Whether another implementation also changes configuration remains open.

The factory observation records a 1280 × 708 window on a 1920 × 720 display. The first script describes a 1280 × 720 stream. The 12-pixel difference does not establish cropping. At fixed zoom, compare visible landmarks and proportions to distinguish extra map coverage from stretching. Record touch alignment separately.

## Comparing the two accounts

| Record | What it describes | Evidence gap |
| --- | --- | --- |
| msg139 | A change to a 1920 × 720 stream. A second proposal stretches the existing image. | The proposed frontend scaling is absent from the implementation. |
| msg153 | Multiple input dimensions and an inspection mode. | No demonstrated match to an identified ECE API 081 build. |
| Final report | The author reports applying a change. | No verified negotiated resolution or vehicle test result. |

Both scripts calculate output fingerprints. Neither establishes what MBTools FullscreenSha256 measures. References to CarLife in the material do not establish availability on a European vehicle. Android Auto requires its own observations.

## File inventory

The table follows the revised package. Rows 1–38 preserve the original numbering. Entry 2 grew from 14,030 to 20,867 bytes. Entries 39–43 are additions.

| No. | File | Subject | Bytes |
| --- | --- | --- | --- |
| 1 | PROJECT_OVERVIEW_EN.md | Recovery notes | 6,273 |
| 2 | README.md | Revised documentation | 20,867 |
| 3 | REPLAY_MANIFEST.md | Recovery notes | 4,620 |
| 4 | Conversation transcript (name redacted) | Conversation record | 2,172,770 |
| 5 | messages_resolved.json | Conversation record | 2,330,437 |
| 6 | page.html.gz | Conversation record | 805,809 |
| 7 | rows_all.json | Conversation record | 1,849,991 |
| 8 | carplay_fullscreen_msg139.py | CarPlay study | 7,914 |
| 9 | carplay_fullscreen_msg153.py | CarPlay study | 8,626 |
| 10 | generate_gdvc_config.py | Activation and configuration | 2,658 |
| 11 | install_license_config.py | Activation and configuration | 8,307 |
| 12 | mbux_activator_msg191.py | Activation and configuration | 13,135 |
| 13 | mbux_activator_msg193.py | Activation and configuration | 15,921 |
| 14 | mbux_vc_license_patch.py | Activation and configuration | 19,586 |
| 15 | patch_all_msg117.py | Combined changes | 8,541 |
| 16 | patch_all_msg119.py | Combined changes | 8,052 |
| 17 | patch_all_msg99.py | Combined changes | 4,253 |
| 18 | patch_all_v6.py | Combined changes | 15,965 |
| 19 | patch_emmc_libvc.py | Storage image changes | 11,385 |
| 20 | patch_emmc_msg163_a.py | Storage image changes | 15,971 |
| 21 | patch_emmc_msg163_b.py | Storage image changes | 13,837 |
| 22 | patch_emmc_msg211.py | Storage image changes | 15,779 |
| 23 | sysAct_patcher.py | System activation | 56,421 |
| 24 | sysAct_patcher_v2_complete.py | System activation | 46,229 |
| 25 | sysAct_patcher_v3.py | System activation · same bytes as 23 | 56,421 |
| 26 | sysAct_patcher_v4.py | System activation | 60,530 |
| 27 | sysAct_patcher_v5.py | System activation | 65,065 |
| 28 | compare_dumps.py | Verification utility | 4,389 |
| 29 | dump_ann.py | Verification utility | 2,308 |
| 30 | final_verify.py | Verification utility | 8,116 |
| 31 | scan_member.py | Verification utility | 1,435 |
| 32 | verify_sites.py | Verification utility | 4,582 |
| 33 | verify_v5_full.py | Verification utility | 7,589 |
| 34 | COMPATIBILIDAD_v4.md | Reported results | 5,337 |
| 35 | FICHEROS_Y_PARCHES.md | Reported results | 9,269 |
| 36 | INFORME_POR_REGION.md | Reported results | 6,981 |
| 37 | RESUMEN_FINAL.md | Reported results | 5,994 |
| 38 | VERIFICACION_FLASHEO.md | Reported results | 3,397 |
| 39 | revisions/FUNCTION_ALLOCATION.md | Reference document | 18,549 |
| 40 | revisions/REVISIONS.md | Revision history | 5,389 |
| 41 | revisions/migrate_emmc_tables_rev2_operator.py | Unexecuted source | 15,531 |
| 42 | revisions/patch_emmc_msg163_a_rev1_operator.py | Unexecuted source | 15,216 |
| 43 | revisions/sysAct_patcher_v5_rev1_operator.py | Unexecuted source | 64,186 |

## Related research

[RemoteUI evidence and sources](remoteui-and-config.md#api-081-evidence-review) · [Compatibility matrix](firmware-compatibility.md) · [Build observation form](hu6-build-evidence.md) · [Offline analysis tools](../tools/README.md)
