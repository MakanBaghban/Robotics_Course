# Mini Project 4: Object Detection for Catering Packages

Detection, segmentation and grasp point generation for catering items, as a step toward packing custom catering packages with a robot.

<p align="center">
  <img src="Images/Detection_Example.jpg" width="400" alt="Detection example">
  <img src="Images/Detection_Drinks.jpg" width="400" alt="Detected drinks">
</p>
<p align="center">
  <img src="Images/Detection_Knives.jpg" width="400" alt="Detected knives">
  <img src="Images/Detection_Cakes.jpg" width="400" alt="Detected cakes">
</p>

## Pipeline
1. **Detection** (`Code/train_and_predict.py`): a YOLOv8s model detects 19 classes of items
2. **Segmentation** (`Code/segment_objects.py`): FastSAM extracts object masks
3. **Grasp points** (`Code/generate_grasp_points.py`): a rotated rectangle is fitted to each mask, and grasp points are taken across its shorter side

Steps 2 and 3 are still being fixed and do not yet produce usable results.

## Dataset
[grasp-6 on Roboflow](https://universe.roboflow.com/proj-sfl83/grasp-6) (version 7, CC BY 4.0): 3086 images after augmentation, resized to 640x640. Augmentation uses rotation (±15°) and bounding box noise. The dataset is not included.

![Dataset split](Images/Dataset_Split.png)

![Augmentation steps](Images/Augmentation_Steps.png)

![Dataset health check](Images/Dataset_Health_Check.png)

![Class balance](Images/Class_Balance.png)

## Training
50 epochs, image size 640, batch size 16, starting from `yolov8s.pt`, on a Tesla T4. The trained model is in `Weights/best.pt`, and the settings and log are in `Training/`.

![Training batch](Images/Train_Batch_1.jpg)

![Training results](Images/Training_Results.png)

## Results on the Validation Set

| Precision | Recall | mAP50 | mAP50-95 |
|-----------|--------|-------|----------|
| 0.898 | 0.874 | 0.936 | 0.836 |

Most classes are detected well. The weakest are `tea` (recall 0.17) and `nescafe` (recall 0.53).

| Labels | Predictions |
|--------|-------------|
| ![Labels](Images/Validation_Labels_1.jpg) | ![Predictions](Images/Validation_Predictions_1.jpg) |

![Confusion matrix](Images/Confusion_Matrix.png)

| | |
|---|---|
| ![PR curve](Images/PR_curve.png) | ![F1 curve](Images/F1_curve.png) |
| ![Precision curve](Images/P_curve.png) | ![Recall curve](Images/R_curve.png) |

This was a group project completed with one classmate.
