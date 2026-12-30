# HU6 Projection Renderer 0.3 · Dual Display (MIT)

Open index.html locally in Chrome or Edge. No server, npm installation or network connection is required. Try the test pattern, or open a locally authorized PNG, JPEG, WebP or browser-supported video. Video playback is silent. Press Escape to leave fullscreen. Tap in the normal preview to see the mapping. Media stays in memory.

## Dual-display example using the W213 facelift

Play the 45-second route or move the route slider and switch between dials, a wide map and turn guidance. The center display keeps its own source. Choose a test pattern for geometry checks or load local media. Fullscreen pair shows both panels together. All route and instrument data is simulated. Both 1920 × 720 canvases are design assumptions. See the [display report](https://github.com/time4cs/mercedes-ntg6-hu6-research/blob/main/research/display-architecture.md#w213-facelift-dual-display).

## Two local videos

Choose Open cluster video, then Open image or video on the center display. Each silent loop has its own decoder, pause button and scaling mode. Switching to a route layout releases the cluster video. Selecting a test pattern releases the center video. Codec availability and smooth simultaneous playback depend on the browser and device.

## Scope

This standalone browser reference implements one piece of a projection system. It renders decoded frames. It does not communicate with a vehicle or iPhone, implement CarPlay negotiation, modify RemoteUI or activate vehicle features. No API 081 integration or FreshUp compatibility has been verified. No third-party archive code is included.

The 1920 × 720 target and the distinction between changing stream resolution and scaling an image come from the project's public [evidence review](https://github.com/time4cs/mercedes-ntg6-hu6-research/blob/main/research/remoteui-and-config.md). The 1280 × 708 preset models a reported visible window only. True negotiated video dimensions remain unknown. Models assume square pixels, centered content and no reserved dashboard regions.

## API

- Projection.select(offered,current) returns the offered 1920 × 720 object when present, otherwise the advertised current resolution or null. This pure helper does not request or negotiate a mode. The viewer reads actual media dimensions.
- Projection.draw(canvas,source,mode) renders an image, video or canvas using its intrinsic dimensions. It returns the transform. Set the canvas backing resolution to match the physical panel.
- Projection.layout(w,h,panelWidth,panelHeight,mode) returns the same geometry without a DOM. Use transform.touch(x,y) with panel pixel coordinates. It returns source coordinates or null for a point outside the projected image. No input is forwarded.
- Fit preserves all input and aspect ratio. Crop preserves shape but cuts content. Stretch can distort proportions. A 1920 × 720 file may already be stretched. A native dimension match alone cannot demonstrate increased map coverage.

Run node test.cjs for geometry and selection tests. For a real comparison, record the exact build, offered and negotiated dimensions, visible viewport, map landmarks at fixed zoom and touch alignment separately.
