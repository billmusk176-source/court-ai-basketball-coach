
import streamlit as st
import tempfile
import os
import pandas as pd

from pose_analyzer import analyze_video
from feedback import generate_feedback
from workout_generator import generate_workout
from progress_tracker import save_progress, load_progress
from ai_coach import generate_ai_feedback


# =================================================
# PAGE CONFIGURATION
# =================================================

st.set_page_config(
    page_title="Court AI",
    page_icon="🏀",
    layout="wide"
)


# =================================================
# CUSTOM DESIGN
# =================================================

st.markdown("""
<style>

/* Main background */
.stApp {
    background-color: #101410;
    color: #F3F5F2;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background-color: #171E18;
    border-right: 1px solid #29352B;
}

/* Main content spacing */
.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
    max-width: 1400px;
}

/* Headings */
h1, h2, h3 {
    color: #F3F5F2 !important;
    font-weight: 700 !important;
}

/* Normal text */
p, label, span {
    color: #D0D8D0;
}

/* Buttons */
.stButton > button {
    background-color: #B7F34A !important;
    color: #000000 !important;
    border: none !important;
    border-radius: 10px;
    padding: 0.65rem 1.2rem;
    font-weight: 700;
    transition: 0.2s ease;
}

.stButton > button p,
.stButton > button span {
    color: #000000 !important;
}

.stButton > button:hover {
    background-color: #D0FF75 !important;
    color: #000000 !important;
    border: none !important;
    transform: translateY(-2px);
}

/* Metric cards */
[data-testid="stMetric"] {
    background-color: #1B241D;
    border: 1px solid #304033;
    padding: 18px;
    border-radius: 14px;
}

/* Metric values */
[data-testid="stMetricValue"] {
    color: #B7F34A;
}

/* Inputs */
.stSelectbox > div > div,
.stFileUploader,
.stTextInput > div > div {
    background-color: #1B241D;
    border-radius: 10px;
}

/* Dividers */
hr {
    border-color: #304033;
}

/* Alerts */
[data-testid="stAlert"] {
    border-radius: 12px;
}

/* Dataframes */
[data-testid="stDataFrame"] {
    border: 1px solid #304033;
    border-radius: 12px;
}

/* Radio navigation */
.stRadio label {
    color: #F3F5F2 !important;
}

</style>
""", unsafe_allow_html=True)


# =================================================
# SESSION STATE
# =================================================

if "analysis_results" not in st.session_state:
    st.session_state.analysis_results = None

if "analysis_goal" not in st.session_state:
    st.session_state.analysis_goal = None

if "ai_feedback" not in st.session_state:
    st.session_state.ai_feedback = None

if "page" not in st.session_state:
    st.session_state.page = "Home"


# =================================================
# NAVIGATION CALLBACK
# =================================================

def navigate_to(target):
    st.session_state.page = target


# =================================================
# SIDEBAR NAVIGATION
# =================================================

with st.sidebar:

    st.title("🏀 COURT AI")

    st.caption("BASKETBALL PERFORMANCE")

    st.divider()

    page = st.radio(
        "NAVIGATION",
        [
            "Home",
            "Video Analysis",
            "AI Coach",
            "Workouts",
            "Progress"
        ],
        key="page",
        label_visibility="collapsed"
    )

    st.divider()

    st.caption(
        "YOUR PERSONAL BASKETBALL TRAINING ASSISTANT"
    )


# =================================================
# LOAD DATA
# =================================================

progress = load_progress()

results = st.session_state.analysis_results
saved_goal = st.session_state.analysis_goal


# =================================================
# HOME PAGE
# =================================================

