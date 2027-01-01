from flask import Flask, request, jsonify, render_template
from torchvision import transforms
from PIL import Image
import torch
import torch.nn.functional as F
import io

app = Flask(__name__)

# class AdjustContrast(object):
#     def __init__(self, factor=1.5):  # Corrected to __init__
#         self.factor = factor

#     def __call__(self, img):  # Corrected to __call__
#         return F.adjust_contrast(img, self.factor)

# Load your PyTorch model
device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
model = torch.jit.load('model/best_model.pth', map_location=torch.device('cpu'))
model.eval()
# Define image transformations
transform = transforms.Compose([
    transforms.Resize((224, 224)),
    #AdjustContrast(),
    #transforms.CenterCrop((224, 224)),
    transforms.ToTensor(),
])
normal_transform = transforms.Compose([
    transforms.Normalize(mean=[0.485, 0.456, 0.406], std=[0.229, 0.224, 0.225])
])

def transform_image(image_bytes):
    image = Image.open(io.BytesIO(image_bytes)).convert('RGB')
    image.show()
    image = transform(image).unsqueeze(0)
    if image.max() > 1.0:
            image = image / 255.0
    image = normal_transform(image)
    return image

def get_prediction(image_bytes):
    tensor = transform_image(image_bytes)
    with torch.no_grad():
        outputs = model(tensor)
        probabilities = F.softmax(outputs, dim=1)
    return probabilities.numpy().flatten()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    if 'file' not in request.files:
        return jsonify({'error': 'No file part'})
    file = request.files['file']
    if file.filename == '':
        return jsonify({'error': 'No selected file'})
    if file:
        image_bytes = file.read()
        probabilities = get_prediction(image_bytes)
        return jsonify(probabilities.tolist())

if __name__ == '__main__':
    app.run(debug=True)

