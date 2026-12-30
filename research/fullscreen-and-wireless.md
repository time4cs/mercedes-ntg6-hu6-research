# How NTG6 gained full-width and wireless phone projection

**Short answer.** Commercial tools now offer full-width Apple CarPlay and Android Auto on supported first-generation MBUX systems. [MBTools documents separate controls for wired, wireless and full-screen use](https://mbtools.com/guide/mbux). That distinction explains why a car can have a wide map over USB and still need a cable, or connect wirelessly and still show side margins.

## Why did it take years?

A wide panel was already in the car. The phone projects into a window allocated by the head unit. Making that window wider requires the two systems to agree on a useful picture and the car to display it correctly. A wider physical screen alone cannot change that agreement.

* **2018** — [Contemporary coverage of MBUX](https://www.macrumors.com/2018/05/04/mercedes-benz-wireless-carplay-mbux/) discussed wireless CarPlay plans. A plan cannot establish what shipped on a particular model.
* **17 January 2025** — [Kaspersky published its first-generation MBUX research](https://securelist.com/mercedes-benz-head-unit-security-research/115218/). It documented security weaknesses. It did not announce a fullscreen feature or establish when anyone first achieved it.
* **Commercial availability** — [MBTools](https://mbtools.com/guide/mbux) and [Mercedescoding](https://hu6.mercedescoding.ch/en/guide.html) describe HU6 feature activation. Their guides establish what they offer. Neither provides a dated history of the first successful modification.

The sources leave the exact interval and first developer unknown. We cannot substantiate a five-year technical barrier or attribute the commercial release to one disclosure.

## What changed on screen?

On one [reported API 081 CarPlay baseline](firmware-compatibility.md), a 1920 × 720 panel showed a 1280 × 708 window. At the same height and scale, 1920 pixels would provide 50% more horizontal space than 1280. That is a geometric example, not a measured after-state.

The [community reconstruction](archive-review.md) points to projection settings and the RemoteUI renderer as possible parts of the CarPlay change. A phone can supply a wider frame, the receiver can allocate a wider surface, and touch positions must still match. We lack a matched pair from the same head unit and software build. The CarPlay material cannot establish Android Auto's implementation.

**A useful visual test** is to keep map zoom, center, orientation and phone constant while parked. Look for additional landmarks on both sides, unchanged top and bottom landmarks, round icons and accurate touch positions. Stretching distorts circles. Cropping loses content. Neither demonstrates additional map coverage.

## What does the Pico do?

[Mercedescoding describes a communications adapter](https://hu6.mercedescoding.ch/en/guide.html). MBTools documents a Pico 2 W during setup. A communications link, administrator privileges on the head unit, and a change to the projection layout are three distinct things. The [public CVE-2023-34404 advisory](https://github.com/klsecservices/Advisories/blob/master/K-Mercedes-Benz-2023-009.md) establishes a vulnerability. It does not identify which commercial firmware uses it, whether a given unit grants root, or which display settings change. The setup board also cannot establish how the phone connects during ordinary use.

## Wireless with and without a USB adapter

| Connection | What the driver sees | What the evidence means |
| --- | --- | --- |
| Direct wireless CarPlay | iPhone connects to the car with Bluetooth and Wi-Fi enabled | [Apple requires a compatible receiver](https://support.apple.com/en-us/108415). MBTools advertises this option on compatible firmware. |
| Direct wireless Android Auto | A compatible phone connects to a compatible car without USB | [Google lists phone, 5 GHz Wi-Fi and receiver requirements](https://support.google.com/androidauto/answer/6348019?hl=en). MBTools lists this option separately. |
| USB wireless adapter | The phone connects wirelessly to a device plugged into the car | The car can still use wired projection. This demonstrates the adapter's capability. |

A direct connection after modification does not prove factory support. The Wi-Fi used by a programming accessory during setup is separate from the phone's wireless projection session.

## How can owners check their NTG6 configuration?

MBTools specifically warns that **FreshUp3_4 may require an update for fullscreen Android Auto even at API 081**. Record the full software release and an explicit FreshUp source. For each phone, record the wired baseline, then whether projection reconnects after a fresh start with all USB accessories removed. Measure the visible window separately for each connection. Report adapter results separately. An unsuccessful test is useful too.

[View the registry](https://time4cs.github.io/mercedes-ntg6-hu6-research/firmware-registry.html) · [Submit one parked observation](https://github.com/time4cs/mercedes-ntg6-hu6-research/issues/new?template=measurement-report.yml)