if page == "Home":

    st.title("🏀 Welcome to Court AI")

    st.caption(
        "Your personal basketball training platform."
    )

    st.divider()

    st.subheader("Ready to improve your game?")

    st.write(
        "Analyze your movements, receive AI feedback, "
        "and track your basketball training."
    )

    col1, col2 = st.columns(2)

    with col1:

        st.metric(
            "Total Training Sessions",
            len(progress)
        )

    with col2:

        if results is not None:

            st.metric(
                "Latest Training Goal",
                saved_goal or "Not available"
            )

        else:

            st.metric(
                "Latest Training Goal",
                "Not started"
            )

    st.divider()

    st.subheader("Your Training Center")

    st.write("Choose what you want to work on.")

    col1, col2 = st.columns(2)

    with col1:

        st.markdown("### 🎥 Video Analysis")

        st.write(
            "Upload a basketball video and analyze "
            "your movements."
        )

        st.button(
            "Open Video Analysis",
            use_container_width=True,
            on_click=navigate_to,
            args=("Video Analysis",)
        )

    with col2:

        st.markdown("### 🧠 AI Coach")

        st.write(
            "Receive personalized feedback "
            "based on your movement data."
        )

        st.button(
            "Open AI Coach",
            use_container_width=True,
            on_click=navigate_to,
            args=("AI Coach",)
        )

    col1, col2 = st.columns(2)

    with col1:

        st.markdown("### 💪 Workouts")

        st.write(
            "Explore training exercises "
            "based on your selected goal."
        )

        st.button(
            "Open Workouts",
            use_container_width=True,
            on_click=navigate_to,
            args=("Workouts",)
        )

    with col2:

        st.markdown("### 📈 Progress")

        st.write(
            "Review your training history "
            "and movement measurements."
        )

        st.button(
            "Open Progress",
            use_container_width=True,
            on_click=navigate_to,
            args=("Progress",)
        )


# =================================================
# VIDEO ANALYSIS PAGE
# =================================================

elif page == "Video Analysis":

    st.title("🎥 Video Analysis")

    st.caption(
        "Analyze your basketball movements."
    )

    st.divider()

    col1, col2 = st.columns([2, 1])

    with col1:

        video = st.file_uploader(
            "Upload your basketball video",
            type=["mp4", "mov"]
        )

    with col2:

        goal = st.selectbox(
            "Training goal",
            [
                "Shooting",
                "Dribbling",
                "Strength",
                "Vertical Jump"
            ]
        )

    if video is not None:

        st.video(video)

        if st.button(
            "Analyze Video",
            type="primary",
            use_container_width=True
        ):

            video_path = None

            try:

                suffix = os.path.splitext(video.name)[1] or ".mp4"

                with tempfile.NamedTemporaryFile(
                    delete=False,
                    suffix=suffix
                ) as temp:

                    temp.write(video.getbuffer())
                    video_path = temp.name

                with st.spinner(
                    "Analyzing your movements..."
                ):

                    new_results = analyze_video(video_path)

                st.session_state.analysis_results = new_results
                st.session_state.analysis_goal = goal
                st.session_state.ai_feedback = None

                if new_results.get("angle_history"):

                    save_progress(goal, new_results)

                    st.success("Analysis completed!")

                else:

                    st.warning(
                        "No usable movement measurements were found."
                    )

            except Exception as e:

                st.error(f"Analysis failed: {e}")

            finally:

                if video_path and os.path.exists(video_path):
                    os.remove(video_path)

            st.rerun()

    # DISPLAY RESULTS

    results = st.session_state.analysis_results
    saved_goal = st.session_state.analysis_goal

    if results is not None:

        history = results.get("angle_history", [])

        st.divider()

        st.header("📊 Performance Analysis")

        st.caption(f"Training goal: {saved_goal}")

        if results.get("annotated_video"):

            st.subheader("Movement Tracking")

            st.video(results["annotated_video"])

        col1, col2 = st.columns(2)

        with col1:

            st.metric(
                "Frames analyzed",
                results.get("frames", 0)
            )

        with col2:

            st.metric(
                "Frames with body detected",
                results.get("detected_frames", 0)
            )

        if history:

            joint_options = {
                "Right Elbow": "right_elbow",
                "Left Elbow": "left_elbow",
                "Right Shoulder": "right_shoulder",
                "Left Shoulder": "left_shoulder",
                "Right Knee": "right_knee",
                "Left Knee": "left_knee"
            }

            st.subheader("Joint Measurements")

            joint_values = {}

            for label, key in joint_options.items():

                values = [
                    item.get(key)
                    for item in history
                    if isinstance(item.get(key), (int, float))
                    and not isinstance(item.get(key), bool)
                ]

                if values:

                    joint_values[label] = sum(values) / len(values)

            if joint_values:

                columns = st.columns(3)

                for index, (label, average) in enumerate(
                    joint_values.items()
                ):

                    with columns[index % 3]:

                        st.metric(
                            label,
                            f"{average:.1f}°"
                        )

            st.caption(
                "Joint angles are approximate 2D estimates. "
                "They do not independently determine technique quality."
            )

            with st.expander("📈 Explore Movement Graph"):

                available_joints = [
                    label
                    for label, key in joint_options.items()
                    if any(
                        isinstance(item.get(key), (int, float))
                        and not isinstance(item.get(key), bool)
                        for item in history
                    )
                ]

                if available_joints:

                    selected_joint = st.selectbox(
                        "Select a joint",
                        available_joints
                    )

                    selected_key = joint_options[selected_joint]

                    graph_data = pd.DataFrame([
                        {
                            "Time (seconds)": item.get("time"),
                            "Angle (degrees)": item.get(selected_key)
                        }
                        for item in history
                        if isinstance(item.get(selected_key), (int, float))
                        and not isinstance(item.get(selected_key), bool)
                        and isinstance(item.get("time"), (int, float))
                    ])

                    if not graph_data.empty:

                        graph_data = graph_data.set_index(
                            "Time (seconds)"
                        )

                        st.line_chart(graph_data)

                else:

                    st.info("No valid joint measurements available.")

            with st.expander("🏀 Basic Coaching Feedback"):

                feedback = generate_feedback(results)

                for message in feedback:

                    st.write(f"• {message}")

        else:

            st.warning(
                "No body movement was detected. "
                "Try a video where your full body is visible."
            )


