# Firmware research

**For research and development purposes only.**

## Equipment mentioned in the Windows guide

The guide describes a setup for Mercedes-Benz MBUX NTG6 / HU6. Its equipment list applies to that workflow. We have not verified that the UF2 file in this folder belongs to the same workflow or is compatible with a particular vehicle.

| Equipment | Role in the guide |
| --- | --- |
| Windows laptop or desktop with Bluetooth and Ethernet | Hosts the desktop application. A laptop without an Ethernet socket needs a compatible Ethernet adapter. |
| BMW ENET cable | Provides the vehicle diagnostic connection. It is separate from the USB cable used for the board. |
| Raspberry Pi Pico 2 W (RP2350) | The wireless board specified in the guide. The standard Pico 2 lacks built-in Wi-Fi. |
| USB data cable | The board uses Micro-USB Type-B. The computer end may be USB-A or USB-C. A charge-only cable cannot transfer data. |
| 2.4 GHz Wi-Fi network | The wireless setup described in the guide requires 2.4 GHz availability. |

## What writing firmware means

A UF2 file is a firmware image for a microcontroller. Saving it on a laptop, programming the board and changing the vehicle's projection layout are three separate events. The presence of a file on disk does not show that the board was programmed successfully.

The [offline tools](../tools/) can inspect file metadata without a board, vehicle, ENET cable or Windows application. The [UF2 observations](../research/firmware-analysis.md) do not establish authenticity or what the image does when connected to a vehicle. The project has not verified a safe installation or recovery procedure for this image.

See the [disconnected bench results](../research/macos-bench.md) and [security guidelines](../SECURITY.md). Keep file fingerprints, credentials and vehicle identifiers out of public reports. A public file can still be identified from its contents.
