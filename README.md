# Webcam Motion Detection System

A Python project that detects movement from a live webcam feed using OpenCV and visualizes detected motion intervals with Bokeh.

## Features

- Captures live video from a webcam.
- Converts frames to grayscale and applies Gaussian blur.
- Compares frames to detect changes in the scene.
- Uses thresholding, dilation, and contour detection to identify significant movement.
- Draws bounding boxes around detected motion.
- Records motion start and end timestamps in a CSV file.
- Uses Bokeh to create an interactive timeline visualization of motion intervals.

## Technologies Used

- Python
- OpenCV
- Pandas
- Bokeh
- Jupyter Notebook

## Project Files

| File | Description |
|---|---|
| `motion.py` | Captures webcam video and detects motion. |
| `plotting.py` | Creates a Bokeh visualization from the recorded intervals. |
| `Graph.html.ipynb` | Jupyter notebook included with the submitted project. |
| `Times.csv` | CSV file containing recorded motion timestamps. |
| `requirements.txt` | Python dependencies. |

## Setup

1. Install Python.
2. Clone this repository:

   ```bash
   git clone <repository-url>
   cd Webcam-Motion-Detection
   ```

3. (Optional) Create and activate a virtual environment.
4. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

## Run

Connect a webcam and run:

```bash
python motion.py
```

Press `q` to stop the webcam capture. The motion timestamps are saved to `Times.csv`.

To generate the visualization, run:

```bash
python plotting.py
```

The Bokeh chart is saved as `Graph.html` and opened for viewing.

## Notes

- Allow the terminal or Python application to access your webcam.
- The project uses a fixed reference frame for detecting changes, so changes in lighting or camera position can affect detection.
- The scripts are provided as submitted; compatibility may depend on the installed Python and library versions.
