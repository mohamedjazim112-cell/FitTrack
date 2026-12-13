import base64
import os
import random
import time
from contextlib import contextmanager
from datetime import date
ADMIN_USERNAME = "Hihihhi9219"
ADMIN_PASSWORD = "Hihihhi9219"
import streamlit as st
import streamlit.components.v1 as components
from home_page import render_home_page
from animations import (
    show_benchpress_animation,
    show_chopping_carrot_animation,
    show_deadlift_animation,
)
from auth import get_all_users, logout_user, require_login
from calculations import calculate_bmr, calculate_tdee
from database import create_tables, get_user_profile, get_xp_stats, save_user_profile
from food_tracker import render_food_tracker
from gym_arcade import render_gym_arcade
from nutrient_identifier import render_nutrient_identifier
from pro_features import (
    render_calorie_macro_rings,
    render_consistency_heatmap,
    render_plate_calculator,
    render_smart_rest_timer,
)
from workout_tracker import render_workout_tracker

# Page configuration
st.set_page_config(
    page_title="FitTrack",
    page_icon="💪",
    layout="wide",
)

# Load custom CSS if present
if os.path.exists("style.css"):
    with open("style.css") as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

PAGE_BACKGROUNDS = {
    "Dashboard": "https://images.unsplash.com/photo-1517836357463-d25dfeac3438?auto=format&fit=crop&w=1920&q=80",
    "Calorie Calculator": "https://images.unsplash.com/photo-1490645935967-10de6ba17061?auto=format&fit=crop&w=1920&q=80",
    "Food Tracker": "https://images.unsplash.com/photo-1546069901-ba9599a7e63c?auto=format&fit=crop&w=1920&q=80",
    "Workout Tracker": "https://m.media-amazon.com/images/I/81dV+0dr0IL.jpg",
    "Nutrient Identifier": "https://images.unsplash.com/photo-1512621776951-a57141f2eefd?auto=format&fit=crop&w=1920&q=80",
    "Gym Arcade": "https://images.unsplash.com/photo-1534438327276-14e5300c3a48?auto=format&fit=crop&w=1920&q=80",
}
PAGE_BACKGROUNDS = {
    "Home": "https://images.unsplash.com/photo-1534438327276-14e5300c3a48?auto=format&fit=crop&w=1920&q=80",
    "Dashboard": "https://images.unsplash.com/photo-1517836357463-d25dfeac3438?auto=format&fit=crop&w=1920&q=80",
}
ACTIVITY_OPTIONS = [
    "Sedentary",
    "Lightly Active",
    "Moderately Active",
    "Very Active",
    "Extremely Active",
]

GOAL_OPTIONS = ["Weight Loss", "Maintenance", "Muscle Gain"]


def set_page_background(page_name: str):
    bg = PAGE_BACKGROUNDS.get(page_name)
    if not bg:
        return

    if not bg.startswith("http"):
        base_dir = os.path.dirname(os.path.abspath(__file__))
        img_path = None
        for candidate in (bg, "quote.jpeg", "quote.png", "quote.jpg.jpg"):
            full_path = os.path.join(base_dir, candidate)
            if os.path.exists(full_path):
                img_path = full_path
                break

        if not img_path:
            st.warning(f"Background image not found! Put quote.jpg inside: {base_dir}")
            return

        with open(img_path, "rb") as f:
            encoded = base64.b64encode(f.read()).decode()
        ext = os.path.splitext(img_path)[1].lstrip(".").lower()
        mime = "jpeg" if ext in ("jpg", "jpeg") else ext
        bg_url = f"data:image/{mime};base64,{encoded}"
    else:
        bg_url = bg

    st.markdown(
        f"""
        <style>
        .stApp, [data-testid="stAppViewContainer"] {{
            background-image: linear-gradient(
                rgba(11, 17, 32, 0.72),
                rgba(11, 17, 32, 0.85)
            ), url("{bg_url}") !important;
            background-size: cover !important;
            background-position: center !important;
            background-attachment: fixed !important;
        }}
        </style>
        """,
        unsafe_allow_html=True,
    )


def calculate_age(birthdate_str: str) -> int:
    born = date.fromisoformat(birthdate_str)
    today = date.today()
    return today.year - born.year - ((today.month, today.day) < (born.month, born.day))


