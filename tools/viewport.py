# SPDX-License-Identifier: MIT
"""Compare visible projection bounds with the active panel, in the same units."""
import argparse


def coverage(panel_width, panel_height, width, height):
    if min(panel_width, panel_height, width, height) <= 0:
        raise ValueError("All dimensions must be positive.")
    if width > panel_width or height > panel_height:
        raise ValueError("Visible bounds must fit inside the panel.")
    x, y = width / panel_width, height / panel_height
    return x, y, x * y


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ("panel_width", "panel_height", "visible_width", "visible_height"):
        parser.add_argument(name, type=int)
    args = parser.parse_args()
    try:
        x, y, area = coverage(args.panel_width, args.panel_height,
                              args.visible_width, args.visible_height)
    except ValueError as exc:
        parser.error(str(exc))
    print(f"Width {x:.2%} | Height {y:.2%} | Rectangular area {area:.2%}")
