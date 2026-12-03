
from openai import OpenAI
import os
import statistics


def generate_ai_feedback(results, goal):

    api_key = os.environ.get("OPENROUTER_API_KEY")

    if not api_key:
        return "OpenRouter API key not found. Check your terminal setup."

    history = results.get("angle_history", [])

    if not history:
        return "Not enough movement data to analyze."

    joints = [
        "right_elbow",
        "left_elbow",
        "right_shoulder",
        "left_shoulder",
        "right_knee",
        "left_knee"
    ]

    measurements = {}

    for joint in joints:

        values = [
            frame.get(joint)
            for frame in history
            if isinstance(frame.get(joint), (int, float))
            and not isinstance(frame.get(joint), bool)
        ]

        if values:
            measurements[joint] = {
                "average": round(statistics.mean(values), 1),
                "samples": len(values)
            }

    if not measurements:
        return "No valid joint measurements were found."

    # Compare left and right sides
    comparisons = {}

    for left, right, name in [
        ("left_elbow", "right_elbow", "elbows"),
        ("left_shoulder", "right_shoulder", "shoulders"),
        ("left_knee", "right_knee", "knees")
    ]:

        if left in measurements and right in measurements:

            difference = abs(
                measurements[left]["average"]
                - measurements[right]["average"]
            )

            comparisons[name] = round(difference, 1)

    prompt = f"""
You are a supportive basketball movement coach.

PLAYER GOAL:
{goal}

MOVEMENT DATA:
{measurements}

LEFT-RIGHT DIFFERENCES:
{comparisons}

Write a concise coaching report with only these sections:

## 1. Main Observation
Explain the most useful finding from the measurements.

## 2. Three Recommendations
Give up to three practical ways to improve.

## 3. Next Practice
Suggest a short, goal-related practice plan.

IMPORTANT RULES:
- Use simple language.
- Focus only on the player's selected goal.
- Do not discuss joints unrelated to the goal.
- Do not invent movements or observations.
- An angle alone cannot prove good or bad technique.
- Measurements are approximate 2D estimates.
- Camera position and tracking errors can affect accuracy.
- If data is insufficient, clearly say so.
- Do not treat left-right differences as proof of a problem.
- Include reasonable recovery time.
- Keep the entire report concise.
"""

    try:

        client = OpenAI(
            api_key=api_key,
            base_url="https://openrouter.ai/api/v1",
            default_headers={
                "HTTP-Referer": "http://localhost:8501",
                "X-Title": "Basketball AI Coach"
            }
        )

        response = client.chat.completions.create(
            model="openrouter/free",
            messages=[
                {
                    "role": "system",
                    "content": "You are a concise and supportive basketball movement coach."
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            temperature=0.4,
            max_tokens=1500,
            extra_body={
                "reasoning": {
                    "effort": "low"
                }
            }
        )

        if not response.choices:
            return "The AI provider returned no response."

        message = response.choices[0].message

        if message.content:
            return message.content

        return "The AI returned an empty response."

    except Exception as e:
        return f"AI Coach Error: {str(e)}"
