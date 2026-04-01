import numpy as np
import csv

TRACK_WIDTH = 1.5      # meters (half width)
CONE_SPACING = 3.0     # meters


# resample centerline
def resample_track(centerline, spacing=CONE_SPACING):
    resampled = [centerline[0]]
    
    for i in range(1, len(centerline)):
        p1 = np.array(centerline[i-1])
        p2 = np.array(centerline[i])
        
        dist = np.linalg.norm(p2 - p1)
        direction = (p2 - p1) / dist
        
        steps = int(dist // spacing)
        
        for s in range(1, steps + 1):
            new_point = p1 + direction * spacing * s
            resampled.append(new_point.tolist())
    
    return resampled


# generate cones
def generate_fsds_cones(centerline):
    cones = []
    
    centerline = resample_track(centerline)

    for i in range(len(centerline) - 1):
        p1 = np.array(centerline[i])
        p2 = np.array(centerline[i+1])

        direction = p2 - p1
        norm = np.array([-direction[1], direction[0]])
        norm = norm / np.linalg.norm(norm)

        left  = p1 + TRACK_WIDTH * norm
        right = p1 - TRACK_WIDTH * norm

        cones.append((left[0], left[1], "blue"))
        cones.append((right[0], right[1], "yellow"))


    # Add start line (orange cones)
    start = np.array(centerline[0])
    next_pt = np.array(centerline[1])

    direction = next_pt - start
    norm = np.array([-direction[1], direction[0]])
    norm = norm / np.linalg.norm(norm)

    orange_offset = 1.5

    cones.append((*(start + orange_offset * norm), "orange"))
    cones.append((*(start - orange_offset * norm), "orange"))

    return cones


# export as csv
def export_to_csv(cones, filename="fsds_track.csv"):
    with open(filename, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["x", "y", "type"])
        writer.writerows(cones)

    print(f"Saved: {filename}")
