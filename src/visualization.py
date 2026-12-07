from pathlib import Path

import cv2
import matplotlib.pyplot as plt


def visualize_analysis(
    original,
    gray,
    histogram,
    cdf,
    output_dir="outputs"
):
    """
    Display and save the image analysis visualization.
    """
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    fig, axes = plt.subplots(2, 2, figsize=(12, 9))

    # Original image: convert BGR to RGB for Matplotlib.
    original_rgb = cv2.cvtColor(
        original,
        cv2.COLOR_BGR2RGB
    )

    axes[0, 0].imshow(original_rgb)
    axes[0, 0].set_title("Original Image")
    axes[0, 0].axis("off")

    # Grayscale image.
    axes[0, 1].imshow(
        gray,
        cmap="gray",
        vmin=0,
        vmax=255
    )
    axes[0, 1].set_title("Grayscale Image")
    axes[0, 1].axis("off")

    # Histogram.
    axes[1, 0].plot(range(256), histogram)
    axes[1, 0].set_title("Intensity Histogram")
    axes[1, 0].set_xlabel("Intensity")
    axes[1, 0].set_ylabel("Pixel Count")
    axes[1, 0].set_xlim(0, 255)

    # CDF.
    axes[1, 1].plot(range(256), cdf)
    axes[1, 1].set_title("Cumulative Distribution (CDF)")
    axes[1, 1].set_xlabel("Intensity")
    axes[1, 1].set_ylabel("Cumulative Probability")
    axes[1, 1].set_xlim(0, 255)
    axes[1, 1].set_ylim(0, 1)

    plt.tight_layout()

    # Save grayscale image.
    cv2.imwrite(
        str(output_dir / "grayscale.png"),
        gray
    )

    # Save analysis figure.
    fig.savefig(
        output_dir / "analysis.png",
        dpi=150,
        bbox_inches="tight"
    )

    plt.show()
    plt.close(fig)