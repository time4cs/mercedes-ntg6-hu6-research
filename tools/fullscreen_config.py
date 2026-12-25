#!/usr/bin/env python3
"""Candidate full-width Android Auto projection config values for HU6.

This is an offline helper that only does arithmetic and prints text. It does
NOT touch any device, make any network request, apply any change, or contain
any exploit. It computes *candidate* Android Auto configuration values for
full-width projection from the relationships documented in
``research/remoteui-and-config.md`` and can check a provided set for
consistency.

IMPORTANT: the values here are a hypothesis derived from static analysis, not a
tested coding procedure. Applying them requires access you are authorized to
have, and may be specific to a particular firmware build. After any change,
verify on the real panel that circular icons keep their shape (watch for
stretching or cropping) and that content is not cut off.

Documented baseline -> full-width values (1280 -> 1920 example):

    Field              original       modified
    screenWidth        1200 or 1280   1920
    displayWidth       1280           1920
    density            360            240
    actualDensity      300            200
    pixelAspectRatio   1.5            1.0

See research/remoteui-and-config.md for the source and the open questions.

Usage:
    python3 tools/fullscreen_config.py --panel-width 1920
    python3 tools/fullscreen_config.py --panel-width 1920 --baseline-width 1280
    python3 tools/fullscreen_config.py --check screenWidth=1920 displayWidth=1920 \\
            density=240 actualDensity=200 pixelAspectRatio=1.0
"""

import argparse
import sys

# Documented baseline reference values (the "original"/factory column above).
BASELINE_WIDTH = 1280
BASELINE_DENSITY = 360
BASELINE_ACTUAL_DENSITY = 300
BASELINE_PIXEL_ASPECT = 1.5
FULLWIDTH_PIXEL_ASPECT = 1.0

DISCLAIMER = (
    "NOTE: candidate values are a hypothesis from static analysis, not a tested\n"
    "      coding procedure. Applying them needs authorized access and may be\n"
    "      build-specific. Verify circular icons keep their shape (no stretch or\n"
    "      crop) on the real panel. See research/remoteui-and-config.md."
)


def _round_int(value):
    """Round to the nearest integer (half away from zero), returning an int."""
    import math
    return int(math.floor(value + 0.5)) if value >= 0 else int(math.ceil(value - 0.5))


def generate(panel_width, baseline_width):
    """Return candidate full-width values for the given panel width.

    Density-type fields scale by baseline_width / panel_width, which reproduces
    the documented 1280 -> 1920 change (360 -> 240, 300 -> 200). Width fields are
    set to the panel width. Pixel aspect ratio targets 1.0.
    """
    if panel_width <= 0 or baseline_width <= 0:
        raise ValueError("widths must be positive")
    factor = baseline_width / panel_width
    return {
        "screenWidth": panel_width,
        "displayWidth": panel_width,
        "density": _round_int(BASELINE_DENSITY * factor),
        "actualDensity": _round_int(BASELINE_ACTUAL_DENSITY * factor),
        "pixelAspectRatio": round(FULLWIDTH_PIXEL_ASPECT, 3),
    }


def _fmt_aspect(value):
    text = ("%g" % value)
    return text if "." in text else text + ".0"


def print_generate(panel_width, baseline_width):
    values = generate(panel_width, baseline_width)
    baseline = {
        "screenWidth": baseline_width,
        "displayWidth": baseline_width,
        "density": BASELINE_DENSITY,
        "actualDensity": BASELINE_ACTUAL_DENSITY,
        "pixelAspectRatio": _fmt_aspect(BASELINE_PIXEL_ASPECT),
    }
    print("Candidate Android Auto full-width config")
    print("  panel width %d px  (baseline %d px)\n" % (panel_width, baseline_width))
    header = "%-18s %-14s %-14s" % ("Field", "Baseline", "Full-width")
    print(header)
    print("-" * len(header))
    order = ["screenWidth", "displayWidth", "density", "actualDensity", "pixelAspectRatio"]
    for field in order:
        mod = values[field]
        mod_text = _fmt_aspect(mod) if field == "pixelAspectRatio" else str(mod)
        print("%-18s %-14s %-14s" % (field, baseline[field], mod_text))
    print()
    print(DISCLAIMER)


