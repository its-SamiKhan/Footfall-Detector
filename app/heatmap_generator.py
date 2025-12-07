import cv2
import numpy as np
import seaborn as sns
import matplotlib
matplotlib.use('Agg')  # Use non-interactive backend
import matplotlib.pyplot as plt
from datetime import datetime
import os

class HeatmapGenerator:
    def __init__(self):
        self.storage_path = "static/heatmaps/"
        # Ensure directory exists
        os.makedirs(self.storage_path, exist_ok=True)
        
    def generate_for_zone(self, points, width, height, zone_id):
        # Create heatmap data
        heatmap = np.zeros((height, width))
        
        # Add points to heatmap
        for x, y in points:
            if 0 <= x < width and 0 <= y < height:
                # Add Gaussian distribution around each point
                y_grid, x_grid = np.ogrid[-y:height-y, -x:width-x]
                gaussian = np.exp(-(x_grid*x_grid + y_grid*y_grid) / (2*30*30))
                heatmap += gaussian

        # Normalize heatmap
        heatmap = (heatmap - heatmap.min()) / (heatmap.max() - heatmap.min() + 1e-10)
        
        # Generate heatmap visualization
        from matplotlib.figure import Figure
        from matplotlib.backends.backend_agg import FigureCanvasAgg as FigureCanvas
        
        # Use OO API
        fig = Figure(figsize=(10, 8), facecolor='#09090b')
        FigureCanvas(fig) # Bind canvas
        ax = fig.add_subplot(111)
        
        ax.imshow(heatmap, cmap='inferno')
        
        # Add colorbar manually via figure
        cbar = fig.colorbar(ax.images[0], ax=ax)
        # We can style the colorbar if needed, but defaults are usually okay.
        # However, for dark theme readability, we might want light text:
        cbar.ax.yaxis.set_tick_params(color='white')
        plt.setp(plt.getp(cbar.ax.axes, 'yticklabels'), color='white')

        ax.set_title(f'Zone {zone_id} Density', color='white')
        ax.axis('off')
        
        # Save the heatmap
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"heatmap_zone_{zone_id}_{timestamp}.png"
        filepath = os.path.join(self.storage_path, filename) # Changed from self.output_dir to self.storage_path to match __init__
        
        fig.savefig(filepath, facecolor='#09090b', edgecolor='none')
        # plt.close() # No longer needed with OO API but fig.clf() is good practice
        fig.clf()
        
        return f"/{filepath}"