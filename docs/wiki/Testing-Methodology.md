## Measure the same scene twice

Keep the vehicle parked. Choose a scene without personal addresses. Fix the phone, app version, orientation, zoom and center position. Record the full build and the connection type for each observation.

```mermaid
flowchart TD
    A[Two observations] --> B{Same build and scene?}
    B -->|No| C[Keep separate records]
    B -->|Yes| D[Measure the active rectangles]
    D --> E[Compare landmarks and control shapes]
    E --> F[Record touch alignment and uncertainty]
```

### Worked example

A 1280 × 708 window on a 1920 × 720 reference panel uses 1280 / 1920 = **66.7% of the width**. Its area occupies (1280 × 708) / (1920 × 720) = **65.6%**. Exclude the bezel from both measurements.

If the second view fills the panel, check whether new landmarks appear at the edges. Wider circles suggest stretching. Missing top or bottom landmarks suggest cropping. A changed zoom makes the comparison inconclusive.

[Record a measurement](https://github.com/time4cs/mercedes-ntg6-hu6-research/blob/main/research/measurement-report-template.md) · [Compare two views](https://github.com/time4cs/mercedes-ntg6-hu6-research/blob/main/research/paired-projection.md)
