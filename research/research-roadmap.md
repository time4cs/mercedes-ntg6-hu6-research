# Research roadmap

The project covers every Mercedes-Benz vehicle with MBUX NTG6 (HU6). Group observations by head unit variant, software build and display geometry across vehicle series. Record the model as context.

For the first comparison, prioritize cars where both wired platforms already work with factory smartphone integration. The question is whether more of the screen can show useful content. Record left and right margins separately and distinguish black bars from a factory sidebar. Keep reports involving newly enabled phone integration in a separate group.

1. **Establish a baseline.** Collect a redacted factory observation for each platform with phone OS, connection mode and visible bounds.
2. **Compare rendering.** Use the [display model](display-architecture.md) to distinguish extra visible content from scaling. Compare builds and screen sizes across models.
3. **Separate the platforms.** Look for reports where only one platform changes. Check whether documented configuration differences alone explain the change.
4. **Review persistence.** Compare [restart and recovery records](persistence-and-recovery.md) for residual services, access changes and effects on later updates.
5. **Review privacy.** Distinguish reported USB activity from observed changes on connection. Document whether any external transfer of vehicle data has actually been established.
6. **Replicate.** Link an independent second report for the same configuration before marking a result replicated in the [matrix](firmware-compatibility.md).

## Contribution template

- Vehicle family, HU6 build, FreshUp evidence and panel size
- Projection platform, phone OS and connection mode
- Factory or previously modified setup
- Measured viewport, visible content and restart outcome
- Unknowns, alternative explanations and redacted evidence

Follow the [contribution guide](../CONTRIBUTING.md). Reports of partial-width projection are welcome.