def _parse_pairs(pairs):
    parsed = {}
    for pair in pairs:
        if "=" not in pair:
            raise ValueError("expected key=value, got %r" % pair)
        key, _, raw = pair.partition("=")
        key = key.strip()
        raw = raw.strip()
        if key in ("screenWidth", "displayWidth", "density", "actualDensity"):
            parsed[key] = int(raw)
        elif key == "pixelAspectRatio":
            parsed[key] = float(raw)
        else:
            parsed[key] = raw
    return parsed


def check(pairs, panel_width=None):
    """Check a provided set of values for consistency with a full-width target.

    Returns (ok, messages). If panel_width is None it is inferred from
    displayWidth (or screenWidth).
    """
    values = _parse_pairs(pairs)
    messages = []
    ok = True

    def note(condition, good, bad):
        nonlocal ok
        if condition:
            messages.append("  ok   " + good)
        else:
            ok = False
            messages.append("  WARN " + bad)

    width = panel_width
    if width is None:
        width = values.get("displayWidth", values.get("screenWidth"))
    if width is None:
        return False, ["  WARN no width given; pass --panel-width or include displayWidth"]

    sw = values.get("screenWidth")
    dw = values.get("displayWidth")
    if sw is not None:
        note(sw == width, "screenWidth=%d matches panel" % sw,
             "screenWidth=%s is not the panel width %d" % (sw, width))
    if dw is not None:
        note(dw == width, "displayWidth=%d matches panel" % dw,
             "displayWidth=%s is not the panel width %d" % (dw, width))
    if sw is not None and dw is not None:
        note(sw == dw, "screenWidth == displayWidth",
             "screenWidth (%s) != displayWidth (%s)" % (sw, dw))

    par = values.get("pixelAspectRatio")
    if par is not None:
        note(abs(par - FULLWIDTH_PIXEL_ASPECT) < 1e-6,
             "pixelAspectRatio=%s (square pixels)" % _fmt_aspect(par),
             "pixelAspectRatio=%s is not 1.0 (expected for full width)" % _fmt_aspect(par))

    density = values.get("density")
    if density is not None:
        note(density < BASELINE_DENSITY,
             "density=%d is reduced from baseline %d" % (density, BASELINE_DENSITY),
             "density=%d is not below baseline %d" % (density, BASELINE_DENSITY))
    adensity = values.get("actualDensity")
    if adensity is not None:
        note(adensity < BASELINE_ACTUAL_DENSITY,
             "actualDensity=%d is reduced from baseline %d" % (adensity, BASELINE_ACTUAL_DENSITY),
             "actualDensity=%d is not below baseline %d" % (adensity, BASELINE_ACTUAL_DENSITY))

    return ok, messages


def print_check(pairs, panel_width):
    ok, messages = check(pairs, panel_width)
    print("Consistency check for a full-width Android Auto target\n")
    for line in messages:
        print(line)
    print()
    print("Result: %s" % ("consistent with full width" if ok else "see warnings above"))
    print()
    print(DISCLAIMER)
    return ok


def build_parser():
    parser = argparse.ArgumentParser(
        description="Candidate full-width Android Auto projection config values for HU6 "
                    "(offline arithmetic only; not a tested coding procedure).",
        epilog="Values are a hypothesis from static analysis. See research/remoteui-and-config.md.",
    )
    parser.add_argument("--panel-width", type=int,
                        help="Target panel width in pixels (e.g. 1920).")
    parser.add_argument("--baseline-width", type=int, default=BASELINE_WIDTH,
                        help="Baseline (factory) width in pixels (default %d)." % BASELINE_WIDTH)
    parser.add_argument("--check", nargs="+", metavar="key=value",
                        help="Check a provided set of values, e.g. screenWidth=1920 density=240.")
    return parser


def main(argv=None):
    parser = build_parser()
    args = parser.parse_args(argv)
    if args.check:
        ok = print_check(args.check, args.panel_width)
        return 0 if ok else 1
    if args.panel_width is not None:
        print_generate(args.panel_width, args.baseline_width)
        return 0
    parser.print_help()
    return 2


if __name__ == "__main__":
    sys.exit(main())
