import streamlit as st

def show_deadlift_animation(label="Lifting Heavy..."):
    st.markdown(f"""
    <style>
    @keyframes dl-bar {{
        0%, 100% {{ transform: translateY(22px); }}
        50% {{ transform: translateY(0px); }}
    }}
    @keyframes dl-torso {{
        0%, 100% {{ transform: rotate(28deg); }}
        50% {{ transform: rotate(0deg); }}
    }}
    .anim-box {{
        display: flex; flex-direction: column; align-items: center;
        justify-content: center; padding: 12px;
    }}
    .anim-label {{
        color: #94a3b8; font-size: 13px; letter-spacing: 1px;
        text-transform: uppercase; margin-top: 6px; font-weight: 600;
    }}
    .dl-bar-group {{ animation: dl-bar 1.8s ease-in-out infinite; }}
    .dl-torso-group {{
        transform-origin: 60px 68px;
        animation: dl-torso 1.8s ease-in-out infinite;
    }}
    </style>
    <div class="anim-box">
      <svg width="120" height="100" viewBox="0 0 120 100" fill="none">
        <!-- Floor -->
        <line x1="10" y1="92" x2="110" y2="92" stroke="#334155" stroke-width="2" stroke-linecap="round"/>
        <!-- Legs -->
        <line x1="52" y1="68" x2="46" y2="90" stroke="#e2e8f0" stroke-width="4" stroke-linecap="round"/>
        <line x1="68" y1="68" x2="74" y2="90" stroke="#e2e8f0" stroke-width="4" stroke-linecap="round"/>
        <!-- Torso + Head -->
        <g class="dl-torso-group">
          <line x1="60" y1="68" x2="60" y2="38" stroke="#e2e8f0" stroke-width="5" stroke-linecap="round"/>
          <circle cx="60" cy="27" r="7" fill="#38bdf8"/>
        </g>
        <!-- Barbell -->
        <g class="dl-bar-group">
          <line x1="20" y1="62" x2="100" y2="62" stroke="#f8fafc" stroke-width="3" stroke-linecap="round"/>
          <rect x="16" y="49" width="7" height="26" rx="2" fill="#38bdf8"/>
          <rect x="25" y="53" width="5" height="18" rx="1.5" fill="#0284c7"/>
          <rect x="97" y="49" width="7" height="26" rx="2" fill="#38bdf8"/>
          <rect x="90" y="53" width="5" height="18" rx="1.5" fill="#0284c7"/>
        </g>
      </svg>
      <div class="anim-label">{label}</div>
    </div>
    """, unsafe_allow_html=True)


def show_benchpress_animation(label="Pressing..."):
    st.markdown(f"""
    <style>
    @keyframes bp-bar {{
        0%, 100% {{ transform: translateY(0px); }}
        50% {{ transform: translateY(20px); }}
    }}
    .bp-bar-group {{ animation: bp-bar 1.6s ease-in-out infinite; }}
    </style>
    <div class="anim-box">
      <svg width="120" height="100" viewBox="0 0 120 100" fill="none">
        <!-- Bench -->
        <rect x="24" y="72" width="72" height="7" rx="3" fill="#475569"/>
        <line x1="34" y1="79" x2="34" y2="92" stroke="#475569" stroke-width="4" stroke-linecap="round"/>
        <line x1="86" y1="79" x2="86" y2="92" stroke="#475569" stroke-width="4" stroke-linecap="round"/>
        <!-- Lifter lying down -->
        <circle cx="34" cy="64" r="6" fill="#38bdf8"/>
        <line x1="42" y1="67" x2="84" y2="67" stroke="#e2e8f0" stroke-width="5" stroke-linecap="round"/>
        <!-- Barbell moving up & down -->
        <g class="bp-bar-group">
          <line x1="46" y1="36" x2="46" y2="64" stroke="#cbd5e1" stroke-width="3" stroke-linecap="round"/>
          <line x1="66" y1="36" x2="66" y2="64" stroke="#cbd5e1" stroke-width="3" stroke-linecap="round"/>
          <line x1="22" y1="36" x2="90" y2="36" stroke="#f8fafc" stroke-width="3" stroke-linecap="round"/>
          <rect x="18" y="25" width="7" height="22" rx="2" fill="#22c55e"/>
          <rect x="87" y="25" width="7" height="22" rx="2" fill="#22c55e"/>
        </g>
      </svg>
      <div class="anim-label">{label}</div>
    </div>
    """, unsafe_allow_html=True)


def show_chopping_carrot_animation(label="Prepping Macros..."):
    st.markdown(f"""
    <style>
    @keyframes chop-knife {{
        0%, 100% {{ transform: translateY(0px) rotate(0deg); }}
        45% {{ transform: translateY(-16px) rotate(-18deg); }}
        65% {{ transform: translateY(4px) rotate(4deg); }}
    }}
    @keyframes slice-pop {{
        0%, 60% {{ transform: translateX(0px); opacity: 0.4; }}
        80%, 100% {{ transform: translateX(10px); opacity: 1; }}
    }}
    .knife-group {{
        transform-origin: 95px 55px;
        animation: chop-knife 0.9s ease-in-out infinite;
    }}
    .carrot-slice {{ animation: slice-pop 0.9s ease-in-out infinite; }}
    </style>
    <div class="anim-box">
      <svg width="130" height="100" viewBox="0 0 130 100" fill="none">
        <!-- Cutting Board -->
        <rect x="12" y="76" width="106" height="9" rx="4" fill="#475569"/>
        <!-- Carrot body -->
        <polygon points="22,68 72,62 72,74 22,72" fill="#f97316"/>
        <!-- Carrot greens -->
        <path d="M22,70 L12,63 M22,70 L10,70 M22,70 L13,75" stroke="#22c55e" stroke-width="2.5" stroke-linecap="round"/>
        <!-- Chopped slice -->
        <g class="carrot-slice">
          <rect x="76" y="63" width="6" height="11" rx="2" fill="#fb923c"/>
        </g>
        <!-- Knife -->
        <g class="knife-group">
          <path d="M58,42 L86,42 L86,58 L64,58 C59,58 58,52 58,42 Z" fill="#e2e8f0"/>
          <rect x="86" y="44" width="22" height="7" rx="3" fill="#0f172a" stroke="#94a3b8" stroke-width="1.5"/>
        </g>
      </svg>
      <div class="anim-label">{label}</div>
    </div>
    """, unsafe_allow_html=True)