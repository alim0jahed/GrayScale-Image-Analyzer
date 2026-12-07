# Grayscale Image Analyzer

A beginner-friendly Python image processing project that converts color images to grayscale and analyzes their intensity distribution using NumPy, OpenCV, and Matplotlib.

The project demonstrates fundamental image processing concepts, including grayscale conversion, statistical analysis, histograms, probability distributions, and cumulative distribution functions.

## Project Overview

Grayscale Image Analyzer takes a color image as input, converts it into a single-channel grayscale image, and extracts useful statistical and visual information.

### Workflow

1. Load a color image.
2. Convert the BGR image to grayscale.
3. Calculate basic statistical properties.
4. Generate a 256-bin intensity histogram.
5. Calculate the normalized intensity distribution (PMF/PDF).
6. Calculate the cumulative distribution function (CDF).
7. Classify pixels into dark, mid-tone, and bright categories.
8. Visualize and save the results.

## Features

- **Image Loading:** Read color images using OpenCV.
- **Grayscale Conversion:** Apply the weighted grayscale conversion formula.
- **Statistical Analysis:** Calculate mean, median, standard deviation, variance, minimum, and maximum intensity.
- **Histogram Analysis:** Generate a 256-bin grayscale histogram.
- **Probability Distribution:** Calculate normalized intensity probabilities.
- **Cumulative Distribution:** Generate the CDF of pixel intensities.
- **Intensity Classification:** Calculate the percentage of dark, mid-tone, and bright pixels.
- **Visualization:** Display the original image, grayscale image, histogram, and CDF.
- **Output Export:** Save the grayscale image and analysis visualization.

## Grayscale Conversion

The project implements the weighted grayscale conversion formula:

\[
Gray = 0.299R + 0.587G + 0.114B
\]

The weights reflect the different contributions of red, green, and blue channels to perceived brightness.

Since OpenCV loads color images in BGR format, the channel order is handled accordingly.

## Image Statistics

The analyzer extracts the following properties:

| Feature | Description |
|---|---|
| Width | Number of columns |
| Height | Number of rows |
| Total Pixels | Total number of image pixels |
| Mean | Average intensity |
| Median | Middle intensity value |
| Standard Deviation | Intensity dispersion |
| Variance | Squared standard deviation |
| Minimum | Lowest intensity |
| Maximum | Highest intensity |
| Unique Intensities | Number of distinct intensity values |

## Histogram, PMF/PDF, and CDF

The grayscale histogram represents the number of pixels at each intensity level.

For an 8-bit grayscale image, there are 256 possible intensity values.

The normalized intensity distribution is calculated as:

\[
P(i)=\frac{H(i)}{N}
\]

Where:

- \(H(i)\) is the histogram count for intensity \(i\).
- \(N\) is the total number of pixels.

For discrete grayscale intensities, this normalized distribution is technically a probability mass function (PMF).

The cumulative distribution function is:

\[
CDF(i)=\sum_{j=0}^{i}P(j)
\]

These concepts are fundamental to image enhancement techniques such as histogram equalization.

## Technologies

- Python
- NumPy
- OpenCV
- Matplotlib
- Pytest

## Project Structure

```text
grayscale-image-analyzer/
│
├── images/
│   └── .gitkeep
│
├── outputs/
│   └── .gitkeep
│
├── src/
│   ├── __init__.py
│   ├── image_loader.py
│   ├── grayscale.py
│   ├── statistics.py
│   ├── histogram.py
│   ├── visualization.py
│   └── main.py
│
├── tests/
│   ├── __init__.py
│   └── test_analyzer.py
│
├── .gitignore
├── LICENSE
├── README.md
└── requirements.txt
```

## Installation

Clone the repository:

```bash
git clone https://github.com/YOUR_USERNAME/grayscale-image-analyzer.git
```

Navigate to the project directory:

```bash
cd grayscale-image-analyzer
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it:

**Windows:**

```bash
.venv\Scripts\activate
```

**Linux / macOS:**

```bash
source .venv/bin/activate
```

Install the dependencies:

```bash
pip install -r requirements.txt
```

## Usage

Place your input image inside the `images/` directory.

For example:

```text
images/
└── input.jpg
```

Run the analyzer from the repository root:

```bash
python -m src.main
```

You can also specify a custom image path:

```bash
python -m src.main --image images/my_image.png
```

Specify a custom output directory:

```bash
python -m src.main --image images/my_image.png --output results
```

## Output

The program generates:

```text
outputs/
├── grayscale.png
└── analysis.png
```

- `grayscale.png`: Converted grayscale image.
- `analysis.png`: Visualization containing the original image, grayscale image, histogram, and CDF.

The program also prints a statistical report in the terminal.

## Testing

Run the test suite from the repository root:

```bash
pytest -v
```

The tests cover:

- Grayscale conversion.
- Output dimensions and data type.
- Histogram pixel counts.
- PDF normalization.
- CDF monotonicity.
- Statistical calculations.
- Intensity classification.
- Invalid input handling.

## Learning Objectives

This project provides practical experience with:

- Digital image representation.
- Color spaces and grayscale conversion.
- NumPy array manipulation.
- Image intensity distributions.
- Descriptive statistics.
- Histogram analysis.
- Probability distributions and cumulative distributions.
- Image visualization.
- Modular Python development.
- Basic software testing.

## Future Improvements

Potential extensions include:

- Support for 16-bit grayscale images.
- RGB and RGBA image handling.
- Image entropy calculation.
- Contrast analysis.
- Histogram equalization.
- Adaptive histogram equalization (CLAHE).
- Region-based intensity analysis.
- Interactive image analysis interface.
- Medical image support using DICOM and pydicom.

## Medical Imaging Applications

The concepts explored in this project are also relevant to medical image processing.

Histogram analysis and intensity statistics can be used in:

- CT intensity distribution analysis.
- MRI intensity characterization.
- Image preprocessing.
- Contrast enhancement.
- Medical image segmentation.

**Note:** This project currently targets ordinary 8-bit color images. Medical image formats such as DICOM require additional handling of pixel representation, modality transformations, and metadata. The current grayscale conversion should not be applied blindly to medical images.

## License

This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for details.
