from pathlib import Path
import cv2


def load_image(image_path):
    """
    Load a color image using OpenCV.

    Parameters
    ----------
    image_path : str or Path
        Path to the input image.

    Returns
    -------
    numpy.ndarray
        Image in BGR format.
    """
    image_path = Path(image_path)

    if not image_path.exists():
        raise FileNotFoundError(
            f"Image file does not exist: {image_path}"
        )

    image = cv2.imread(str(image_path), cv2.IMREAD_COLOR)

    if image is None:
        raise ValueError(
            f"Could not decode image: {image_path}"
        )

    return image