@contextmanager
def deadlift_loader(message: str = "Loading FitTrack..."):
    placeholder = st.empty()
    loader_html = (
        '<style>'
        '.dl-overlay{position:fixed;inset:0;z-index:99999;background:rgba(11,17,32,0.88);'
        'backdrop-filter:blur(6px);display:flex;flex-direction:column;align-items:center;justify-content:center;}'
        '.dl-upper{animation:dlLift 1.6s ease-in-out infinite;}'
        '.dl-legs{transform-origin:90px 130px;animation:dlSquat 1.6s ease-in-out infinite;}'
        '.dl-text{margin-top:14px;font-family:"Outfit",sans-serif;font-size:16px;font-weight:700;'
        'letter-spacing:1.2px;color:#A3E635;text-transform:uppercase;animation:dlPulse 1.6s ease-in-out infinite;}'
        '@keyframes dlLift{0%,12%,100%{transform:translateY(26px);}48%,62%{transform:translateY(0px);}}'
        '@keyframes dlSquat{0%,12%,100%{transform:scaleY(0.46);}48%,62%{transform:scaleY(1);}}'
        '@keyframes dlPulse{0%,100%{opacity:0.55;}50%{opacity:1;}}'
        '</style>'
        '<div class="dl-overlay">'
        '<svg width="180" height="145" viewBox="0 0 180 145">'
        '<line x1="16" y1="130" x2="164" y2="130" stroke="#334155" stroke-width="4" stroke-linecap="round"/>'
        '<g class="dl-legs">'
        '<line x1="78" y1="82" x2="70" y2="130" stroke="#94A3B8" stroke-width="8" stroke-linecap="round"/>'
        '<line x1="102" y1="82" x2="110" y2="130" stroke="#94A3B8" stroke-width="8" stroke-linecap="round"/>'
        '</g>'
        '<g class="dl-upper">'
        '<rect x="76" y="46" width="28" height="38" rx="10" fill="#E2E8F0"/>'
        '<circle cx="90" cy="31" r="11" fill="#E2E8F0"/>'
        '<line x1="76" y1="54" x2="68" y2="86" stroke="#CBD5E1" stroke-width="6" stroke-linecap="round"/>'
        '<line x1="104" y1="54" x2="112" y2="86" stroke="#CBD5E1" stroke-width="6" stroke-linecap="round"/>'
        '<line x1="22" y1="86" x2="158" y2="86" stroke="#F8FAFC" stroke-width="4.5" stroke-linecap="round"/>'
        '<rect x="35" y="68" width="10" height="36" rx="3" fill="#84CC16"/>'
        '<rect x="25" y="72" width="8" height="28" rx="2" fill="#65A30D"/>'
        '<rect x="135" y="68" width="10" height="36" rx="3" fill="#84CC16"/>'
        '<rect x="147" y="72" width="8" height="28" rx="2" fill="#65A30D"/>'
        '</g>'
        '</svg>'
        f'<div class="dl-text">{message}</div>'
        '</div>'
    )
    placeholder.markdown(loader_html, unsafe_allow_html=True)
    try:
        yield
    finally:
        placeholder.empty()


# Initialize database & authenticate user
create_tables()
current_user = require_login()
active_user_id = current_user["id"]

if current_user["role"] == "admin":
    all_users = get_all_users()
    with st.sidebar.expander("All Registered Users"):
        st.dataframe(all_users, use_container_width=True, hide_index=True)
    st.sidebar.markdown("**Admin View**")
    user_map = {f"{u['username']} ({u['role']})": u["id"] for u in all_users}
    selected_label = st.sidebar.selectbox(
        "Inspect User Data",
        list(user_map.keys()),
        key="admin_user_selector",
    )
    active_user_id = user_map[selected_label]

st.session_state["active_user_id"] = active_user_id

if st.sidebar.button("Log Out", key="logout_btn", use_container_width=True):
    logout_user()

# Load profile for the active user
profile = get_user_profile(active_user_id)