# =================================================
# AI COACH PAGE
# =================================================

elif page == "AI Coach":

    st.title("🧠 AI Basketball Coach")

    st.caption(
        "Your personal movement analysis assistant."
    )

    st.divider()

    results = st.session_state.analysis_results
    saved_goal = st.session_state.analysis_goal

    if results is None or not results.get("angle_history"):

        st.info(
            "You need to analyze a basketball video first "
            "before generating AI feedback."
        )

        st.button(
            "Go to Video Analysis",
            on_click=navigate_to,
            args=("Video Analysis",)
        )

    else:

        st.subheader("Current Analysis")

        st.write(
            f"Training goal: **{saved_goal}**"
        )

        st.write(
            "Your AI Coach uses your estimated joint-angle "
            "measurements to generate recommendations."
        )

        if st.button(
            "Generate AI Feedback",
            type="primary",
            use_container_width=True
        ):

            with st.spinner(
                "Your AI coach is thinking..."
            ):

                st.session_state.ai_feedback = generate_ai_feedback(
                    results,
                    saved_goal
                )

        if st.session_state.ai_feedback:

            st.divider()

            st.subheader("Your Coaching Report")

            st.markdown(
                st.session_state.ai_feedback
            )


# =================================================
# WORKOUTS PAGE
# =================================================

elif page == "Workouts":

    st.title("💪 Training Workouts")

    st.caption(
        "Explore training exercises for your basketball goals."
    )

    st.divider()

    results = st.session_state.analysis_results
    saved_goal = st.session_state.analysis_goal

    if results is None:

        st.info(
            "Analyze a video first to generate workouts "
            "based on your selected training goal."
        )

        st.button(
            "Go to Video Analysis",
            on_click=navigate_to,
            args=("Video Analysis",)
        )

    else:

        st.subheader(
            f"Training Goal: {saved_goal}"
        )

        workouts = generate_workout(
            saved_goal,
            results
        )

        for index, workout in enumerate(workouts, start=1):

            with st.container(border=True):

                st.markdown(
                    f"### {index}. {workout['name']}"
                )

                col1, col2 = st.columns(2)

                with col1:

                    st.write(
                        f"**Sets:** {workout['sets']}"
                    )

                with col2:

                    st.write(
                        f"**Repetitions:** {workout['reps']}"
                    )

                st.write(workout["description"])

        st.caption(
            "Follow appropriate recovery periods and stop if "
            "an exercise causes pain."
        )


# =================================================
# PROGRESS PAGE
# =================================================

elif page == "Progress":

    st.title("📈 Training Progress")

    st.caption(
        "Review your basketball training history."
    )

    st.divider()

    progress = load_progress()

    if not progress.empty:

        col1, col2 = st.columns(2)

        with col1:

            st.metric(
                "Total Analyses",
                len(progress)
            )

        with col2:

            if "goal" in progress.columns:

                st.metric(
                    "Training Goals",
                    progress["goal"].nunique()
                )

        st.divider()

        st.subheader("Training History")

        st.dataframe(
            progress,
            use_container_width=True,
            hide_index=True
        )

        if "average_elbow" in progress.columns:

            st.subheader("Elbow Angle History")

            st.line_chart(
                progress.set_index("date")["average_elbow"]
            )

        if "average_knee" in progress.columns:

            st.subheader("Knee Angle History")

            st.line_chart(
                progress.set_index("date")["average_knee"]
            )

    else:

        st.info(
            "No training history yet. "
            "Analyze your first basketball video to get started!"
        )


# =================================================
# FOOTER
# =================================================

st.divider()

st.caption(
    "Court AI | Basketball movement estimates "
    "are intended for training support."
)
