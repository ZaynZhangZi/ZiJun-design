"""Generate accessible starting palettes from a single sRGB seed color."""

import argparse
import colorsys
import json
import re


BLACK = (0, 0, 0)
WHITE = (255, 255, 255)

# The surface hue offset, saturation multiplier, and decorative hue offsets.
SCHEMES = {
    "monochrome": (0, 0.36, ()),
    "analogous": (-30, 0.42, (30,)),
    "split-complementary": (150, 0.28, (150, 210)),
    "neutral": (0, 0, ()),
}

SURFACE_LIGHTNESS = {
    "light": {
        "background": 0.95,
        "surface": 0.985,
        "surface-muted": 0.90,
        "surface-elevated": 0.995,
    },
    "dark": {
        "background": 0.09,
        "surface": 0.13,
        "surface-muted": 0.17,
        "surface-elevated": 0.22,
    },
}


def parse_seed(value):
    digits = value[1:] if value.startswith("#") else value
    if not re.fullmatch(r"(?:[0-9a-fA-F]{3}|[0-9a-fA-F]{6})", digits):
        raise argparse.ArgumentTypeError("use a 3- or 6-digit sRGB hex color")
    if len(digits) == 3:
        digits = "".join(digit * 2 for digit in digits)
    return tuple(int(digits[index:index + 2], 16) for index in (0, 2, 4))


def to_hex(color):
    return "#" + "".join(f"{channel:02X}" for channel in color)


def hsl(hue, lightness, saturation):
    return tuple(
        round(channel * 255)
        for channel in colorsys.hls_to_rgb(hue % 1, lightness, saturation)
    )


def luminance(color):
    # WCAG 2.2 relative luminance for sRGB.
    rgb = (channel / 255 for channel in color)
    linear = [
        channel / 12.92 if channel <= 0.04045 else ((channel + 0.055) / 1.055) ** 2.4
        for channel in rgb
    ]
    return sum(channel * weight for channel, weight in zip(linear, (0.2126, 0.7152, 0.0722)))


def contrast(first, second):
    low, high = sorted((luminance(first), luminance(second)))
    return (high + 0.05) / (low + 0.05)


def minimum_contrast(color, surfaces):
    return min(contrast(color, surface) for surface in surfaces)


def adjust_contrast(color, surfaces, target_ratio, endpoint):
    """Return the first 8-bit tint or shade that meets the ratio on all surfaces."""
    for step in range(101):
        candidate = tuple(
            round((start * (100 - step) + end * step) / 100)
            for start, end in zip(color, endpoint)
        )
        if minimum_contrast(candidate, surfaces) >= target_ratio:
            return candidate
    raise ValueError("The surface presets cannot support the requested contrast.")


def generate_palette(seed, hue, saturation, scheme, mode):
    base_offset, surface_strength, decorative_offsets = SCHEMES[scheme]
    base_hue = hue + base_offset / 360
    surface_saturation = min(saturation * surface_strength, 0.32)
    surface_tokens = {
        name: hsl(base_hue, lightness, surface_saturation)
        for name, lightness in SURFACE_LIGHTNESS[mode].items()
    }
    surfaces = tuple(surface_tokens.values())
    endpoint = BLACK if mode == "light" else WHITE
    text_lightness, secondary_lightness = (0.14, 0.36) if mode == "light" else (0.94, 0.74)

    text = adjust_contrast(
        hsl(base_hue, text_lightness, surface_saturation), surfaces, 4.5, endpoint
    )
    secondary = adjust_contrast(
        hsl(base_hue, secondary_lightness, surface_saturation), surfaces, 4.5, endpoint
    )
    accent = adjust_contrast(seed, surfaces, 4.5, endpoint)
    on_accent = max((BLACK, WHITE), key=lambda color: contrast(color, accent))
    border = adjust_contrast(hsl(base_hue, 0.50, surface_saturation), surfaces, 3, endpoint)

    tokens = {
        **surface_tokens,
        "text": text,
        "text-secondary": secondary,
        "accent": accent,
        "on-accent": on_accent,
        "border": border,
    }
    return {
        "scheme": scheme,
        "mode": mode,
        "tokens": {f"--zj-{name}": to_hex(color) for name, color in tokens.items()},
        "decorative_colors": [
            to_hex(hsl(hue + offset / 360, 0.56, min(saturation, 0.75)))
            for offset in decorative_offsets
        ],
        "contrast": {
            "text_on_surfaces": round(minimum_contrast(text, surfaces), 3),
            "secondary_text_on_surfaces": round(minimum_contrast(secondary, surfaces), 3),
            "accent_on_surfaces": round(minimum_contrast(accent, surfaces), 3),
            "on_accent": round(contrast(on_accent, accent), 3),
            "border_on_surfaces": round(minimum_contrast(border, surfaces), 3),
        },
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("seed", type=parse_seed, help="3- or 6-digit sRGB hex color")
    parser.add_argument("--mode", choices=("light", "dark", "both"), default="both")
    args = parser.parse_args()

    hue, _, saturation = colorsys.rgb_to_hls(*(channel / 255 for channel in args.seed))
    # Near grays have unstable hues. Keep their surface palette neutral.
    schemes = ("neutral",) if max(args.seed) - min(args.seed) <= 4 else tuple(SCHEMES)
    modes = ("light", "dark") if args.mode == "both" else (args.mode,)
    output = {
        "seed": to_hex(args.seed),
        "palettes": [
            generate_palette(args.seed, hue, saturation, scheme, mode)
            for mode in modes
            for scheme in schemes
        ],
    }
    print(json.dumps(output, indent=2))


if __name__ == "__main__":
    main()
