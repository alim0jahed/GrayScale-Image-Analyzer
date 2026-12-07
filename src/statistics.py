import numpy as np


def analyze_image(gray):
    """
    Calculate basic statistical properties of a grayscale image.

    Parameters
    ----------
    gray : numpy.ndarray
        Two-dimensional uint8 grayscale image.

    Returns
    -------
    dict
        Image dimensions and statistical measurements.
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

    return {
        "width": gray.shape[1],
        "height": gray.shape[0],
        "total_pixels": gray.size,
        "mean": float(np.mean(gray)),
        "median": float(np.median(gray)),
        "std": float(np.std(gray)),
        "variance": float(np.var(gray)),
        "minimum": int(np.min(gray)),
        "maximum": int(np.max(gray)),
        "unique_intensities": int(np.unique(gray).size)
    }


def classify_intensity(gray):
    """
    Calculate the percentage of dark, mid-tone, and bright pixels.

    Thresholds:
        Dark:     0-85
        Mid-tone: 86-170
        Bright:   171-255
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

    total = gray.size

    dark = np.count_nonzero(gray <= 85)
    mid = np.count_nonzero((gray > 85) & (gray <= 170))
    bright = np.count_nonzero(gray > 170)

    return {
        "dark_percentage": dark / total * 100,
        "mid_percentage": mid / total * 100,
        "bright_percentage": bright / total * 100
    }