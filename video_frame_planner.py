"""Compute aspect-ratio-safe centered crop and letterbox dimensions for source video."""
import argparse
import json
from fractions import Fraction


def dimensions(source_width, source_height, target_width, target_height):
    if min(source_width, source_height, target_width, target_height) <= 0:
        raise ValueError('All dimensions must be positive integers.')
    source = Fraction(source_width, source_height)
    target = Fraction(target_width, target_height)
    if source > target:
        crop_width = max(1, int(source_height * target))
        crop_height = source_height
    else:
        crop_width = source_width
        crop_height = max(1, int(source_width / target))
    scale = min(Fraction(target_width, source_width), Fraction(target_height, source_height))
    fit_width = max(1, int(source_width * scale))
    fit_height = max(1, int(source_height * scale))
    return {
        'center_crop': {'x': (source_width - crop_width) // 2, 'y': (source_height - crop_height) // 2, 'width': crop_width, 'height': crop_height},
        'fit_inside': {'x': (target_width - fit_width) // 2, 'y': (target_height - fit_height) // 2, 'width': fit_width, 'height': fit_height},
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('source_width', type=int)
    parser.add_argument('source_height', type=int)
    parser.add_argument('target_width', type=int)
    parser.add_argument('target_height', type=int)
    args = parser.parse_args()
    try:
        result = dimensions(args.source_width, args.source_height, args.target_width, args.target_height)
    except ValueError as exc:
        parser.error(str(exc))
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()
