# Display architecture and measurement

The working model separates the image supplied by the phone, the area assigned to projection by HU6 and the visible panel. The location of any width limit remains unknown.

| Layer | Record | Common source of error |
| --- | --- | --- |
| Phone projection | Negotiated width and height if documented | A configuration value may differ from the actual stream |
| HU6 viewport | Visible projection bounds and factory controls | A reserved sidebar reduces the usable area |
| Physical display | Active width and height, excluding the bezel | A diagonal measurement alone cannot establish resolution |

## Reading a comparison

Suppose a map occupies 960 of 1280 active horizontal pixels. Coverage is 75%. If a wider input still occupies 960 pixels, the visible area has not grown. If the map fills the panel, compare landmarks at a fixed zoom and check circular controls for distortion. A larger area may show stretched or cropped content.

The reported 1280 and 1920 values are candidates for comparison. Neither establishes the native panel resolution. Record unknown dimensions explicitly and keep CarPlay and Android Auto results separate.

See [the reported configuration fields](fullscreen-coding.md).

## Compare matched observations

![Synthetic example with a sidebar, a wider field with additional blue markers, a cropped view missing triangles and a stretched circle.](projection-comparison.svg)

See the [paired measurement report](paired-projection.md) for the landmark method, synthetic inputs and limits.

## W213 facelift dual display

[Try HU6 Projection Renderer v0.3](https://time4cs.github.io/mercedes-ntg6-hu6-research/projection-renderer.html) · [MIT source](../tools/projection/)

The simulator uses two independent 1920 × 720 reference canvases. We chose the same dimensions for layout comparisons. Physical panel dimensions, negotiated video sizes and available drawing regions on the W213 example remain unverified. The speed, route, gauges and media card are synthetic.

### Platform support and open questions

- [Apple, Advances in CarPlay Systems, WWDC 2019](https://developer.apple.com/videos/play/wwdc2019/252/) describes multiple H.264 streams for supported instrument clusters, including separate map and maneuver views. A turn prompt alone cannot establish video map support.
- [Google, View a map in the cluster](https://developer.android.com/design/ui/cars/guides/app-types/view-map-in-cluster) describes a separate, noninteractive navigation view during active guidance. Test Android Auto and CarPlay independently.
- [Tencent Keen Lab, MBUX architecture overview](https://keenlab.tencent.com/en/whitepapers/Mercedes_Benz_Security_Research_Report_Final.pdf#page=10) documents a studied NTG6 architecture with distinct head unit and cluster components. Its Linux and Qt observations do not establish which projection features a particular W213 build exposes.
- [MBTools, MBUX guide](https://mbtools.com/guide/mbux) reports a FreshUp-specific caveat for Android Auto fullscreen at API 081. This concerns center display layout. Cluster compatibility remains an independent question.

### Repeatable comparison

1. Select the media demo and play the route or move the slider. Only the cluster should change. Compare the same distance in all three cluster layouts.
2. Keep the route position fixed and switch the center to 1280 × 720. Fit should use 66.7% of the panel. Crop should retain 66.7% of the source. Stretch should change the circles into ovals. The cluster should stay unchanged.
3. For an owner observation with the vehicle parked, record model, market, full build, FreshUp, cluster configuration, phone OS and connection type. Compare the cluster before, during and after phone guidance with factory navigation inactive. Switch the center to media. Record map, turn prompts or neither, and redact locations and personal identifiers. Mark the source unknown unless independently established.

**Example configuration** — W213 facelift, ECE, API 081. No vehicle validation, wireless negotiation or second stream capture has been performed by this renderer.
