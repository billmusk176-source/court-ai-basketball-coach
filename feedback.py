
def generate_feedback(results):

    history = results["angle_history"]

    if not history:
        return ["I couldn't detect enough body movement. Try another video."]

    feedback = []

    # Calculate average joint angles
    averages = {
        "right_elbow": sum(
            item["right_elbow"] for item in history
        ) / len(history),

        "left_elbow": sum(
            item["left_elbow"] for item in history
        ) / len(history),

        "right_knee": sum(
            item["right_knee"] for item in history
        ) / len(history),

        "left_knee": sum(
            item["left_knee"] for item in history
        ) / len(history)
    }

    # Elbow movement observations
    if averages["right_elbow"] < 70:
        feedback.append(
            "Your right elbow stays quite bent on average. "
            "Review your shooting motion from the side."
        )

    elif averages["right_elbow"] > 160:
        feedback.append(
            "Your right elbow is relatively extended on average. "
            "Check the full shooting motion to understand when this occurs."
        )

    else:
        feedback.append(
            "Your right elbow shows a moderate average bend. "
            "Review the video to examine how it changes during your shot."
        )

    # Knee movement observations
    if averages["right_knee"] < 120:
        feedback.append(
            "Your right knee shows noticeable bending on average. "
            "Review whether your leg movement feels controlled."
        )

    else:
        feedback.append(
            "Your right knee stays relatively extended on average. "
            "Check whether the video captures your full shooting motion."
        )

    # Left and right knee comparison
    knee_difference = abs(
        averages["right_knee"] - averages["left_knee"]
    )

    if knee_difference > 20:
        feedback.append(
            "Your left and right knee measurements differ. "
            "Camera angle and body positioning may affect this result."
        )

    else:
        feedback.append(
            "Your left and right knee measurements are relatively similar."
        )

    feedback.append(
        "These observations are based on average 2D joint angles. "
        "They do not determine shooting accuracy or prove that your "
        "shooting form is correct."
    )

    return feedback
