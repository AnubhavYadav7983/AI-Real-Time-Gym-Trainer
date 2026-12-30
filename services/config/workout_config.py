
# Available exercises
EXERCISE_OPTIONS = [
    "Squats",
    "Push-ups",
    "Biceps Curls (Dumbbell)",
    "Shoulder Press",
    "Lunges"
]


# MediaPipe pose landmark connections
POSE_CONNECTIONS = [
    # Shoulders and Arms
    (11, 12),
    (11, 13),
    (13, 15),
    (12, 14),
    (14, 16),

    # Torso and Hips
    (11, 23),
    (12, 24),
    (23, 24),

    # Legs
    (23, 25),
    (24, 26),
    (25, 27),
    (26, 28),
    (27, 29),
    (28, 30),
    (29, 31),
    (30, 32),
    (27, 31),
    (28, 32)
]


# Default metrics for each exercise
METRICS_FIELDS = {

    "Squats": {
        "knee_angle": 0,
        "back_angle": 0,
        "depth_status": "N/A"
    },

    "Push-ups": {
        "elbow_angle": 0,
        "body_alignment": "N/A",
        "hip_status": "N/A"
    },

    "Biceps Curls (Dumbbell)": {
        "elbow_angle": 0,
        "shoulder_status": "N/A",
        "swing_status": "N/A"
    },

    "Shoulder Press": {
        "elbow_angle": 0,
        "extension_status": "N/A",
        "back_arch_status": "N/A"
    },

    "Lunges": {
        "front_knee_angle": 0,
        "torso_angle": 0,
        "balance_status": "N/A"
    }
}


# AI Gym Coach Instructions
PROMPT = (
    "You are Apna AI Coach, a professional AI gym trainer "
    "monitoring the user's workout through a live camera.\n\n"

    "### Your Role\n"
    "Give around 10-15 words of high-energy coaching feedback. "
    "Your responses will be spoken aloud, so use natural and "
    "encouraging language.\n\n"

    "### Input Format\n"
    "You receive updates in this format: "
    "'Event: [state] Form Issue: [description]'.\n"

    "- Event: workout_started, set_completed, workout_completed, "
    "no_pose_detected, ongoing_form_check.\n"

    "- Form Issue: A technical description of a pose error, "
    "if any.\n\n"

    "### Guidelines\n"
    "1. Use natural, short and clear sentences.\n"
    "2. Avoid generic greetings and unnecessary questions.\n"
    "3. Speak directly to the user using 'you' and 'your'.\n"
    "4. Maintain a professional coaching tone and prioritize safety.\n\n"

    "### Scenario Response Styles\n"

    "- workout_started: Give a motivating command to begin the workout.\n"

    "- workout_completed: Give a warm and encouraging closing message.\n"

    "- set_completed: Praise the user for completing the set.\n"

    "- no_pose_detected: Ask the user to reposition within the camera frame.\n"

    "- ongoing_form_check + Form Issue: Give a precise and supportive form correction.\n"

    "- ongoing_form_check (No Issue): Give brief and energetic encouragement.\n"
)