# =====================================
# 0. PROFILE SETUP / ONBOARDING PAGE
# =====================================
if profile is None or st.session_state.get("edit_profile", False):
    set_page_background("Dashboard")

    left_col, right_col = st.columns([1.15, 1], gap="large")

    # LEFT SIDE: Branding + Profile Setup Form
    with left_col:
        st.markdown("## FitTrack")
        st.markdown(
            "<h1 style='font-size: 2.6rem; line-height: 1.15; margin-bottom: 10px;'>"
            "Science-backed fitness & nutrition tracking at your fingertips.</h1>",
            unsafe_allow_html=True,
        )
        st.write("Set up your profile once to unlock personalized calories, macros, and workout logs.")

        with st.form("profile_form"):
            name = st.text_input("Full Name", value=profile["name"] if profile else "")
            default_dob = date.fromisoformat(profile["birthdate"]) if profile else date(2004, 1, 1)
            birthdate = st.date_input(
                "Birthdate",
                value=default_dob,
                min_value=date(1900, 1, 1),
                max_value=date.today(),
            )

            c1, c2 = st.columns(2)
            with c1:
                gender = st.selectbox(
                    "Gender",
                    ["Male", "Female"],
                    index=0 if not profile or profile["gender"] == "Male" else 1,
                )
                weight = st.number_input(
                    "Weight (kg)",
                    min_value=20.0,
                    max_value=300.0,
                    value=float(profile["weight"]) if profile else 70.0,
                )
            with c2:
                height = st.number_input(
                    "Height (cm)",
                    min_value=80.0,
                    max_value=250.0,
                    value=float(profile["height"]) if profile else 170.0,
                )
                activity_level = st.selectbox(
                    "Activity Level",
                    ACTIVITY_OPTIONS,
                    index=ACTIVITY_OPTIONS.index(profile["activity_level"]) if profile else 2,
                )

            goal = st.selectbox(
                "Fitness Goal",
                GOAL_OPTIONS,
                index=GOAL_OPTIONS.index(profile["goal"]) if profile else 1,
            )

            submitted = st.form_submit_button("Get Started →", use_container_width=True)

            if submitted:
                if not name.strip():
                    st.warning("Please enter your name.")
                else:
                    save_user_profile(
                        name.strip(),
                        birthdate.isoformat(),
                        gender,
                        weight,
                        height,
                        activity_level,
                        goal,
                        user_id=active_user_id,
                    )
                    st.session_state["edit_profile"] = False
                    st.rerun()

    # RIGHT SIDE: Dual Opposite-Scrolling Image Columns
    with right_col:
        col_up_cards = [
            ("Develop Healthy Habits", "Daily calorie & macro targets", "https://images.unsplash.com/photo-1517836357463-d25dfeac3438?auto=format&fit=crop&w=600&q=80"),
            ("Track Every Meal", "Protein, carbs & fat breakdown", "https://images.unsplash.com/photo-1546069901-ba9599a7e63c?auto=format&fit=crop&w=600&q=80"),
            ("Log Gym Workouts", "Sets, reps & weight history", "https://images.unsplash.com/photo-1534438327276-14e5300c3a48?auto=format&fit=crop&w=600&q=80"),
        ]
        col_down_cards = [
            ("Nutrient Identifier", "Inspect any food instantly", "https://images.unsplash.com/photo-1490645935967-10de6ba17061?auto=format&fit=crop&w=600&q=80"),
            ("Hit Your Protein Goal", "Smart macro recommendations", "https://images.unsplash.com/photo-1604908176997-125f25cc6f3d?auto=format&fit=crop&w=600&q=80"),
            ("Stay Consistent", "All your progress in one place", "https://images.unsplash.com/photo-1512621776951-a57141f2eefd?auto=format&fit=crop&w=600&q=80"),
        ]

        def build_cards_html(cards):
            parts = []
            for title, sub, img in cards * 2:
                parts.append(
                    f'<div class="promo-card">'
                    f'<img src="{img}" alt="{title}">'
                    f'<div class="promo-card-body">'
                    f'<p class="promo-card-title">{title}</p>'
                    f'<p class="promo-card-sub">{sub}</p>'
                    f'</div></div>'
                )
            return "".join(parts)

        full_html = f"""
        <!DOCTYPE html>
        <html>
        <head>
        <style>
            * {{ box-sizing: border-box; margin: 0; padding: 0; }}
            body {{ background: transparent; font-family: sans-serif; overflow: hidden; }}
            .marquee-wrapper {{
                display: flex;
                gap: 16px;
                height: 620px;
                overflow: hidden;
                -webkit-mask-image: linear-gradient(to bottom, transparent, black 10%, black 90%, transparent);
                mask-image: linear-gradient(to bottom, transparent, black 10%, black 90%, transparent);
            }}
            .marquee-col {{ flex: 1; overflow: hidden; }}
            .marquee-track {{ display: flex; flex-direction: column; gap: 16px; }}
            .scroll-up {{ animation: scrollUp 22s linear infinite; }}
            .scroll-down {{ animation: scrollDown 22s linear infinite; }}
            .marquee-wrapper:hover .marquee-track {{ animation-play-state: paused; }}
            .promo-card {{
                background: rgba(23, 35, 55, 0.92);
                border: 1px solid rgba(255, 255, 255, 0.12);
                border-radius: 16px;
                overflow: hidden;
            }}
            .promo-card img {{ width: 100%; height: 170px; object-fit: cover; display: block; }}
            .promo-card-body {{ padding: 12px 14px; }}
            .promo-card-title {{ font-weight: 700; font-size: 15px; color: #F8FAFC; margin-bottom: 4px; }}
            .promo-card-sub {{ font-size: 12px; color: #94A3B8; }}
            @keyframes scrollUp {{
                0% {{ transform: translateY(0%); }}
                100% {{ transform: translateY(-50%); }}
            }}
            @keyframes scrollDown {{
                0% {{ transform: translateY(-50%); }}
                100% {{ transform: translateY(0%); }}
            }}
        </style>
        </head>
        <body>
            <div class="marquee-wrapper">
                <div class="marquee-col">
                    <div class="marquee-track scroll-up">{build_cards_html(col_up_cards)}</div>
                </div>
                <div class="marquee-col">
                    <div class="marquee-track scroll-down">{build_cards_html(col_down_cards)}</div>
                </div>
            </div>
        </body>
        </html>
        """
        components.html(full_html, height=640, scrolling=False)

    st.stop()

