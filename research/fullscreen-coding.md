# Measuring native fullscreen projection

With the vehicle parked, use the same camera position for a factory menu and each projection session. Exclude the bezel. Record the width and height of both the active panel and projected content. Note persistent factory controls, sidebars, cropping and stretched graphics.

For example, 960 projected pixels on a 1280-pixel panel give 75% width coverage. Report full width and full height separately. Repeat after reconnecting and record each phone OS and connection mode.

## DTS Monaco research

Compare authorized read-only documentation for display geometry, layout and projection settings. Record the exact parameter label, dataset revision, units, applicable build and source. Keep a proposed interpretation separate from any measured effect. No parameter or write procedure has been verified here.

### A reported negative result

A contributor reviewed the System Activation function (reported identifier `036E`) on an HU6 unit over a diagnostic connection and reported capability and enablement entries for CarPlay, MirrorLink, CarLife, Android Auto and dashcam, but **no fullscreen CarPlay entry as a coding option**. If confirmed, this suggests fullscreen is not a variant-coding toggle on these units and is instead applied at the application and configuration level. A missing entry in one diagnostic dataset cannot rule out every build, so record the exact dataset revision and build with any such observation.

A separate, independent review ([architectural corroboration](root-and-fullscreen-architecture.md#independent-corroboration)) reaches the same conclusion from the enablement-tool side: ordinary diagnostic-cable coding can toggle hardware-gated feature flags when the vehicle reports the hardware, but does not reach the projection layout layer at all.

## What the contributor observed

A static review of a .NET Windows application reportedly found Bosch diagnostic and DoIP resources, support for downloading additional components, Android Auto configuration correction, width checks and a RemoteUI restart. The CarPlay references mention both a binary change and restoration. The complete binary changes were unavailable for inspection. A reference to a file or operation cannot establish that it runs on any particular HU6 build.

| Observation | What it could mean | What remains unknown |
| --- | --- | --- |
| Wider stream, same projected area | The head unit may still constrain the viewport | Which component sets the limit |
| Wider projected area, same stream | Scaling or cropping may explain the result | Whether more content is visible |
| Both measurements increase | Negotiation and layout may both have changed | Whether configuration alone accounts for it |

For each authorized existing setup, compare a fixed map view at the same zoom and orientation. Record visible landmarks at both edges, the shape of circular controls and any factory sidebar. Mark the stream dimensions unknown if only a photograph is available.

## Persistence and restoration

Track Android Auto and CarPlay independently. Document whether the observation survives a normal restart, whether extra services or privileged access remain present, and whether a later factory update has already occurred. Leave unavailable fields unknown. A license backup or a restored projection setting does not establish that the entire unit can be recovered.
