
# 🏀 Court AI — Basketball Training Coach

An AI-powered basketball training assistant that helps players analyze their movements, receive feedback, and track their training progress.

## ✨ Features

- **Video Analysis:** Analyze basketball movements using pose detection.
- **AI Coach:** Receive additional feedback based on movement measurements.
- **Workout Generator:** Get workout suggestions for different basketball goals.
- **Progress Tracking:** Save and review training progress.
- **Dashboard:** Access the different training tools in one interface.

## 🛠️ Technologies Used

- Python
- Streamlit
- MediaPipe
- OpenCV
- NumPy
- Pandas
- OpenRouter API

## 🚀 Installation

### 1. Download the project

Clone the repository:

```bash
git clone https://github.com/billmusk176-source/court-ai-basketball-coach.git
```

### 2. Open the project folder

```bash
cd court-ai-basketball-coach
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

Activate it on Mac:

```bash
source .venv/bin/activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the application

```bash
python -m streamlit run app.py
```

## 🔑 AI Coach API Setup

The AI Coach uses an OpenRouter API key.

Set your own key in the terminal:

```bash
export OPENROUTER_API_KEY="your_api_key_here"
```

Never upload your API key to GitHub or share it publicly.

## 📌 Notes

- Camera angle and visibility can affect pose detection accuracy.
- AI feedback is intended as general training guidance, not professional coaching.
- Each user should configure their own API key.

## 👨‍💻 Author

Created as a basketball and AI development project.
