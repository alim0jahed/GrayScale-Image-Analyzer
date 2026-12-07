import numpy as np


def convert_to_grayscale(image):
    """
    Convert a BGR color image to an 8-bit grayscale image.

    Parameters
    ----------
    image : numpy.ndarray
        Three-channel BGR image.

    Returns
    -------
    numpy.ndarray
        Two-dimensional uint8 grayscale image.
    """
    if image is None:
        raise ValueError("Input image cannot be None.")

    if image.ndim != 3 or image.shape[2] != 3:
        raise ValueError(
            "Expected a three-channel BGR image."
        )

    if image.dtype != np.uint8:
        raise TypeError(
            "Expected an image with uint8 data type."
        )

    # Extract B, G, and R channels.
    b = image[:, :, 0].astype(np.float32)
    g = image[:, :, 1].astype(np.float32)
    r = image[:, :, 2].astype(np.float32)

    # Apply weighted grayscale conversion.
    gray = (
        0.114 * b +
        0.587 * g +
        0.299 * r
    )

    return np.clip(gray, 0, 255).astype(np.uint8)