import cv2
import numpy as np
import os
import json
import matplotlib.pyplot as plt
from shapely.geometry import LineString, Polygon
import shapely.affinity

mask_folder_path = 'FastSAM_result/'
output_folder = 'Grasp'
os.makedirs(output_folder, exist_ok=True)

# load all mask images
masks = []
for filename in os.listdir(mask_folder_path):
    if filename.endswith('.png') or filename.endswith('.jpg'):
        mask_path = os.path.join(mask_folder_path, filename)
        mask = cv2.imread(mask_path, cv2.IMREAD_GRAYSCALE)
        masks.append(mask)

contours_list = []
for mask in masks:
    mask_uint8 = mask.astype(np.uint8)
    contours, _ = cv2.findContours(mask_uint8, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    contours_list.append(contours)

rotated_rects = []
for contours in contours_list:
    for contour in contours:
        rect = cv2.minAreaRect(contour)
        rotated_rects.append(rect)

for rect in rotated_rects:
    center, size, angle = rect
    print(f"Center: {center}, Size: {size}, Angle: {angle}")

grasp_points = []
for rect, contours in zip(rotated_rects, contours_list):
    center, size, angle = rect

    if len(contours) == 0 or len(contours[0]) < 4:
        grasp_points.append([])
        continue

    contour_poly = Polygon(contours[0].squeeze())
    width, height = size
    line_length = min(width, height)
    line = LineString([(center[0] - line_length / 2, center[1]),
                       (center[0] + line_length / 2, center[1])])
    line = shapely.affinity.rotate(line, angle, origin='centroid')
    intersections = contour_poly.intersection(line)

    if intersections.geom_type == 'MultiPoint':
        grasp_points.append([p.coords[0] for p in intersections])
    elif intersections.geom_type == 'Point':
        grasp_points.append([intersections.coords[0]])
    else:
        grasp_points.append([])

for idx, (mask, grasp_point) in enumerate(zip(masks, grasp_points)):
    grasp_data = {'grasp_points': grasp_point}
    json_filename = os.path.join(output_folder, f'grasp_points_{idx}.json')
    with open(json_filename, 'w') as json_file:
        json.dump(grasp_data, json_file)

    image_with_grasp_points = cv2.cvtColor(mask, cv2.COLOR_GRAY2BGR)
    for point in grasp_point:
        cv2.circle(image_with_grasp_points, (int(point[0]), int(point[1])), 5, (0, 0, 255), -1)
        image_filename = os.path.join(output_folder, f'image_with_grasp_points_{idx}.png')
        cv2.imwrite(image_filename, image_with_grasp_points)

    plt.imshow(mask, cmap='gray')
    for point in grasp_point:
        plt.plot(point[0], point[1], 'ro')
        plt.title(f'Image with Grasp Points {idx}')
        plt.savefig(os.path.join(output_folder, f'visualization_{idx}.png'))
    plt.close()

print(f"Data saved in the '{output_folder}' folder.")
