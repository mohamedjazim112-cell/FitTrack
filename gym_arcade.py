import random
import streamlit as st
import streamlit.components.v1 as components
from database import get_xp_stats


QUIZ_QUESTIONS = [
    ("Which has MORE protein per 100g?", "Chicken Breast (31g)", "Paneer (18g)", 0),
    ("Which has FEWER calories per 100g?", "Boiled Potato (87 kcal)", "White Rice cooked (130 kcal)", 0),
    ("Which has MORE protein per 100g?", "Boiled Eggs (13g)", "Roasted Peanuts (26g)", 1),
    ("Which has FEWER calories per 100g?", "Watermelon (30 kcal)", "Banana (89 kcal)", 0),
    ("Which has MORE fiber per 100g?", "Oats (10.6g)", "White Bread (2.7g)", 0),
    ("Which has MORE protein per 100g?", "Greek Yogurt (10g)", "Regular Curd (3.5g)", 0),
    ("Which has FEWER calories per 100g?", "Air-Popped Popcorn (387 kcal)", "Almonds (579 kcal)", 0),
    ("Which has MORE protein per 100g?", "Soya Chunks dry (52g)", "Whey Scoop 30g (24g)", 0),
]


def render_gym_arcade():
    st.header("🎮 FitTrack Gym Arcade")
    st.caption("Take a quick break, test your nutrition IQ, and battle bosses with your real-life XP.")

    tab1, tab2, tab3, tab4 = st.tabs([
        "🏋️ Bench Press PR",
        "🥗 Catch the Protein",
        "🔥 Calorie Quiz",
        "👾 Gym Boss Fight",
    ])

    # =====================================
    # 1. BENCH PRESS TIMING GAME
    # =====================================
    with tab1:
        st.subheader("🏋️ Bench Press PR Challenge")
        st.write("Press **SPACE** or click **LIFT!** when the white marker hits the **neon green zone**.")

        bench_html = """
        <!DOCTYPE html>
        <html>
        <head>
        <style>
            * { box-sizing: border-box; margin: 0; padding: 0; font-family: 'Segoe UI', sans-serif; }
            body { background: transparent; color: #F8FAFC; display: flex; justify-content: center; }
            .game-box {
                width: 100%; max-width: 520px; background: rgba(15, 23, 42, 0.92);
                border: 1px solid rgba(132, 204, 22, 0.35); border-radius: 16px;
                padding: 20px; text-align: center;
            }
            .stats { display: flex; justify-content: space-between; margin-bottom: 14px; font-weight: 700; font-size: 15px; }
            .weight { color: #A3E635; font-size: 26px; font-weight: 800; margin: 6px 0; }
            .status { height: 24px; font-size: 14px; color: #94A3B8; margin-bottom: 14px; }
            .stage { height: 110px; display: flex; align-items: center; justify-content: center; }
            .bar-wrap {
                position: relative; width: 100%; height: 32px; background: #1E293B;
                border-radius: 10px; overflow: hidden; border: 1px solid #334155; margin: 14px 0;
            }
            .zone {
                position: absolute; top: 0; height: 100%; background: rgba(132, 204, 22, 0.45);
                border-left: 2px solid #A3E635; border-right: 2px solid #A3E635;
            }
            .cursor {
                position: absolute; top: 0; width: 8px; height: 100%;
                background: #F8FAFC; border-radius: 4px; box-shadow: 0 0 10px #FFFFFF;
            }
            button {
                width: 100%; padding: 12px; font-size: 16px; font-weight: 800; border: none;
                border-radius: 10px; cursor: pointer; background: linear-gradient(90deg, #84CC16, #65A30D);
                color: #0B1120; letter-spacing: 1px; transition: transform 0.1s;
            }
            button:active { transform: scale(0.98); }
        </style>
        </head>
        <body>
            <div class="game-box">
                <div class="stats">
                    <span>🔥 Streak: <span id="streak">0</span></span>
                    <span>🏆 Best PR: <span id="pr">60</span> kg</span>
                </div>
                <div class="weight"><span id="weight">60</span> kg</div>
                <div class="status" id="status">Hit the green zone to lock out the rep!</div>

                <div class="stage">
                    <svg width="160" height="100" viewBox="0 0 160 100">
                        <rect x="28" y="76" width="104" height="8" rx="4" fill="#475569"/>
                        <circle cx="46" cy="64" r="8" fill="#E2E8F0"/>
                        <rect x="56" y="63" width="48" height="10" rx="5" fill="#94A3B8"/>
                        <g id="barbell" style="transition: transform 0.25s ease;">
                            <line x1="68" y1="65" x2="68" y2="42" stroke="#E2E8F0" stroke-width="5" stroke-linecap="round"/>
                            <line x1="90" y1="65" x2="90" y2="42" stroke="#E2E8F0" stroke-width="5" stroke-linecap="round"/>
                            <line x1="22" y1="40" x2="138" y2="40" stroke="#CBD5E1" stroke-width="4" stroke-linecap="round"/>
                            <rect x="30" y="26" width="9" height="28" rx="3" fill="#84CC16"/>
                            <rect x="121" y="26" width="9" height="28" rx="3" fill="#84CC16"/>
                        </g>
                    </svg>
                </div>

                <div class="bar-wrap">
                    <div class="zone" id="zone"></div>
                    <div class="cursor" id="cursor"></div>
                </div>
                <button id="liftBtn">💪 LIFT! (SPACE)</button>
            </div>

            <script>
                let weight = 60, pr = 60, streak = 0;
                let pos = 0, dir = 1, speed = 1.6;
                let zoneStart = 38, zoneWidth = 24;

                const cursor = document.getElementById("cursor");
                const zone = document.getElementById("zone");
                const statusEl = document.getElementById("status");
                const barbell = document.getElementById("barbell");

                function updateZone() {
                    zone.style.left = zoneStart + "%";
                    zone.style.width = zoneWidth + "%";
                }
                updateZone();

                function loop() {
                    pos += dir * speed;
                    if (pos >= 98) { pos = 98; dir = -1; }
                    if (pos <= 0)  { pos = 0;  dir = 1; }
                    cursor.style.left = pos + "%";
                    requestAnimationFrame(loop);
                }
                requestAnimationFrame(loop);

                function attemptLift() {
                    if (pos >= zoneStart && pos <= zoneStart + zoneWidth) {
                        streak++;
                        weight += 10;
                        if (weight > pr) pr = weight;
                        speed = Math.min(4.8, speed + 0.25);
                        zoneWidth = Math.max(10, zoneWidth - 1.2);
                        zoneStart = 15 + Math.random() * (70 - zoneWidth);
                        barbell.style.transform = "translateY(-18px)";
                        setTimeout(() => barbell.style.transform = "translateY(0px)", 260);
                        statusEl.style.color = "#A3E635";
                        statusEl.textContent = "CLEAN REP! Adding +10 kg!";
                    } else {
                        streak = 0;
                        weight = 60;
                        speed = 1.6;
                        zoneWidth = 24;
                        zoneStart = 38;
                        barbell.style.transform = "translateY(10px)";
                        setTimeout(() => barbell.style.transform = "translateY(0px)", 300);
                        statusEl.style.color = "#F87171";
                        statusEl.textContent = "Missed! Resetting back to 60 kg.";
                    }
                    document.getElementById("weight").textContent = weight;
                    document.getElementById("pr").textContent = pr;
                    document.getElementById("streak").textContent = streak;
                    updateZone();
                }

                document.getElementById("liftBtn").addEventListener("click", attemptLift);
                document.addEventListener("keydown", (e) => {
                    if (e.code === "Space") { e.preventDefault(); attemptLift(); }
                });
            </script>
        </body>
        </html>
        """
        components.html(bench_html, height=370, scrolling=False)

    # =====================================
    # 2. CATCH THE PROTEIN, DODGE THE JUNK
    # =====================================
    with tab2:
        st.subheader("🥗 Catch the Protein, Dodge the Junk")
        st.write("Move your mouse (or use **Left / Right Arrow keys**) to catch healthy foods (`🍗 🥚 🥦`) and dodge junk (`🍩 🍔 🥤`).")

        catch_html = """
        <!DOCTYPE html>
        <html>
        <head>
        <style>
            * { box-sizing: border-box; margin: 0; padding: 0; font-family: 'Segoe UI', sans-serif; }
            body { background: transparent; color: #F8FAFC; display: flex; flex-direction: column; align-items: center; }
            .hud {
                width: 480px; max-width: 100%; display: flex; justify-content: space-between;
                margin-bottom: 8px; font-weight: 700; font-size: 15px;
            }
            canvas {
                background: rgba(15, 23, 42, 0.94); border: 1px solid rgba(132, 204, 22, 0.4);
                border-radius: 14px; display: block; max-width: 100%; cursor: none;
            }
            button {
                margin-top: 10px; padding: 8px 22px; border: none; border-radius: 8px;
                background: #84CC16; color: #0B1120; font-weight: 800; cursor: pointer;
            }
        </style>
        </head>
        <body>
            <div class="hud">
                <span>💪 Protein Score: <span id="score" style="color:#A3E635;">0</span></span>
                <span>❤️ Lives: <span id="lives">3</span></span>
            </div>
            <canvas id="game" width="480" height="320"></canvas>
            <button id="restartBtn" style="display:none;">🔄 Play Again</button>

            <script>
                const canvas = document.getElementById("game");
                const ctx = canvas.getContext("2d");
                const goodFoods = ["🍗", "🥚", "🥦", "🥛", "🐟"];
                const junkFoods = ["🍩", "🍔", "🥤", "🍕"];

                let player = { x: 210, y: 275, w: 60, h: 24 };
                let items = [], score = 0, lives = 3, gameOver = false, frame = 0;
                let keys = {};

                document.addEventListener("keydown", e => keys[e.key] = true);
                document.addEventListener("keyup", e => keys[e.key] = false);
                canvas.addEventListener("mousemove", e => {
                    const rect = canvas.getBoundingClientRect();
                    player.x = (e.clientX - rect.left) - player.w / 2;
                });

                function resetGame() {
                    items = []; score = 0; lives = 3; gameOver = false; frame = 0;
                    document.getElementById("score").textContent = 0;
                    document.getElementById("lives").textContent = 3;
                    document.getElementById("restartBtn").style.display = "none";
                }
                document.getElementById("restartBtn").addEventListener("click", resetGame);

                function loop() {
                    ctx.clearRect(0, 0, canvas.width, canvas.height);

                    if (!gameOver) {
                        if (keys["ArrowLeft"] || keys["a"]) player.x -= 6;
                        if (keys["ArrowRight"] || keys["d"]) player.x += 6;
                        player.x = Math.max(0, Math.min(canvas.width - player.w, player.x));

                        frame++;
                        if (frame % 32 === 0) {
                            const isGood = Math.random() > 0.35;
                            const pool = isGood ? goodFoods : junkFoods;
                            items.push({
                                x: 20 + Math.random() * (canvas.width - 40),
                                y: -20,
                                speed: 2.5 + Math.random() * 2 + (score / 150),
                                good: isGood,
                                icon: pool[Math.floor(Math.random() * pool.length)]
                            });
                        }

                        // Draw shaker basket
                        ctx.fillStyle = "#84CC16";
                        ctx.beginPath();
                        ctx.roundRect(player.x, player.y, player.w, player.h, 8);
                        ctx.fill();
                        ctx.fillStyle = "#0B1120";
                        ctx.font = "bold 12px Segoe UI";
                        ctx.fillText("SHAKER", player.x + 7, player.y + 16);

                        // Update & draw falling items
                        ctx.font = "24px Segoe UI";
                        for (let i = items.length - 1; i >= 0; i--) {
                            const it = items[i];
                            it.y += it.speed;
                            ctx.fillText(it.icon, it.x - 12, it.y);

                            const hit = it.y >= player.y && it.y <= player.y + player.h + 10 &&
                                        it.x >= player.x - 8 && it.x <= player.x + player.w + 8;

                            if (hit) {
                                if (it.good) {
                                    score += 10;
                                    document.getElementById("score").textContent = score;
                                } else {
                                    lives--;
                                    document.getElementById("lives").textContent = lives;
                                    if (lives <= 0) {
                                        gameOver = true;
                                        document.getElementById("restartBtn").style.display = "inline-block";
                                    }
                                }
                                items.splice(i, 1);
                            } else if (it.y > canvas.height + 20) {
                                items.splice(i, 1);
                            }
                        }
                    } else {
                        ctx.fillStyle = "#F8FAFC";
                        ctx.font = "bold 28px Segoe UI";
                        ctx.textAlign = "center";
                        ctx.fillText("GAME OVER!", canvas.width / 2, 145);
                        ctx.fillStyle = "#A3E635";
                        ctx.font = "bold 18px Segoe UI";
                        ctx.fillText("Final Protein Score: " + score, canvas.width / 2, 180);
                        ctx.textAlign = "left";
                    }
                    requestAnimationFrame(loop);
                }
                requestAnimationFrame(loop);
            </script>
        </body>
        </html>
        """
        components.html(catch_html, height=400, scrolling=False)

    # =====================================
    # 3. GUESS THE CALORIES / MACRO QUIZ
    # =====================================
    with tab3:
        st.subheader("🔥 Nutrition IQ Quiz")

        if "quiz_idx" not in st.session_state:
            st.session_state["quiz_idx"] = random.randrange(len(QUIZ_QUESTIONS))
            st.session_state["quiz_score"] = 0
            st.session_state["quiz_streak"] = 0

        q_text, opt_a, opt_b, correct_idx = QUIZ_QUESTIONS[st.session_state["quiz_idx"]]
        label_a = opt_a.split(" (")[0]
        label_b = opt_b.split(" (")[0]

        c1, c2 = st.columns(2)
        c1.metric("Quiz Score", st.session_state["quiz_score"])
        c2.metric("🔥 Current Streak", st.session_state["quiz_streak"])

        st.markdown(f"### {q_text}")

        b1, b2 = st.columns(2)
        picked = None
        if b1.button(f"🅰️ {label_a}", use_container_width=True, key="quiz_a"):
            picked = 0
        if b2.button(f"🅱️ {label_b}", use_container_width=True, key="quiz_b"):
            picked = 1

        if picked is not None:
            if picked == correct_idx:
                st.session_state["quiz_score"] += 10
                st.session_state["quiz_streak"] += 1
                st.success(f"✅ Correct! **{opt_a}** vs **{opt_b}**")
            else:
                st.session_state["quiz_streak"] = 0
                st.error(f"❌ Not quite! **{opt_a}** vs **{opt_b}**")

            st.session_state["quiz_idx"] = random.randrange(len(QUIZ_QUESTIONS))
            st.button("Next Question →", key="quiz_next")

    # =====================================
    # 4. REAL-LIFE GYM BOSS FIGHT
    # =====================================
    with tab4:
        st.subheader("👾 Real-Life Gym Boss Fight")
        st.write("Every real workout (**50 DMG**) and meal (**20 DMG**) you log in FitTrack damages the current boss!")

        xp = get_xp_stats()
        total_dmg = xp["total_xp"]

        bosses = [
            ("🛋️ The Couch Potato King", 500),
            ("🍩 The Midnight Sugar Demon", 1500),
            ("🦵 The Skip-Leg-Day Dragon", 3500),
            ("👑 Titan of Consistency", 7000),
        ]

        active_boss = bosses[-1]
        for name, max_hp in bosses:
            if total_dmg < max_hp:
                active_boss = (name, max_hp)
                break

        boss_name, boss_max_hp = active_boss
        remaining_hp = max(0, boss_max_hp - total_dmg)
        hp_ratio = remaining_hp / boss_max_hp

        st.markdown(f"## {boss_name}")
        st.progress(hp_ratio)

        col1, col2, col3 = st.columns(3)
        col1.metric("Boss HP Remaining", f"{remaining_hp} / {boss_max_hp}")
        col2.metric("Your Total Damage (XP)", f"{total_dmg} DMG")
        col3.metric("Status", "🏆 DEFEATED!" if remaining_hp == 0 else "⚔️ In Battle")

        if remaining_hp > 0:
            st.info(f"Log **{remaining_hp // 50 + 1} more workouts** (or meals) to defeat {boss_name}!")
        else:
            st.balloons()
            st.success("You defeated every boss in FitTrack! Absolute Beast Mode.")