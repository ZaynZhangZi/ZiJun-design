"""Check WCAG 2.2 contrast for supplied pairs of rendered sRGB colors."""

import argparse

from generate_palettes import contrast, parse_seed


TARGETS = {
    "text-aa": 4.5,
    "large-text-aa": 3,
    "non-text-aa": 3,
    "text-aaa": 7,
}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--pair",
        action="append",
        nargs=4,
        required=True,
        metavar=("LABEL", "FOREGROUND", "BACKGROUND", "TARGET"),
        help=f"Repeat for each pair. Use 3- or 6-digit sRGB hex and a target of {', '.join(TARGETS)}.",
    )
    args = parser.parse_args()

    results = []
    for label, foreground, background, target in args.pair:
        if target not in TARGETS:
            parser.error(f"{label}: unknown target {target!r}. Choose from {', '.join(TARGETS)}.")
        try:
            ratio = contrast(parse_seed(foreground), parse_seed(background))
        except argparse.ArgumentTypeError as error:
            parser.error(f"{label}: {error}")
        results.append((label, ratio, target))

    all_passed = True
    for label, ratio, target in results:
        required = TARGETS[target]
        passed = ratio >= required
        status = "PASS" if passed else "FAIL"
        ratio_text = f"{ratio:.6g}"
        # Show extra precision if rounding makes a failure look like a pass.
        if not passed and float(ratio_text) >= required:
            ratio_text = str(ratio)
        print(f"{label}: {status} {ratio_text}:1 (requires {required:g}:1, {target})")
        all_passed = all_passed and passed

    return 0 if all_passed else 1


if __name__ == "__main__":
    raise SystemExit(main())
