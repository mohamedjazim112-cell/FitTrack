import streamlit as st
import streamlit.components.v1 as components


def render_calorie_macro_rings(
    consumed_kcal=1840,
    target_kcal=2400,
    protein=148,
    target_p=180,
    carbs=215,
    target_c=260,
    fat=58,
    target_f=70,
):
    kcal_pct = min(100, int((consumed_kcal / max(1, target_kcal)) * 100))
    p_pct = min(100, int((protein / max(1, target_p)) * 100))
    c_pct = min(100, int((carbs / max(1, target_c)) * 100))
    f_pct = min(100, int((fat / max(1, target_f)) * 100))

    # SVG stroke-dasharray calculations (2 * pi * r)
    r1, r2, r3 = 54, 42, 30
    c1, c2, c3 = 2 * 3.1416 * r1, 2 * 3.1416 * r2, 2 * 3.1416 * r3
    o1 = c1 * (1 - kcal_pct / 100)
    o2 = c2 * (1 - p_pct / 100)
    o3 = c3 * (1 - c_pct / 100)

    st.markdown(
        f"""
        <div style="background: rgba(14,14,18,0.82); border: 1px solid rgba(212,175,55,0.22);
                    border-radius: 16px; padding: 20px 24px; backdrop-filter: blur(16px);
                    box-shadow: 0 10px 28px rgba(0,0,0,0.45);">
            <div style="font-size: 11px; letter-spacing: 0.14em; text-transform: uppercase;
                        color: #A1A1AA; font-weight: 700; margin-bottom: 14px;">
                CALORIE &amp; MACRO PROGRESS
            </div>
            <div style="display: flex; align-items: center; gap: 24px; flex-wrap: wrap;">
                <svg width="136" height="136" viewBox="0 0 136 136">
                    <circle cx="68" cy="68" r="{r1}" fill="none" stroke="rgba(255,255,255,0.07)" stroke-width="8"/>
                    <circle cx="68" cy="68" r="{r2}" fill="none" stroke="rgba(255,255,255,0.07)" stroke-width="8"/>
                    <circle cx="68" cy="68" r="{r3}" fill="none" stroke="rgba(255,255,255,0.07)" stroke-width="8"/>
                    <circle cx="68" cy="68" r="{r1}" fill="none" stroke="#D4AF37" stroke-width="8"
                            stroke-linecap="round" stroke-dasharray="{c1:.1f}" stroke-dashoffset="{o1:.1f}"
                            transform="rotate(-90 68 68)"/>
                    <circle cx="68" cy="68" r="{r2}" fill="none" stroke="#F3E5AB" stroke-width="8"
                            stroke-linecap="round" stroke-dasharray="{c2:.1f}" stroke-dashoffset="{o2:.1f}"
                            transform="rotate(-90 68 68)"/>
                    <circle cx="68" cy="68" r="{r3}" fill="none" stroke="#9A7519" stroke-width="8"
                            stroke-linecap="round" stroke-dasharray="{c3:.1f}" stroke-dashoffset="{o3:.1f}"
                            transform="rotate(-90 68 68)"/>
                </svg>
                <div style="flex: 1; min-width: 180px;">
                    <div style="font-family: 'Outfit', sans-serif; font-size: 26px; font-weight: 800; color: #FFFFFF;">
                        {consumed_kcal:,} <span style="font-size: 15px; color: #A1A1AA; font-weight: 500;">/ {target_kcal:,} kcal</span>
                    </div>
                    <div style="font-size: 12px; color: #D4AF37; margin-bottom: 14px; font-weight: 600;">
                        {kcal_pct}% of daily target
                    </div>
                    <div style="margin-bottom: 8px;">
                        <div style="display:flex; justify-content:space-between; font-size:12px; color:#E4E4E7;">
                            <span>Protein</span><span><b>{protein}g</b> / {target_p}g</span>
                        </div>
                        <div style="height:6px; background:rgba(255,255,255,0.08); border-radius:99px; margin-top:4px;">
                            <div style="width:{p_pct}%; height:100%; background:linear-gradient(90deg,#AA8220,#F3E5AB); border-radius:99px;"></div>
                        </div>
                    </div>
                    <div style="margin-bottom: 8px;">
                        <div style="display:flex; justify-content:space-between; font-size:12px; color:#E4E4E7;">
                            <span>Carbs</span><span><b>{carbs}g</b> / {target_c}g</span>
                        </div>
                        <div style="height:6px; background:rgba(255,255,255,0.08); border-radius:99px; margin-top:4px;">
                            <div style="width:{c_pct}%; height:100%; background:linear-gradient(90deg,#9A7519,#D4AF37); border-radius:99px;"></div>
                        </div>
                    </div>
                    <div>
                        <div style="display:flex; justify-content:space-between; font-size:12px; color:#E4E4E7;">
                            <span>Fat</span><span><b>{fat}g</b> / {target_f}g</span>
                        </div>
                        <div style="height:6px; background:rgba(255,255,255,0.08); border-radius:99px; margin-top:4px;">
                            <div style="width:{f_pct}%; height:100%; background:#A1A1AA; border-radius:99px;"></div>
                        </div>
                    </div>
                </div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_consistency_heatmap(levels=None):
    # 28-day intensity grid (0 = rest, 1 = light, 2 = solid, 3 = peak)
    if levels is None:
        levels = [
            2, 1, 2, 1, 3, 2, 1,
            3, 3, 2, 3, 2, 1, 0,
            1, 2, 3, 1, 2, 2, 1,
            0, 1, 2, 2, 3, 2, 1,
        ]

    colors = {
        0: "rgba(255, 255, 255, 0.05)",
        1: "rgba(212, 175, 55, 0.25)",
        2: "rgba(212, 175, 55, 0.58)",
        3: "linear-gradient(135deg, #F3E5AB, #D4AF37)",
    }

    days_header = "".join(
        f'<div style="text-align:center; font-size:11px; color:#71717A; font-weight:600;">{d}</div>'
        for d in ["M", "T", "W", "T", "F", "S", "S"]
    )
    cells = "".join(
        f'<div style="height:26px; border-radius:6px; background:{colors.get(lvl, colors[0])}; '
        f'border:1px solid rgba(212,175,55,{0.45 if lvl >= 2 else 0.1});"></div>'
        for lvl in levels
    )

    st.markdown(
        f"""
        <div style="background: rgba(14,14,18,0.82); border: 1px solid rgba(212,175,55,0.22);
                    border-radius: 16px; padding: 20px 24px; backdrop-filter: blur(16px);
                    box-shadow: 0 10px 28px rgba(0,0,0,0.45); height: 100%;">
            <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:14px;">
                <div style="font-size: 11px; letter-spacing: 0.14em; text-transform: uppercase;
                            color: #A1A1AA; font-weight: 700;">CONSISTENCY HEATMAP</div>
                <div style="font-size: 11px; color: #F3E5AB; background: rgba(212,175,55,0.14);
                            border: 1px solid rgba(212,175,55,0.35); padding: 3px 10px;
                            border-radius: 99px; font-weight: 600;">28-DAY TRACKER</div>
            </div>
            <div style="display:grid; grid-template-columns: repeat(7, 1fr); gap: 8px; margin-bottom: 8px;">
                {days_header}
            </div>
            <div style="display:grid; grid-template-columns: repeat(7, 1fr); gap: 8px;">
                {cells}
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_smart_rest_timer():
    timer_html = """
    <div style="background: rgba(14,14,18,0.92); border: 1px solid rgba(212,175,55,0.28);
                border-radius: 16px; padding: 18px; font-family: 'Inter', sans-serif; color: #FAFAFA;
                text-align: center;">
        <div style="font-size: 11px; letter-spacing: 0.16em; text-transform: uppercase;
                    color: #A1A1AA; font-weight: 700; margin-bottom: 12px;">SMART REST TIMER</div>
        <div style="position: relative; width: 150px; height: 150px; margin: 0 auto 14px auto;">
            <svg width="150" height="150" viewBox="0 0 150 150">
                <circle cx="75" cy="75" r="64" fill="none" stroke="rgba(255,255,255,0.08)" stroke-width="8"/>
                <circle id="ring" cx="75" cy="75" r="64" fill="none" stroke="#D4AF37" stroke-width="8"
                        stroke-linecap="round" stroke-dasharray="402.1" stroke-dashoffset="0"
                        transform="rotate(-90 75 75)" style="transition: stroke-dashoffset 0.3s linear;"/>
            </svg>
            <div style="position:absolute; inset:0; display:flex; flex-direction:column;
                        align-items:center; justify-content:center;">
                <div id="timeDisplay" style="font-size: 30px; font-weight: 800; color: #FFFFFF;">01:30</div>
                <div id="statusText" style="font-size: 10px; letter-spacing: 0.12em; color: #D4AF37; margin-top: 2px;">READY</div>
            </div>
        </div>
        <div style="display:flex; justify-content:center; gap:6px; margin-bottom:10px;">
            <button onclick="setPreset(60)" class="t-btn">60s</button>
            <button onclick="setPreset(90)" class="t-btn">90s</button>
            <button onclick="setPreset(120)" class="t-btn">120s</button>
        </div>
        <div style="display:flex; justify-content:center; gap:8px;">
            <button onclick="adjust(-10)" class="t-btn">-10s</button>
            <button id="toggleBtn" onclick="toggleTimer()" class="t-btn-gold">Start</button>
            <button onclick="adjust(10)" class="t-btn">+10s</button>
            <button onclick="resetTimer()" class="t-btn">Reset</button>
        </div>
    </div>
    <style>
        .t-btn {
            background: rgba(255,255,255,0.06); border: 1px solid rgba(255,255,255,0.12);
            color: #E4E4E7; border-radius: 8px; padding: 6px 12px; font-size: 12px;
            font-weight: 600; cursor: pointer;
        }
        .t-btn:hover { border-color: #D4AF37; color: #F3E5AB; }
        .t-btn-gold {
            background: linear-gradient(135deg, #E5C158, #D4AF37); border: none;
            color: #09090B; border-radius: 8px; padding: 6px 18px; font-size: 12px;
            font-weight: 800; cursor: pointer;
        }
    </style>
    <script>
        let total = 90, remaining = 90, running = false, interval = null;
        const C = 402.1;
        function updateUI() {
            const m = String(Math.floor(remaining / 60)).padStart(2, '0');
            const s = String(remaining % 60).padStart(2, '0');
            document.getElementById('timeDisplay').textContent = m + ':' + s;
            const offset = C * (1 - (remaining / Math.max(1, total)));
            document.getElementById('ring').style.strokeDashoffset = offset;
            document.getElementById('statusText').textContent = remaining === 0 ? 'GO LIFT' : (running ? 'RESTING' : 'PAUSED');
        }
        function toggleTimer() {
            if (running) {
                clearInterval(interval); running = false;
                document.getElementById('toggleBtn').textContent = 'Start';
            } else {
                if (remaining === 0) remaining = total;
                running = true;
                document.getElementById('toggleBtn').textContent = 'Pause';
                interval = setInterval(() => {
                    if (remaining > 0) { remaining--; updateUI(); }
                    else { clearInterval(interval); running = false; document.getElementById('toggleBtn').textContent = 'Start'; updateUI(); }
                }, 1000);
            }
            updateUI();
        }
        function setPreset(sec) { clearInterval(interval); running = false; total = sec; remaining = sec; document.getElementById('toggleBtn').textContent = 'Start'; updateUI(); }
        function adjust(delta) { remaining = Math.max(0, remaining + delta); if (remaining > total) total = remaining; updateUI(); }
        function resetTimer() { setPreset(total); }
        updateUI();
    </script>
    """
    components.html(timer_html, height=285)


def render_plate_calculator():
    st.markdown(
        '<div style="font-size:11px; letter-spacing:0.14em; text-transform:uppercase; '
        'color:#D4AF37; font-weight:700; margin-bottom:6px;">BARBELL PLATE CALCULATOR</div>',
        unsafe_allow_html=True,
    )
    c1, c2 = st.columns([2, 1])
    with c1:
        target = st.number_input("Target Weight (kg)", min_value=20.0, max_value=400.0, value=100.0, step=2.5)
    with c2:
        bar = st.selectbox("Bar Weight (kg)", [20.0, 15.0, 10.0], index=0)

    per_side = max(0.0, (target - bar) / 2.0)
    available = [25.0, 20.0, 15.0, 10.0, 5.0, 2.5, 1.25]
    plates = []
    rem = per_side
    for p in available:
        while rem >= p - 1e-6:
            plates.append(p)
            rem = round(rem - p, 2)

    plate_heights = {25.0: 76, 20.0: 72, 15.0: 62, 10.0: 52, 5.0: 42, 2.5: 34, 1.25: 28}
    plate_colors = {25.0: "#D4AF37", 20.0: "#E5C158", 15.0: "#C59B27", 10.0: "#A67C00", 5.0: "#71717A", 2.5: "#52525B", 1.25: "#3F3F46"}

    left_svg, right_svg = "", ""
    x_l, x_r = 128, 272
    for p in plates:
        h = plate_heights[p]
        y = 55 - h / 2
        col = plate_colors[p]
        x_l -= 14
        left_svg += f'<rect x="{x_l}" y="{y}" width="11" height="{h}" rx="3" fill="{col}" stroke="#09090B" stroke-width="1"/>'
        right_svg += f'<rect x="{x_r}" y="{y}" width="11" height="{h}" rx="3" fill="{col}" stroke="#09090B" stroke-width="1"/>'
        x_r += 14

    summary = " + ".join(f"{int(p) if p.is_integer() else p}kg" for p in plates) if plates else "Empty Bar"

    st.markdown(
        f"""
        <div style="background: rgba(14,14,18,0.82); border: 1px solid rgba(212,175,55,0.22);
                    border-radius: 16px; padding: 16px; text-align: center; margin-top: 8px;">
            <svg width="100%" height="110" viewBox="0 0 400 110">
                <rect x="20" y="51" width="360" height="8" rx="4" fill="#94A3B8"/>
                <rect x="128" y="47" width="8" height="16" rx="2" fill="#CBD5E1"/>
                <rect x="264" y="47" width="8" height="16" rx="2" fill="#CBD5E1"/>
                {left_svg}
                {right_svg}
            </svg>
            <div style="font-size: 13px; color: #F3E5AB; font-weight: 700; margin-top: 4px;">
                Per Side: {summary}
            </div>
            <div style="font-size: 11px; color: #A1A1AA; margin-top: 2px;">
                Bar: {int(bar)}kg | Total Loaded: {bar + sum(plates) * 2:.1f}kg
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )