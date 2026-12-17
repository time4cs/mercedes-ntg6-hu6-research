# What a fullscreen status can tell us

A contributor reviewed the data model of a Windows application offline. The file differed from the one in the [embedded resource review](embedded-resources.md). The findings below describe this sample only. The relevant method bodies were unavailable, so the review could not establish what the application writes to a vehicle.

| Reported observation | Supported interpretation | Still unknown |
| --- | --- | --- |
| Separate CarPlay and Android Auto selections | The interface distinguishes the platforms | Whether they share a renderer or a persistent setting |
| Optional numeric state, capture time and read error | The model can represent missing or failed readings | The meaning of each state value and how it is read |
| Separate internal Android Auto state omitted from serialized output | A saved response may omit part of the interface state | How that value is derived |
| Capability and activation fields | Support and selection can be represented separately | Whether either field controls the HU6 layout |
| A fingerprint field and nearby license backup fields | The model can describe integrity and backup information | What was hashed or whether licenses change |
| Remote file metadata | The application can describe downloadable assets | Whether any asset contains a fullscreen modification |

## How to report a result

Distinguish four questions. Does the phone connect? Does the interface offer a fullscreen option? Does it report that option as enabled? How much of the panel actually shows projected content?

For example, an enabled selection with a persistent factory sidebar is a valid observation. Report both facts. If reading the state failed, record “unknown” instead of “disabled”. Do not infer the screen layout from a status field.

No diagnostic identifier, write operation, configuration-only solution or binary patch was established by this review.
