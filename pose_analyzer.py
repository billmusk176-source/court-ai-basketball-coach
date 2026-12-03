
import cv2
import numpy as np
import mediapipe as mp
import os

MODEL_PATH = "models/pose_landmarker.task"


def calculate_angle(a, b, c):
    a = np.array(a)
    b = np.array(b)

    c = np.array(c)

    ba = a - b
    bc = c - b

    cosine = np.dot(ba, bc) / (
        np.linalg.norm(ba) * np.linalg.norm(bc) + 1e-8
    )

    return np.degrees(
        np.arccos(np.clip(cosine, -1, 1))
    )


def draw_skeleton(frame, landmarks):

    connections = [
        (11, 12), (11, 13), (13, 15),
        (12, 14), (14, 16),
        (11, 23), (12, 24), (23, 24),
        (23, 25), (25, 27), (27, 29),
        (27, 31), (24, 26), (26, 28),
        (28, 30), (28, 32)
    ]

    height, width, _ = frame.shape

    points = {}

    for index, landmark in enumerate(landmarks):
        x = int(landmark.x * width)
        y = int(landmark.y * height)

        points[index] = (x, y)

    for start, end in connections:
        cv2.line(
            frame,
            points[start],
            points[end],
            (0, 255, 0),
            2
        )

    for point in points.values():
        cv2.circle(
            frame,
            point,
            4,
            (0, 0, 255),
            -1
        )

    return frame


def analyze_video(video_path):

    if not os.path.exists(MODEL_PATH):
        raise FileNotFoundError("Pose model not found.")

    cap = cv2.VideoCapture(video_path)

    if not cap.isOpened():
        raise ValueError("Could not open video.")

    fps = cap.get(cv2.CAP_PROP_FPS)

    if not fps or fps <= 0:
        fps = 30

    width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))

    os.makedirs("uploads", exist_ok=True)

    output_path = "uploads/analyzed_video.mp4"

    fourcc = cv2.VideoWriter_fourcc(*"avc1")

    out = cv2.VideoWriter(
        output_path,
        fourcc,
        fps,
        (width, height)
    )

    if not out.isOpened():
        cap.release()
        raise ValueError("Could not create analyzed video.")

    mp_pose = mp.tasks.vision

    options = mp_pose.PoseLandmarkerOptions(
        base_options=mp.tasks.BaseOptions(
            model_asset_path=MODEL_PATH
        ),
        running_mode=mp_pose.RunningMode.VIDEO,
        num_poses=1
    )

    angle_history = []

    frame_count = 0
    detected_frames = 0

    try:
        with mp_pose.PoseLandmarker.create_from_options(
            options
        ) as landmarker:

            while True:

                success, frame = cap.read()

                if not success:
                    break

                rgb = cv2.cvtColor(
                    frame,
                    cv2.COLOR_BGR2RGB
                )

                image = mp.Image(
                    image_format=mp.ImageFormat.SRGB,
                    data=rgb
                )

                timestamp = int(frame_count * 1000 / fps)

                result = landmarker.detect_for_video(
                    image,
                    timestamp
                )

                if result.pose_landmarks:

                    landmarks = result.pose_landmarks[0]

                    annotated_frame = draw_skeleton(
                        frame.copy(),
                        landmarks
                    )

                    out.write(annotated_frame)

                    # Right side measurements
                    right_shoulder = landmarks[12]
                    right_elbow = landmarks[14]
                    right_wrist = landmarks[16]
                    right_hip = landmarks[24]
                    right_knee = landmarks[26]
                    right_ankle = landmarks[28]

                    # Left side measurements
                    left_shoulder = landmarks[11]
                    left_elbow = landmarks[13]
                    left_wrist = landmarks[15]
                    left_hip = landmarks[23]
                    left_knee = landmarks[25]
                    left_ankle = landmarks[27]

                    # Calculate joint angles
                    right_elbow_angle = calculate_angle(
                        [right_shoulder.x, right_shoulder.y],
                        [right_elbow.x, right_elbow.y],
                        [right_wrist.x, right_wrist.y]
                    )

                    left_elbow_angle = calculate_angle(
                        [left_shoulder.x, left_shoulder.y],
                        [left_elbow.x, left_elbow.y],
                        [left_wrist.x, left_wrist.y]
                    )

                    right_shoulder_angle = calculate_angle(
                        [right_elbow.x, right_elbow.y],
                        [right_shoulder.x, right_shoulder.y],
                        [right_hip.x, right_hip.y]
                    )

                    left_shoulder_angle = calculate_angle(
                        [left_elbow.x, left_elbow.y],
                        [left_shoulder.x, left_shoulder.y],
                        [left_hip.x, left_hip.y]
                    )

                    right_knee_angle = calculate_angle(
                        [right_hip.x, right_hip.y],
                        [right_knee.x, right_knee.y],
                        [right_ankle.x, right_ankle.y]
                    )

                    left_knee_angle = calculate_angle(
                        [left_hip.x, left_hip.y],
                        [left_knee.x, left_knee.y],
                        [left_ankle.x, left_ankle.y]
                    )

                    angle_history.append({
                        "frame": frame_count,
                        "time": timestamp / 1000,
                        "right_elbow": round(float(right_elbow_angle), 1),
                        "left_elbow": round(float(left_elbow_angle), 1),
                        "right_shoulder": round(float(right_shoulder_angle), 1),
                        "left_shoulder": round(float(left_shoulder_angle), 1),
                        "right_knee": round(float(right_knee_angle), 1),
                        "left_knee": round(float(left_knee_angle), 1)
                    })

                    detected_frames += 1

                else:
                    out.write(frame)

                frame_count += 1

    finally:
        cap.release()
        out.release()

    right_elbow_angles = [
        item["right_elbow"] for item in angle_history
    ]

    return {
        "frames": frame_count,
        "detected_frames": detected_frames,
        "angle_history": angle_history,

        "average_elbow_angle": (
            round(float(np.mean(right_elbow_angles)), 1)
            if right_elbow_angles else None
        ),

        "annotated_video": output_path
    }
