# HW6: Machine Learning in Robotics

## SVM
Data that cannot be separated by a single threshold become linearly separable with the feature map (cos(πx/4), sin(πx/4)).

<p align="center">
  <img src="SVM/Images/Decision_Boundary.png" width="450" alt="Decision boundary">
</p>

## Neural Network Inverse Kinematics
A network with two hidden layers of 50 neurons learns the joint angles of a 3-link planar robot from 8000 samples. The loss levels off at a high value, partly expected because one pose can have several joint solutions.

<p align="center">
  <img src="IK_Neural_Network/Images/Loss_Curve.png" width="450" alt="Loss curve">
</p>

## Robot Image Classification
A custom CNN with residual blocks, trained from scratch to classify drones, humanoids, mobile robots, parallel manipulators and serial manipulators (193 training, 27 validation and 10 test images). The best validation accuracy is 96.3%, and all 10 test images are classified correctly.

![Training curves](Robot_Classification/Images/Training_Curves.jpg)

![Test predictions](Robot_Classification/Images/Test_Predictions.jpg)

The images are not included.

## Web Interface
Download `best_model.pth` from [Releases](https://github.com/MakanBaghban/Robotics_Course/releases), put it in `Robot_Classification/GUI/model/`, then run:

```bash
cd Robot_Classification/GUI
pip install -r requirements.txt
python app.py
```

Open `http://127.0.0.1:5000` in a browser.