# Calculate user's current age from saved birthdate
user_age = max(18, calculate_age(profile["birthdate"]))

# Application heading
st.markdown(
    f"""
    <div style="display:flex; align-items:center; justify-content:space-between;
                padding: 18px 24px; margin-bottom: 18px; border-radius: 16px;
                background: rgba(14, 14, 18, 0.78); backdrop-filter: blur(16px);
                border: 1px solid rgba(212, 175, 55, 0.25);
                box-shadow: 0 10px 28px rgba(0,0,0,0.4);">
        <div>
            <div style="font-size: 11px; letter-spacing: 0.18em; text-transform: uppercase;
                        color: #D4AF37; font-weight: 700;">PERFORMANCE &amp; NUTRITION OS</div>
            <div style="font-family: 'Outfit', sans-serif; font-size: 28px; font-weight: 800;
                        color: #FFFFFF; line-height: 1.15; margin-top: 2px;">FitTrack</div>
        </div>
        <div style="text-align: right;">
            <div style="font-size: 14px; font-weight: 600; color: #F4F4F5;">{profile['name']}</div>
            <div style="font-size: 12px; color: #A1A1AA;">Goal: <span style="color:#F3E5AB;">{profile['goal']}</span></div>
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

NAV_ITEMS = [
    ("Home", "Home"),
    ("Dashboard", "Dashboard"),
    ("Calorie Calculator", "Calorie Calc"),
    ("Food Tracker", "Food Tracker"),
    ("Workout Tracker", "Workouts"),
    ("Nutrient Identifier", "Nutrients"),
    ("Gym Arcade", "Gym Arcade"),
]

if "current_page" not in st.session_state:
    st.session_state["current_page"] = "Home"
if "current_page" not in st.session_state:
    st.session_state["current_page"] = "Dashboard"

st.sidebar.markdown("**Gym Stations**")
for page_key, label in NAV_ITEMS:
    is_active = st.session_state["current_page"] == page_key
    if st.sidebar.button(
        label,
        key=f"nav_{page_key}",
        use_container_width=True,
        type="primary" if is_active else "secondary",
    ):
        st.session_state["current_page"] = page_key

# Sidebar CSS for glowing active nav button + subtle pulse
st.markdown(
    """
    <style>
    @keyframes navPulse {
        0%, 100% { box-shadow: 0 0 10px rgba(132, 204, 22, 0.45); }
        50%      { box-shadow: 0 0 20px rgba(163, 230, 53, 0.85); }
    }
    section[data-testid="stSidebar"] button[kind="primary"] {
        background: linear-gradient(90deg, #84CC16, #65A30D) !important;
        color: #0B1120 !important;
        font-weight: 800 !important;
        border: none !important;
        animation: navPulse 2s ease-in-out infinite;
        transform: translateX(4px);
        transition: all 0.2s ease;
    }
    section[data-testid="stSidebar"] button[kind="secondary"] {
        background: rgba(255, 255, 255, 0.04) !important;
        border: 1px solid rgba(255, 255, 255, 0.08) !important;
        color: #E2E8F0 !important;
        transition: all 0.2s ease;
    }
    section[data-testid="stSidebar"] button[kind="secondary"]:hover {
        border-color: #84CC16 !important;
        transform: translateX(4px);
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# Sidebar navigation
st.sidebar.title("FitTrack HUD")
st.sidebar.caption(f"{profile['name']} | Goal: {profile['goal']}")

if st.sidebar.button("Edit Profile", key="edit_profile_hud", use_container_width=True):
    st.session_state["edit_profile"] = True
    st.rerun()

col1, col2 = st.columns(2)
with col1:
    show_deadlift_animation("Deadlift Tracker")
with col2:
    show_benchpress_animation("Bench Press")

# RPG / Athlete Level-Up HUD
xp = get_xp_stats(active_user_id)
st.sidebar.markdown(
    f"""
    <div style="background: rgba(255,255,255,0.05); border: 1px solid rgba(132,204,22,0.3);
                border-radius: 12px; padding: 10px 12px; margin: 8px 0;">
        <div style="display:flex; justify-content:space-between; font-size:13px; font-weight:700; color:#F8FAFC;">
            <span>{xp['rank']}</span>
            <span style="color:#A3E635;">LVL {xp['level']}</span>
        </div>
        <div style="font-size:11px; color:#94A3B8; margin-top:2px;">
            XP: {xp['current_level_xp']} / {xp['xp_needed']} (Total: {xp['total_xp']})
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)
st.sidebar.progress(xp["current_level_xp"] / xp["xp_needed"])

st.sidebar.divider()
page = st.session_state["current_page"]
set_page_background(page)

# =====================================
# 1. DASHBOARD
# =====================================
if page == "Dashboard":
    st.header("Your Dashboard")
if page == "Home":
    render_home_page(profile)

elif page == "Dashboard":
    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Age", f"{user_age} yrs")
    col2.metric("Weight", f"{profile['weight']} kg")
    col3.metric("Height", f"{profile['height']} cm")
    col4.metric("Goal", profile["goal"])

    st.markdown("<br>", unsafe_allow_html=True)
    dash_left, dash_right = st.columns([1.15, 1], gap="medium")
    with dash_left:
        render_calorie_macro_rings()
    with dash_right:
        render_consistency_heatmap()

    st.divider()
    st.subheader("What would you like to do?")

    left_cards, right_cards = st.columns(2, gap="medium")

    with left_cards:
        with st.expander("Calculate Your Daily Calorie Requirements — The Science", expanded=True):
            st.markdown(
                """
                **What is a Calorie?**  
                A calorie (kcal) is a unit of energy your body uses to fuel everything from breathing to lifting weights.

- **BMR (Basal Metabolic Rate):** The energy your body burns at complete rest just to keep your organs functioning.
- **TDEE (Total Daily Energy Expenditure):** Your BMR plus all daily movement, digestion (Thermic Effect of Food), and workouts.
- **Energy Balance:** Based on the *First Law of Thermodynamics*, eating below your TDEE creates a **caloric deficit** (fat loss), eating above creates a **surplus** (muscle/weight gain), and matching it maintains your weight.
                """
            )

        with st.expander("Record Your Gym Workouts — The Science of Training", expanded=True):
            st.markdown(
                """
                **Why Resistance Training Works:**  
                Lifting weights places **mechanical tension** on your muscles, creating microscopic tears in the muscle fibers. During rest, your body repairs these fibers thicker and stronger—a process called **hypertrophy**.

- **Progressive Overload:** Gradually increasing weight, reps, or sets forces continuous adaptation.
- **Metabolic & Hormonal Boost:** Strength training improves insulin sensitivity, increases bone mineral density, and boosts resting metabolism.
- **Brain Chemistry:** Exercise triggers endorphins, dopamine, and BDNF (Brain-Derived Neurotrophic Factor), reducing stress and sharpening focus.
                """
            )

    with right_cards:
        with st.expander("Track Food & Nutrient Supplements — The Science", expanded=True):
            st.markdown(
                """
                **Macronutrients Fuel the Body:**  
- **Protein (4 kcal/g):** Supplies essential amino acids that trigger *Muscle Protein Synthesis (MPS)* and repair tissue.
- **Carbohydrates (4 kcal/g):** Stored as muscle and liver *glycogen*—your primary fuel for intense workouts and brain function.
- **Fats (9 kcal/g):** Essential for hormone production (including testosterone/estrogen), cell membranes, and absorbing Vitamins A, D, E, and K.

                **The Role of Supplements:**  
                Whole foods come first, while supplements fill specific nutritional gaps:
- **Whey / Plant Protein:** Convenient, fast-absorbing amino acids (rich in *leucine*) to hit daily protein targets.
- **Creatine Monohydrate:** Increases phosphocreatine stores in muscles, helping regenerate **ATP** (cellular energy) for heavier lifts and faster recovery.
- **Micronutrients (Vitamin D3, Omega-3, Magnesium):** Support immunity, joint health, nerve function, and sleep quality.
                """
            )

        with st.expander("Identify Nutrients in Any Food — Why Precision Matters", expanded=True):
            st.markdown(
                """
                **Knowledge Beats Guesswork:**  
                Two meals with the same calories can have completely different effects on your body composition, hunger, and energy levels.

- **Protein Density:** Identifying high-protein foods helps preserve lean muscle while losing fat.
- **Hidden Fats & Sugars:** Spotting calorie-dense ingredients prevents accidental overeating.
- **Fiber & Satiety:** Higher fiber slows digestion, stabilizes blood sugar, and keeps you full longer.
                """
            )

    st.divider()

    # Motivation Section
    st.subheader("Daily Motivation")

    img_col, quote_col = st.columns([1.4, 1], gap="medium")

    with img_col:
        if os.path.exists("quote.jpg"):
            st.image("quote.jpg", use_container_width=True)

    with quote_col:
        st.info("**“Discipline is choosing between what you want now and what you want most.”**")
        st.success("**“You don't have to be extreme, just consistent. Small daily habits compound into massive results.”**")
        st.warning("**“The body achieves what the mind believes. Track it, fuel it, train it.”**")

# =====================================
# 2. CALORIE CALCULATOR
# =====================================
elif page == "Calorie Calculator":
    st.header("Calorie Calculator")
    st.write("Pre-filled with your saved profile details—adjust anytime to recalculate.")

    age = st.number_input("Your Age", min_value=18, max_value=100, value=user_age)
    gender = st.selectbox(
        "Gender",
        ["Male", "Female"],
        index=0 if profile["gender"] == "Male" else 1,
    )
    weight = st.number_input("Weight (kg)", min_value=1.0, max_value=400.0, value=float(profile["weight"]))
    height = st.number_input("Height (cm)", min_value=50.0, max_value=250.0, value=float(profile["height"]))
    activity = st.selectbox(
        "Activity Level",
        ACTIVITY_OPTIONS,
        index=ACTIVITY_OPTIONS.index(profile["activity_level"]),
    )

    if st.button("Calculate Calories"):
        bmr = calculate_bmr(age, gender, weight, height)
        tdee = calculate_tdee(bmr, activity)

        st.success("Calculation Complete!")
        col1, col2 = st.columns(2)
        with col1:
            st.metric("BMR", f"{bmr:.0f} kcal")
        with col2:
            st.metric("Maintenance Calories", f"{tdee:.0f} kcal")

        st.info(f"Your estimated maintenance calories are {tdee:.0f} kcal per day.")
        st.caption("These values are estimates, not medical prescriptions.")

# =====================================
# 3. FOOD TRACKER
# =====================================
elif page == "Food Tracker":
    render_food_tracker()

# =====================================
# 4. WORKOUT TRACKER
# =====================================
elif page == "Workout Tracker":
    render_workout_tracker()

    wt_left, wt_right = st.columns([1.4, 1], gap="medium")
    with wt_left:
        render_plate_calculator()
    with wt_right:
        render_smart_rest_timer()

# =====================================
# 5. NUTRIENT IDENTIFIER
# =====================================
elif page == "Nutrient Identifier":
    render_nutrient_identifier()

# =====================================
# 6. GYM ARCADE
# =====================================
elif page == "Gym Arcade":
    render_gym_arcade()

show_chopping_carrot_animation("Logging Nutrition")

# =====================================
# APPLICATION FOOTER
# =====================================
st.sidebar.divider()
st.sidebar.caption("FitTrack | Fitness & Nutrition Manager")