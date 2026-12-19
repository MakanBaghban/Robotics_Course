import mediapipe as mp  # Import mediapipe
import cv2  # Import opencv

mp_drawing = mp.solutions.drawing_utils  # Drawing helpers
mp_holistic = mp.solutions.holistic  # Mediapipe Solutions


file1 = open("Knee_X.txt", "w")
file2 = open("Knee_Y.txt", "w")
file3 = open("Knee_Z.txt", "w")

file4 = open("Ankle_X.txt", "w")
file5 = open("Ankle_Y.txt", "w")
file6 = open("Ankle_Z.txt", "w")


filename = "amirreza_foot1.mp4"
cap = cv2.VideoCapture(filename)

filename2 = "amirreza_foot2.mp4"
cap2 = cv2.VideoCapture(filename2)

i = 0

# Initiate holistic model
with mp_holistic.Holistic(
    min_detection_confidence=0.5, min_tracking_confidence=0.5
) as holistic:
    while cap.isOpened():
        ret, frame = cap.read()
        ret2, frame2 = cap2.read()

        i += 1

        # Recolor Feed
        image = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        image.flags.writeable = False

        image2 = cv2.cvtColor(frame2, cv2.COLOR_BGR2RGB)
        image2.flags.writeable = False

        # Make Detections
        results = holistic.process(image)
        results2 = holistic.process(image2)

        # Recolor image back to BGR for rendering
        image.flags.writeable = True
        image = cv2.cvtColor(image, cv2.COLOR_RGB2BGR)

        image2.flags.writeable = True
        image2 = cv2.cvtColor(image2, cv2.COLOR_RGB2BGR)

        # # Pose Detections
        # mp_drawing.draw_landmarks(
        #     image,
        #     results.pose_landmarks,
        #     mp_holistic.POSE_CONNECTIONS,
        #     mp_drawing.DrawingSpec(color=(245, 117, 66), thickness=2, circle_radius=4),
        #     mp_drawing.DrawingSpec(color=(245, 66, 230), thickness=2, circle_radius=2),
        # )

        # Extract Pose landmarks
        left_knee_landmark = results.pose_landmarks.landmark[
            mp_holistic.PoseLandmark.LEFT_KNEE
        ]

        left_knee_landmark2 = results2.pose_landmarks.landmark[
            mp_holistic.PoseLandmark.LEFT_KNEE
        ]

        left_ankle_landmark = results.pose_landmarks.landmark[
            mp_holistic.PoseLandmark.LEFT_ANKLE
        ]

        left_ankle_landmark2 = results2.pose_landmarks.landmark[
            mp_holistic.PoseLandmark.LEFT_ANKLE
        ]

        left_knee_x = left_knee_landmark.x * frame.shape[1]
        left_knee_y = left_knee_landmark.y * frame.shape[0]
        left_knee_z = left_knee_landmark2.x * frame2.shape[1]

        left_ankle_x = left_ankle_landmark.x * frame.shape[1]
        left_ankle_y = left_ankle_landmark.y * frame.shape[0]
        left_ankle_z = left_ankle_landmark2.x * frame2.shape[1]

        file1.write(str(left_knee_x) + "\n")
        file2.write(str(left_knee_y) + "\n")
        file3.write(str(left_knee_z) + "\n")

        file4.write(str(left_ankle_x) + "\n")
        file5.write(str(left_ankle_y) + "\n")
        file6.write(str(left_ankle_z) + "\n")

        print(i)

        if cv2.waitKey(10) & 0xFF == ord("q"):
            break

cap.release()
cv2.destroyAllWindows()

file1.close()
file2.close()
file3.close()
file4.close()
file5.close()
file6.close()
