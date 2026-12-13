import streamlit as st


def _go_to(page_name: str):
    st.session_state["current_page"] = page_name
    st.rerun()


def render_home_page(profile: dict):
    st.markdown(
        """
        <style>
        .home-hero {
            background: linear-gradient(135deg, rgba(14, 14, 18, 0.88) 0%, rgba(24, 20, 12, 0.82) 100%);
            border: 1px solid rgba(212, 175, 55, 0.32);
            border-top: 1px solid rgba(243, 229, 171, 0.5);
            border-radius: 20px;
            padding: 32px 30px;
            margin-bottom: 24px;
            backdrop-filter: blur(18px);
            box-shadow: 0 20px 45px rgba(0, 0, 0, 0.5);
        }
        .home-badge {
            display: inline-block;
            font-size: 11px;
            font-weight: 700;
            letter-spacing: 0.18em;
            text-transform: uppercase;
            color: #F3E5AB;
            background: rgba(212, 175, 55, 0.14);
            border: 1px solid rgba(212, 175, 55, 0.35);
            padding: 5px 14px;
            border-radius: 999px;
            margin-bottom: 14px;
        }
        .home-title {
            font-family: 'Outfit', sans-serif;
            font-size: 2.3rem;
            font-weight: 800;
            line-height: 1.15;
            margin: 0 0 10px 0;
            background: linear-gradient(135deg, #FFFFFF 30%, #F3E5AB 80%, #D4AF37 100%);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
        }
        .home-sub {
            color: #A1A1AA;
            font-size: 1rem;
            line-height: 1.6;
            max-width: 760px;
            margin: 0;
        }
        .pillar-card {
            background: rgba(14, 14, 18, 0.82);
            border: 1px solid rgba(255, 255, 255, 0.08);
            border-top: 2px solid #D4AF37;
            border-radius: 16px;
            padding: 22px 22px 18px 22px;
            margin-bottom: 18px;
            backdrop-filter: blur(14px);
            box-shadow: 0 12px 30px rgba(0, 0, 0, 0.38);
            height: 100%;
        }
        .pillar-tag {
            font-size: 11px;
            font-weight: 700;
            letter-spacing: 0.15em;
            text-transform: uppercase;
            color: #D4AF37;
            margin-bottom: 6px;
        }
        .pillar-heading {
            font-family: 'Outfit', sans-serif;
            font-size: 1.35rem;
            font-weight: 700;
            color: #FFFFFF;
            margin: 0 0 10px 0;
        }
        .pillar-text {
            color: #D4D4D8;
            font-size: 0.93rem;
            line-height: 1.65;
            margin-bottom: 12px;
        }
        .pillar-list {
            margin: 0;
            padding-left: 18px;
            color: #A1A1AA;
            font-size: 0.9rem;
            line-height: 1.7;
        }
        .pillar-list li strong {
            color: #F3E5AB;
        }
        .synergy-box {
            background: rgba(14, 14, 18, 0.85);
            border: 1px solid rgba(212, 175, 55, 0.25);
            border-radius: 16px;
            padding: 20px 24px;
            margin-top: 8px;
        }
        </style>
        """,
        unsafe_allow_html=True,
    )

    # 1. Hero Banner
    st.markdown(
        f"""
        <div class="home-hero">
            <div class="home-badge">FITTRACK KNOWLEDGE HUB</div>
            <h1 class="home-title">Welcome, {profile['name']}. Master the Science of Your Body.</h1>
            <p class="home-sub">
                Real fitness results come from understanding three core pillars: <strong>Calories</strong> (energy),
                <strong>Nutrients</strong> (building blocks), and <strong>Workouts</strong> (the stimulus for growth).
                Everything in FitTrack is built around helping you control these three variables effortlessly.
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # 2. The Three Core Pillars
    col1, col2, col3 = st.columns(3, gap="medium")

    with col1:
        st.markdown(
            """
            <div class="pillar-card">
                <div class="pillar-tag">PILLAR 01 &bull; ENERGY</div>
                <div class="pillar-heading">What is a Calorie?</div>
                <p class="pillar-text">
                    A <strong>calorie (kcal)</strong> is simply a unit of energy your body burns to stay alive,
                    think, digest food, and move weights. Managing calories controls your body weight.
                </p>
                <ul class="pillar-list">
                    <li><strong>BMR (Basal Metabolic Rate):</strong> Energy burned at complete rest just to run your organs.</li>
                    <li><strong>TDEE (Daily Burn):</strong> Your BMR plus daily steps, work, and gym sessions.</li>
                    <li><strong>Caloric Deficit:</strong> Eating below TDEE forces your body to burn stored fat.</li>
                    <li><strong>Caloric Surplus:</strong> Eating above TDEE supplies extra fuel to build muscle.</li>
                </ul>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with col2:
        st.markdown(
            """
            <div class="pillar-card">
                <div class="pillar-tag">PILLAR 02 &bull; FUEL &amp; REPAIR</div>
                <div class="pillar-heading">What are Nutrients?</div>
                <p class="pillar-text">
                    While calories decide <em>how much</em> you weigh, <strong>nutrients</strong> decide
                    <em>how you look, feel, and perform</em>. They split into Macronutrients and Micronutrients.
                </p>
                <ul class="pillar-list">
                    <li><strong>Protein (4 kcal/g):</strong> Repairs muscle fibers and keeps you full longer.</li>
                    <li><strong>Carbs (4 kcal/g):</strong> Stored as glycogen—your main fuel for heavy lifts and brain focus.</li>
                    <li><strong>Healthy Fats (9 kcal/g):</strong> Essential for hormone production, joints, and vitamin absorption.</li>
                    <li><strong>Micronutrients &amp; Water:</strong> Vitamins, minerals, and hydration keep immunity, nerves, and recovery sharp.</li>
                </ul>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with col3:
        st.markdown(
            """
            <div class="pillar-card">
                <div class="pillar-tag">PILLAR 03 &bull; STIMULUS</div>
                <div class="pillar-heading">What is a Workout?</div>
                <p class="pillar-text">
                    A <strong>workout</strong> is controlled physical stress that signals your body to adapt,
                    get stronger, and improve heart health. Strength training reshapes your body; cardio builds stamina.
                </p>
                <ul class="pillar-list">
                    <li><strong>Hypertrophy:</strong> Lifting creates tiny muscle fiber tears that heal thicker and stronger during sleep.</li>
                    <li><strong>Progressive Overload:</strong> Slowly adding weight, reps, or sets forces steady gains.</li>
                    <li><strong>Metabolic Boost:</strong> More lean muscle raises your daily calorie burn even at rest.</li>
                    <li><strong>Mental Edge:</strong> Releases endorphins and dopamine—lowering stress and sharpening mood.</li>
                </ul>
            </div>
            """,
            unsafe_allow_html=True,
        )

    st.markdown("<div style='height: 10px;'></div>", unsafe_allow_html=True)

    # 3. How They Help You Together
    st.markdown(
        """
        <div class="synergy-box">
            <div class="pillar-tag">HOW IT ALL WORKS TOGETHER</div>
            <div class="pillar-heading" style="font-size: 1.2rem; margin-bottom: 8px;">
                Why Tracking Beats Guessing
            </div>
            <p class="pillar-text" style="margin-bottom: 0;">
                Training hard without enough <strong>protein</strong> stalls muscle recovery. Eating clean without knowing
                your <strong>calories</strong> can stall fat loss or weight gain. When you combine all three—hitting your
                daily calorie target, fueling with balanced nutrients, and logging progressive workouts—your results become
                predictable, measurable, and sustainable.
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown("<div style='height: 18px;'></div>", unsafe_allow_html=True)

    # 4. Quick-Start Action Buttons
    st.subheader("Start Using Your Tools")
    b1, b2, b3, b4 = st.columns(4)
    with b1:
        if st.button("Open Dashboard ->", use_container_width=True):
            _go_to("Dashboard")
    with b2:
        if st.button("Calculate Calories ->", use_container_width=True):
            _go_to("Calorie Calculator")
    with b3:
        if st.button("Log Today's Food ->", use_container_width=True):
            _go_to("Food Tracker")
    with b4:
        if st.button("Log a Workout ->", use_container_width=True):
            _go_to("Workout Tracker")