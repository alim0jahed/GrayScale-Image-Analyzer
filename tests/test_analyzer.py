import numpy as np
import pytest

from src.grayscale import convert_to_grayscale
from src.statistics import analyze_image, classify_intensity
from src.histogram import (
    calculate_histogram,
    calculate_pdf,
    calculate_cdf
)


def test_grayscale_output_shape_and_type():
    image = np.zeros((10, 10, 3), dtype=np.uint8)

    gray = convert_to_grayscale(image)

    assert gray.shape == (10, 10)
    assert gray.dtype == np.uint8


def test_grayscale_black_image():
    image = np.zeros((5, 5, 3), dtype=np.uint8)

    gray = convert_to_grayscale(image)

    assert np.all(gray == 0)


def test_grayscale_white_image():
    image = np.full((5, 5, 3), 255, dtype=np.uint8)

    gray = convert_to_grayscale(image)

    assert np.all(gray == 255)


def test_histogram_pixel_count():
    gray = np.array(
        [[0, 0, 100],
         [100, 200, 255]],
        dtype=np.uint8
    )

    histogram = calculate_histogram(gray)

    assert histogram.sum() == gray.size
    assert histogram[0] == 2
    assert histogram[100] == 2
    assert histogram[200] == 1
    assert histogram[255] == 1


def test_pdf_and_cdf():
    gray = np.array(
        [[0, 0, 100],
         [100, 200, 255]],
        dtype=np.uint8
    )

    histogram = calculate_histogram(gray)
    pdf = calculate_pdf(histogram)
    cdf = calculate_cdf(pdf)

    assert np.isclose(pdf.sum(), 1.0)
    assert np.isclose(cdf[-1], 1.0)
    assert np.all(np.diff(cdf) >= 0)


def test_image_statistics():
    gray = np.array(
        [[0, 100],
         [200, 255]],
        dtype=np.uint8
    )

    stats = analyze_image(gray)

    assert stats["width"] == 2
    assert stats["height"] == 2
    assert stats["total_pixels"] == 4
    assert stats["minimum"] == 0
    assert stats["maximum"] == 255
    assert stats["mean"] == pytest.approx(138.75)


def test_intensity_classification():
    gray = np.array(
        [[0, 85],
         [100, 170],
         [200, 255]],
        dtype=np.uint8
    )

    result = classify_intensity(gray)

    assert result["dark_percentage"] == pytest.approx(2 / 6 * 100)
    assert result["mid_percentage"] == pytest.approx(2 / 6 * 100)
    assert result["bright_percentage"] == pytest.approx(2 / 6 * 100)


def test_invalid_grayscale_input():
    color_image = np.zeros((10, 10, 3), dtype=np.uint8)

    with pytest.raises(ValueError):
        analyze_image(color_image)