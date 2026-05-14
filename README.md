# Footfall Detector (Footfall Tracker)

## About The Project

Footfall Detector is an advanced AI-powered video analytics application designed to monitor, track, and analyze human traffic in real time. Built using state-of-the-art computer vision models (YOLOv8) and a robust Flask backend, the system is capable of processing live video streams (like RTSP or local webcams) to deliver actionable insights. 

Whether you're monitoring retail stores, public events, or office spaces, this tool helps you understand space utilization by tracking footfall, generating dynamic density heatmaps, and visualizing traffic trends over time through a sleek, modern dashboard.

## Features

- **Real-Time Video Analytics**: Process RTSP streams or local webcams to detect and track individuals on the fly.
- **Footfall Tracking**: Continuously monitors the total number of visitors and the current count of people in the scene.
- **Density Heatmaps**: Visually represents high and low-density areas within the field of view over time.
- **Traffic Trends**: Generates real-time graphs indicating footfall traffic patterns over time.
- **Modern UI**: A responsive, dark-themed, glassmorphic frontend interface that visualizes metrics, video feeds, heatmaps, and graphs in an elegant dashboard.
- **REST API**: Integrable backend providing JSON endpoints for initiating tracking, polling metrics, and managing processing sessions.

## Tech Stack

- **Backend Framework**: Python 3, Flask
- **Computer Vision & AI**: OpenCV, Ultralytics (YOLOv8), PyTorch
- **Data Visualization**: Matplotlib, Seaborn
- **Frontend**: HTML5, CSS3, Vanilla JavaScript (Modern Dark-Mode UI)
- **Containerization**: Docker

## Prerequisites

- Python 3.9+
- For GPU support (optional but recommended): NVIDIA Drivers, CUDA Toolkit

## Installation & Usage

You can run this project in three different ways: using the provided shell script, manually, or via Docker.

### Option 1: Quick Start (Shell Script)

The easiest way to start the application on macOS or Linux is by using the provided `run.sh` script, which automatically sets up a virtual environment, installs dependencies, and starts the server.

```bash
chmod +x run.sh
./run.sh
```

### Option 2: Manual Installation

1. **Create and activate a virtual environment:**
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Windows use `venv\Scripts\activate`
   ```

2. **Install the dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application:**
   ```bash
   python main.py
   ```

### Option 3: Docker

1. **Build the Docker image:**
   ```bash
   docker build -t footfall-tracker .
   ```

2. **Run the container:**
   ```bash
   docker run -d -p 5001:5001 footfall-tracker
   ```

## Usage Instructions

1. **Access the Dashboard:** Once the application is running, open your web browser and navigate to `http://localhost:5001`.
2. **Configure Video Source:** In the configuration pane on the left, enter an RTSP URL or simply type `webcam` (or `0`) to use your local machine's camera.
3. **Start Analysis:** Click the "Start Analysis" button. The backend will initialize the YOLOv8 model and begin processing the video feed.
4. **View Analytics:** The main dashboard will start displaying the live processed video, real-time metrics (Total Visitors, Current Scene), the updated density heatmap, and the traffic trends graph.
5. **Stop Processing:** To halt the session, click "Stop Session".

## API Reference

The backend exposes several REST endpoints that power the frontend application:

- **`POST /analyze`**: Starts video processing.
  - **Payload**: `{"video_stream_url": "URL_OR_WEBCAM", "zones": []}`
  - **Response**: Confirmation of processing initiation and initial footprint schema.
- **`GET /status`**: Polls for real-time statistics.
  - **Response**: Current footfall summary, heatmap image URLs, and traffic trend graph URLs.
- **`GET /video_feed`**: Streams the annotated live video feed (MJPEG format).
- **`POST /stop`**: Terminates the current video analysis session.

## Directory Structure

```
.
├── app/
│   ├── main1.py               # Flask application & routing
│   ├── video_processor.py     # Handles OpenCV video capture & tracking
│   ├── density_analyzer.py    # Analyzes density per frame
│   ├── heatmap_generator.py   # Generates heatmaps via Matplotlib/Seaborn
│   ├── sort.py                # SORT object tracking algorithm
│   └── database.py            # Local DB / Persistence handling
├── static/                    # Generated heatmaps & graphs, served to frontend
├── index.html                 # Main frontend dashboard
├── main.py                    # Application entry point
├── Dockerfile                 # Docker configuration
├── run.sh                     # Quickstart bash script
├── requirements.txt           # Python dependencies
└── yolov8n.pt                 # Pre-trained YOLOv8 Nano weights
```

## License

This project is intended for advanced video analytics. Ensure to comply with all relevant privacy regulations when deploying in public spaces.
