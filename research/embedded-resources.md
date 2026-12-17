# Embedded resources in Dataset B

The contributor examined the contents of the two largest embedded .NET resources offline. Each was roughly 6 MB. The application was not run and no account, vehicle or activation service was accessed.

| Check | Reported observation |
| --- | --- |
| Byte distribution | Shannon entropy close to 8 bits per byte in both resources |
| Readable content | The longest printable ASCII runs were under 20 characters |
| Format checks | No validated PE or ELF image, common archive, readable binary delta or .NET metadata header |
| Compression | Two possible gzip headers failed decoding. Recompression with zlib did not reduce either resource |
| Repetition | No matching 32-byte blocks at the aligned positions tested |
| Text search | ASCII and both UTF-16 byte orders yielded no matching projection terms, configuration names or width strings |

High entropy is consistent with compression, encryption or custom packaging. These measurements cannot distinguish them. Text searches do not cover every binary encoding of a number.

Elsewhere in the application, the review found fullscreen state and hashing references. No evidence connects either resource to a specific projection platform. Neither resource can be identified as a fullscreen patch from this evidence.

A [later observation of the running desktop application](macos-bench.md#a-separate-desktop-observation) covered reopening a panel with no vehicle attached. It did not determine when these resources are loaded.
