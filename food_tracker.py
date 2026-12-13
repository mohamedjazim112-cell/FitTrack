import random
from datetime import date
import streamlit as st
from database import get_foods, add_food_log, get_daily_food, delete_food_log

FOOD_TOASTS = [
    "🥗 Fueling the machine! +20 XP earned!",
    "🍗 Gains are made in the kitchen. Nice log!",
    "🔥 Macros tracked—staying locked in!",
    "⚡ Clean fuel in, heavy lifts out. +20 XP!",
]


def render_food_tracker():
    st.header("🍎 Food & Calorie Tracker")
    today_str = date.today().isoformat()

    foods = get_foods()
    food_map = {f[1]: f for f in foods}  # name -> (id, name, cal, protein, carbs, fat)

    st.subheader("Add Your Food")

    selected_name = st.selectbox("Select Food", list(food_map.keys()))
    meal = st.selectbox("Select Meal", ["Breakfast", "Lunch", "Dinner", "Snacks"])
    quantity = st.number_input("Quantity (grams)", min_value=1, max_value=2000, value=100)

    if st.button("Add Food"):
        add_food_log(food_map[selected_name], meal, quantity, today_str)
        st.success(f"{selected_name} added successfully!")
        st.toast(random.choice(FOOD_TOASTS), icon="🥗")

    st.divider()
    st.subheader("Today's Food Log")

    records = get_daily_food(today_str)

    if records:
        food_log = [
            {
                "Food": r[1],
                "Meal": r[2],
                "Quantity (g)": r[3],
                "Calories": round(r[4], 1),
                "Protein (g)": round(r[5], 1),
                "Carbs (g)": round(r[6], 1),
                "Fat (g)": round(r[7], 1),
            }
            for r in records
        ]

        st.dataframe(food_log, use_container_width=True)

        total_calories = sum(r[4] for r in records)
        total_protein = sum(r[5] for r in records)
        total_carbs = sum(r[6] for r in records)
        total_fat = sum(r[7] for r in records)

        st.subheader("Daily Nutrition Summary")

        col1, col2, col3, col4 = st.columns(4)
        col1.metric("Calories", f"{total_calories:.0f} kcal")
        col2.metric("Protein", f"{total_protein:.1f} g")
        col3.metric("Carbs", f"{total_carbs:.1f} g")
        col4.metric("Fat", f"{total_fat:.1f} g")

        st.subheader("Manage Entries")
        for r in records:
            c1, c2 = st.columns([4, 1])
            c1.write(f"**{r[1]}** ({r[2]}) — {r[3]}g | {r[4]:.0f} kcal")
            if c2.button("🗑️ Delete", key=f"del_food_{r[0]}"):
                delete_food_log(r[0])
                st.rerun()
    else:
        st.info("You haven't added any food yet today.")