
def generate_workout(goal, results):

    workouts = {
        "Shooting": [
            {
                "name": "Form Shooting",
                "sets": "3 sets",
                "reps": "10 shots",
                "description": "Practice controlled shooting from close range."
            },
            {
                "name": "Spot Shooting",
                "sets": "3 sets",
                "reps": "5 shots from each spot",
                "description": "Practice shooting from different court positions."
            },
            {
                "name": "Free Throws",
                "sets": "3 sets",
                "reps": "5 shots",
                "description": "Focus on a consistent shooting routine."
            }
        ],

        "Dribbling": [
            {
                "name": "Stationary Dribbling",
                "sets": "3 sets",
                "reps": "30 seconds",
                "description": "Practice controlled dribbling with each hand."
            },
            {
                "name": "Crossover Practice",
                "sets": "3 sets",
                "reps": "30 seconds",
                "description": "Practice smooth, controlled crossovers."
            },
            {
                "name": "Moving Dribbles",
                "sets": "3 sets",
                "reps": "20 seconds",
                "description": "Practice dribbling while moving at a comfortable pace."
            }
        ],

        "Strength": [
            {
                "name": "Bodyweight Squats",
                "sets": "2 sets",
                "reps": "8 repetitions",
                "description": "Practice controlled lower-body movement."
            },
            {
                "name": "Incline Push-ups",
                "sets": "2 sets",
                "reps": "8 repetitions",
                "description": "Build upper-body strength with controlled movement."
            },
            {
                "name": "Glute Bridges",
                "sets": "2 sets",
                "reps": "10 repetitions",
                "description": "Practice controlled hip extension."
            }
        ],

        "Vertical Jump": [
            {
                "name": "Jump Technique Practice",
                "sets": "2 sets",
                "reps": "5 jumps",
                "description": "Practice comfortable takeoff and balanced landing."
            },
            {
                "name": "Calf Raises",
                "sets": "2 sets",
                "reps": "10 repetitions",
                "description": "Practice controlled ankle movement."
            },
            {
                "name": "Single-leg Balance",
                "sets": "2 sets",
                "reps": "15 seconds each side",
                "description": "Practice maintaining balance on each leg."
            }
        ]
    }

    if goal not in workouts:
        return []

    return workouts[goal]
