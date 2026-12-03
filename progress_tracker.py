
import pandas as pd
import os
from datetime import datetime

PROGRESS_FILE = "progress.csv"


def save_progress(goal, results):

    history = results["angle_history"]

    if not history:
        return

    average_elbow = sum(
        item["right_elbow"] for item in history
    ) / len(history)

    average_knee = sum(
        item["right_knee"] for item in history
    ) / len(history)

    new_record = pd.DataFrame([{
        "date": datetime.now().strftime("%Y-%m-%d %H:%M"),
        "goal": goal,
        "average_elbow": round(average_elbow, 1),
        "average_knee": round(average_knee, 1)
    }])

    if os.path.exists(PROGRESS_FILE):
        old_data = pd.read_csv(PROGRESS_FILE)

        updated_data = pd.concat(
            [old_data, new_record],
            ignore_index=True
        )
    else:
        updated_data = new_record

    updated_data.to_csv(PROGRESS_FILE, index=False)


def load_progress():

    if os.path.exists(PROGRESS_FILE):
        return pd.read_csv(PROGRESS_FILE)

    return pd.DataFrame()
