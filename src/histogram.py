import numpy as np


def calculate_histogram(gray):
    """
    Calculate a 256-bin histogram for a uint8 grayscale image.
    """
    if gray is None or gray.ndim != 2:
        raise ValueError(
            "Expected a two-dimensional grayscale image."
        )

    if gray.dtype != np.uint8:
        raise TypeError(
            "Expected uint8 grayscale values."
        )

    if gray.size == 0:
        raise ValueError("Image cannot be empty.")

    return np.bincount(
        gray.ravel(),
        minlength=256
    )


def calculate_pdf(histogram):
    """
    Calculate the normalized intensity distribution.

    For discrete grayscale values, this is technically a PMF.
    """
    if histogram.ndim != 1 or histogram.size != 256:
        raise ValueError("Expected a 256-bin histogram.")

    total = histogram.sum()

    if total == 0:
        raise ValueError("Histogram cannot be empty.")

    return histogram / total


def calculate_cdf(pdf):
    """
    Calculate the cumulative distribution function.
    """
    if pdf.ndim != 1 or pdf.size != 256:
        raise ValueError("Expected a 256-element distribution.")

    return np.cumsum(pdf)


def analyze_distribution(gray):
    """
    Calculate histogram, PDF, and CDF together.
    """
    histogram = calculate_histogram(gray)
    pdf = calculate_pdf(histogram)
    cdf = calculate_cdf(pdf)

    return {
        "histogram": histogram,
        "pdf": pdf,
        "cdf": cdf
    }