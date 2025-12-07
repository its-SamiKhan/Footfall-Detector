
import cv2
import numpy as np
import os
from app.video_processor import VideoProcessor
from app.heatmap_generator import HeatmapGenerator
from datetime import datetime

# Initialize
print("Initializing VideoProcessor...")
vp = VideoProcessor()
print("VideoProcessor initialized.")

# Test Graph Generation
print("Testing Graph Generation...")
vp.footfall_per_second = [(datetime.now(), 5), (datetime.now(), 10)]
try:
    vp.generate_footfall_graph()
    if os.path.exists('static/footfall_graph.png'):
        print("Graph generation successful.")
    else:
        print("Graph generation failed (file not created).")
except Exception as e:
    print(f"Graph generation crashed: {e}")
    import traceback
    traceback.print_exc()

# Test Heatmap Generation
print("Testing Heatmap Generation...")
heatmap_data = [(50, 50), (100, 100), (150, 150)]
try:
    vp.generate_heatmap(heatmap_data, 640, 480)
    if os.path.exists('static/heatmaps/latest_heatmap.png'):
        print("Heatmap generation successful.")
    else:
        print("Heatmap generation failed (file not created).")
except Exception as e:
    print(f"Heatmap generation crashed: {e}")
    import traceback
    traceback.print_exc()

print("Test complete.")
