from ultralytics import FastSAM
import os
import cv2
import numpy as np
import matplotlib.pyplot as plt

fastsam_model = FastSAM('FastSAM-s.pt')

def segment_images(input_dir, output_dir, model):
    os.makedirs(output_dir, exist_ok=True)
    for filename in os.listdir(input_dir):
        if filename.endswith(".jpg") or filename.endswith(".png"):
            image_path = os.path.join(input_dir, filename)
            image = cv2.imread(image_path)
            results = model.predict(image)
            if isinstance(results, list):
                for result in results:
                    if 'segmentation' in result:
                        masks = result['segmentation'].numpy()
                        for i, mask in enumerate(masks):
                            mask_image = mask.astype('uint8') * 255
                            output_path = os.path.join(output_dir, f"{os.path.splitext(filename)[0]}_{i}.png")
                            cv2.imwrite(output_path, mask_image)
                            plt.imshow(mask_image, cmap='gray')
                            plt.title(f'Segmented Image {i}')
                            plt.axis('off')
                            plt.show()
            else:
                if 'segmentation' in results:
                    masks = results['segmentation'].numpy()
                    for i, mask in enumerate(masks):
                        mask_image = mask.astype('uint8') * 255
                        output_path = os.path.join(output_dir, f"{os.path.splitext(filename)[0]}_{i}.png")
                        cv2.imwrite(output_path, mask_image)
                        plt.imshow(mask_image, cmap='gray')
                        plt.title(f'Segmented Image {i}')
                        plt.axis('off')
                        plt.show()

yolo_results_dir = "runs/detect/train2"
fastsam_results_dir = "FastSAM_result"
segment_images(yolo_results_dir, fastsam_results_dir, fastsam_model)
