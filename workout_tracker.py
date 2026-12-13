import random
from datetime import date
import streamlit as st
from database import (
    add_workout,
    get_workouts,
    delete_workout
)


def render_workout_tracker():

    st.title("🏋️ Workout Tracker")
    st.write("Track your gym exercises and progress!")

    exercises = {
        "Chest": [
            "Bench Press",
            "Incline Dumbbell Press",
            "Chest Fly"
        ],
        "Back": [
            "Lat Pulldown",
            "Seated Row",
            "Deadlift"
        ],
        "Legs": [
            "Squats",
            "Leg Press",
            "Leg Extension"
        ],
        "Shoulders": [
            "Shoulder Press",
            "Lateral Raises"
        ],
        "Arms": [
            "Bicep Curl",
            "Tricep Pushdown"
        ],
        "Other": [
            "Plank",
            "Running",
            "Cycling"
        ]
    }

    st.subheader("➕ Add New Workout")

    muscle_group = st.selectbox(
        "Select Muscle Group",
        list(exercises.keys())
    )

    exercise = st.selectbox(
        "Select Exercise",
        exercises[muscle_group]
    )

    col1, col2 = st.columns(2)

    with col1:
        sets = st.number_input(
            "Number of Sets",
            min_value=1,
            max_value=20,
            value=3
        )

        reps = st.number_input(
            "Repetitions",
            min_value=1,
            max_value=100,
            value=12
        )

    with col2:
        weight = st.number_input(
            "Weight (kg)",
            min_value=0.0,
            max_value=500.0,
            value=10.0
        )

        workout_date = st.date_input(
            "Workout Date",
            value=date.today()
        )

    notes = st.text_input("Workout Notes")

    if st.button("Save Workout"):
        add_workout(
            exercise,
            muscle_group,
            int(sets),
            int(reps),
            weight,
            workout_date.isoformat(),
            notes
        )
        st.success("Workout saved successfully!")
        WORKOUT_TOASTS = [
            "🔥 Light weight, baby! +50 XP earned!",
            "💪 Another set in the bank. Your future self says thanks!",
            "🏋️ Gravity just lost that round. +50 XP!",
            "⚡ Beast mode unlocked—keep stacking those reps!",
            "🏆 Champions don't skip. Logged and loaded!",
        ]
        st.toast(random.choice(WORKOUT_TOASTS), icon="🔥")

    st.divider()

    st.subheader("📋 Workout History")

    records = get_workouts()

    if records:
        for record in records:
            with st.expander(f"{record[1]} - {record[6]}"):
                st.write("Muscle Group:", record[2])
                st.write("Sets:", record[3])
                st.write("Reps:", record[4])
                st.write("Weight:", record[5], "kg")
                st.write("Notes:", record[7] or "None")

                if st.button("Delete Workout", key=f"delete_{record[0]}"):
                    delete_workout(record[0])
                    st.rerun()
    else:
        st.info("No workouts recorded yet.")