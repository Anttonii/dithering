import argparse
import os

from src.dithering import apply_dithering


def parse_args():
    parser = argparse.ArgumentParser(description="Apply dithering to images.")

    parser.add_argument(
        "--input",
        type=str,
        required=True,
        help="Path to the input image file.",
    )

    parser.add_argument(
        "--output",
        type=str,
        required=False,
        help="Path to save the dithered image file.",
        default="output.jpg",
    )

    parser.add_argument(
        "--method",
        type=str,
        choices=["floyd", "atkinson"],
        required=False,
        default="floyd",
        help="Dithering method to use.",
    )

    parser.add_argument(
        "--rotate",
        type=int,
        choices=[0, 90, 180, 270],
        required=False,
        default=0,
        help="Rotate the image by the specified degrees before processing.",
    )

    parser.add_argument(
        "--max_width",
        type=int,
        required=False,
        default=-1,
        help="Maximum width of the image. Images wider than this will be resized. When set to -1, no resizing is done.",
    )

    return parser.parse_args()


def main():
    args = parse_args()

    print(f"Input file: {args.input}")
    print(f"Output file: {args.output}")
    print(f"Dithering method: {args.method}")
    print(f"Rotate: {args.rotate} degrees")
    print(f"Max width: {args.max_width}")

    assert os.path.isfile(args.input), "Input file does not exist."
    assert isinstance(args.method, str) and args.method in [
        "floyd",
        "atkinson",
    ], "Invalid dithering method."

    apply_dithering(
        args.input, args.output, args.method, args.rotate, args.max_width
    )


if __name__ == "__main__":
    main()
