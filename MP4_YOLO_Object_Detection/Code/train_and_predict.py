from ultralytics import YOLO

# download the dataset from Roboflow in YOLOv8 format first
data_yaml_path = 'grasp-6.v7i.yolov8/data.yaml'
test_images_path = 'grasp-6.v7i.yolov8/test/images'

model = YOLO('yolov8s.pt')
results = model.train(data=data_yaml_path, epochs=50, imgsz=640, batch=16)

test_results = model.predict(source=test_images_path, save=True)
