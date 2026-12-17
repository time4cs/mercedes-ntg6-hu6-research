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
