import numpy as np
import json

def generate_synthetic_walkby(num_frames=100):
    """
    Simulates a physical object moving past a structured-light depth camera.
    Adds random noise to simulate muddy conditions and outdoor visual interference.
    """
    data = []
    # Base synthetic trajectory across camera field of view
    t = np.linspace(-2.0, 2.0, num_frames)
    
    for i, x_pos in enumerate(t):
        # Base 3D keypoints representing a physical object structure
        base_points = np.array([
            [x_pos, 0.5, 1.5],       # Core component center
            [x_pos - 0.2, 0.2, 1.4], # Structural keypoint A
            [x_pos + 0.2, 0.2, 1.6]  # Structural keypoint B
        ])
        
        # Inject Gaussian noise to simulate outdoor sensor map degradation
        noise = np.random.normal(0, 0.03, base_points.shape)
        noisy_points = base_points + noise
        
        # Simulate an intermittent environmental drop-out (e.g., lens flare distortion)
        if i % 15 == 0:
            noisy_points += np.random.uniform(0.2, 0.5, base_points.shape)
            
        data.append({
            "frame": i,
            "timestamp": float(i * 0.033), # ~30 FPS
            "points_3d": noisy_points.tolist()
        })
        
    with open("synthetic_stream.json", "w") as f:
        json.dump(data, f, indent=4)
    print("Successfully generated synthetic_stream.json with simulated environmental noise.")

if __name__ == "__main__":
    generate_synthetic_walkby()
