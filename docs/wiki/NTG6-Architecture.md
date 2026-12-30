## Where does the visible image come from?

NTG6 is the MBUX generation studied here. HU6 refers to the head unit. The diagram is a measurement model. It shows where to look for evidence without assuming a specific internal implementation.

```mermaid
flowchart TD
    A[Phone projection session] --> B[Decoded image]
    B --> C[HU6 layout and scaling]
    C --> D[Center display]
    E[Vehicle controls] --> C
    A -. Optional navigation data .-> F[Instrument cluster]
```

| Layer | Useful observation | Common ambiguity |
|---|---|---|
| Phone | Documented stream dimensions | A screenshot may have been resized |
| HU6 | Projected rectangle and reserved controls | The viewport may be smaller than the stream |
| Panel | Active bounds excluding the bezel | The diagonal alone cannot tell you the pixel count |
| Cluster | Turn card, map or neither | Factory navigation may still be active |

A panel can keep the same physical resolution across different layouts. Start with the [display architecture notes](https://github.com/time4cs/mercedes-ntg6-hu6-research/blob/main/research/display-architecture.md) and follow the [measurement guide](https://github.com/time4cs/mercedes-ntg6-hu6-research/wiki/Testing-Methodology).
