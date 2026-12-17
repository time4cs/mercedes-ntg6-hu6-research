# UF2 sample 001

File size is 683,008 bytes. SHA-256 covers the entire container.

```
4852550fc39ee61fd7b031db52619ed85b7b88761629360673b02dff7f54e100
```

| Family ID | Flags | Payload bytes per block | Declared count | Observed count |
|---|---|---:|---:|---:|
| 0xe48bff57 | 0xa000 | 256 | 2 | 1 |
| 0xe48bff59 | 0x2000 | 256 | 1333 | 1333 |

The [UF2 family registry](https://github.com/microsoft/uf2/blob/master/utils/uf2families.json) identifies the second group as RP2350 Arm Secure. The first header has a different count. Keep the groups separate when comparing samples. The discrepancy alone does not establish corruption.

All 1,334 physical blocks passed the basic [UF2 framing](https://github.com/microsoft/uf2) checks. The board model, software version, USB behavior and relationship to HU6 remain unknown. No firmware was executed or flashed.
