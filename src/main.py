from .image_loader import load_image
from .grayscale import convert_to_grayscale
from .statistics import analyze_image, classify_intensity
from .histogram import analyze_distribution
from .visualization import visualize_analysis


def print_report(stats, categories):
    """Print a readable image analysis report."""

    print("\n========== IMAGE ANALYSIS ==========")

    for key, value in stats.items():
        if isinstance(value, float):
            print(f"{key}: {value:.2f}")
        else:
            print(f"{key}: {value}")

    print("\n====== INTENSITY DISTRIBUTION ======")

    print(
        f"Dark pixels: "
        f"{categories['dark_percentage']:.2f}%"
    )

    print(
        f"Mid-tone pixels: "
        f"{categories['mid_percentage']:.2f}%"
    )

    print(
        f"Bright pixels: "
        f"{categories['bright_percentage']:.2f}%"
    )


def main():
    parser = argparse.ArgumentParser(
        description="Grayscale Image Analyzer"
    )

    parser.add_argument(
        "--image",
        default="images/input.jpg",
        help="Path to the input image."
    )

    parser.add_argument(
        "--output",
        default="outputs",
        help="Directory for generated outputs."
    )

    args = parser.parse_args()

    # 1. Load image.
    image = load_image(args.image)

    # 2. Convert to grayscale.
    gray = convert_to_grayscale(image)

    # 3. Calculate statistics.
    stats = analyze_image(gray)

    # 4. Classify intensity values.
    categories = classify_intensity(gray)

    # 5. Calculate histogram, PDF, and CDF.
    distribution = analyze_distribution(gray)

    # 6. Print analysis report.
    print_report(stats, categories)

    # 7. Visualize and save results.
    visualize_analysis(
        image,
        gray,
        distribution["histogram"],
        distribution["cdf"],
        output_dir=args.output
    )


if __name__ == "__main__":
    main()