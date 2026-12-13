import hashlib
import secrets
import sqlite3
import streamlit as st

DB_NAME = "fittrack.db"
ADMIN_USERNAME = "Mohamed Jazim p"
ADMIN_PASSWORD = "Hihihhi9219."


def hash_password(password: str) -> str:
    return hashlib.sha256(password.encode()).hexdigest()


def init_auth_table():
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    c.execute(
        """
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            password_hash TEXT NOT NULL,
            role TEXT NOT NULL DEFAULT 'user',
            session_token TEXT
        )
        """
    )
    c.execute("PRAGMA table_info(users)")
    cols = [row[1] for row in c.fetchall()]
    if "session_token" not in cols:
        c.execute("ALTER TABLE users ADD COLUMN session_token TEXT")

    # Ensure the admin account exists with the exact credentials and admin role
    admin_u = ADMIN_USERNAME.strip().lower()
    admin_hash = hash_password(ADMIN_PASSWORD)
    c.execute("SELECT id FROM users WHERE username = ?", (admin_u,))
    if c.fetchone():
        c.execute(
            "UPDATE users SET password_hash = ?, role = 'admin' WHERE username = ?",
            (admin_hash, admin_u),
        )
    else:
        c.execute(
            "INSERT INTO users (username, password_hash, role) VALUES (?, ?, 'admin')",
            (admin_u, admin_hash),
        )

    conn.commit()
    conn.close()


def register_user(username: str, password: str):
    username = username.strip().lower()
    role = "admin" if username == ADMIN_USERNAME.lower() else "user"
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    try:
        c.execute(
            "INSERT INTO users (username, password_hash, role) VALUES (?, ?, ?)",
            (username, hash_password(password), role),
        )
        conn.commit()
        return True, "Account created! Switch to Log in to enter."
    except sqlite3.IntegrityError:
        return False, "That username is already taken."
    finally:
        conn.close()


def authenticate_user(username: str, password: str):
    username = username.strip().lower()
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    c.execute(
        "SELECT id, username, role FROM users WHERE username = ? AND password_hash = ?",
        (username, hash_password(password)),
    )
    row = c.fetchone()
    if row:
        token = secrets.token_hex(24)
        c.execute("UPDATE users SET session_token = ? WHERE id = ?", (token, row[0]))
        conn.commit()
        conn.close()
        return {"id": row[0], "username": row[1], "role": row[2], "token": token}
    conn.close()
    return None


def get_user_by_token(token: str):
    if not token:
        return None
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    c.execute("SELECT id, username, role FROM users WHERE session_token = ?", (token,))
    row = c.fetchone()
    conn.close()
    if row:
        return {"id": row[0], "username": row[1], "role": row[2], "token": token}
    return None


def logout_user():
    user = st.session_state.get("user")
    if user:
        conn = sqlite3.connect(DB_NAME)
        c = conn.cursor()
        c.execute("UPDATE users SET session_token = NULL WHERE id = ?", (user["id"],))
        conn.commit()
        conn.close()
    st.session_state["user"] = None
    st.session_state.pop("active_user_id", None)
    st.query_params.clear()
    st.rerun()


def get_all_users():
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    c.execute("SELECT id, username, role FROM users ORDER BY id")
    rows = c.fetchall()
    conn.close()
    return [{"id": r[0], "username": r[1], "role": r[2]} for r in rows]


def _inject_login_css():
    st.markdown(
        """
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Great+Vibes&family=Outfit:wght@400;500;600;700&display=swap');

        /* Hide sidebar & default Streamlit chrome */
        [data-testid="stSidebar"], [data-testid="collapsedControl"],
        #MainMenu, footer, [data-testid="stDecoration"] {
            display: none !important;
        }
        header[data-testid="stHeader"] {
            background: transparent !important;
        }

        /* Full-bleed background photo */
        .stApp, [data-testid="stAppViewContainer"] {
            background-image:
                linear-gradient(rgba(8, 12, 18, 0.35), rgba(8, 12, 18, 0.48)),
                url("https://images.unsplash.com/photo-1534438327276-14e5300c3a48?auto=format&fit=crop&w=1920&q=85") !important;
            background-size: cover !important;
            background-position: center !important;
            background-attachment: fixed !important;
            font-family: 'Outfit', sans-serif !important;
        }

        /* Outer Frosted-Glass Frame (matches reference main container) */
        .block-container {
            max-width: 1080px !important;
            margin: 3.2rem auto 2.5rem auto !important;
            padding: 1.8rem 2.4rem 2.8rem 2.4rem !important;
            background: rgba(255, 255, 255, 0.08) !important;
            backdrop-filter: blur(10px) !important;
            -webkit-backdrop-filter: blur(10px) !important;
            border: 1.5px solid rgba(255, 255, 255, 0.28) !important;
            border-radius: 28px !important;
            box-shadow: 0 24px 60px rgba(0, 0, 0, 0.45), inset 0 0 24px rgba(255, 255, 255, 0.08) !important;
        }

        /* Top Pill Navigation Bar */
        .glass-navbar {
            display: flex;
            justify-content: space-between;
            align-items: center;
            padding: 10px 18px;
            margin-bottom: 34px;
            border-radius: 999px;
            border: 1px solid rgba(255, 255, 255, 0.38);
            background: rgba(255, 255, 255, 0.06);
        }
        .nav-group {
            display: flex;
            gap: 12px;
            align-items: center;
        }
        .nav-pill {
            padding: 7px 22px;
            border-radius: 999px;
            background: rgba(255, 255, 255, 0.16);
            border: 1px solid rgba(255, 255, 255, 0.22);
            color: #FFFFFF;
            font-size: 13px;
            font-weight: 500;
            letter-spacing: 0.02em;
            backdrop-filter: blur(8px);
        }
        .nav-pill-active {
            background: rgba(212, 175, 55, 0.32);
            border-color: rgba(243, 229, 171, 0.55);
            color: #FFFDF5;
        }

        /* Nested Frosted-Glass Login Card (Right Column) */
        [data-testid="stForm"] {
            background: rgba(255, 255, 255, 0.10) !important;
            backdrop-filter: blur(16px) !important;
            -webkit-backdrop-filter: blur(16px) !important;
            border: 1.5px solid rgba(255, 255, 255, 0.30) !important;
            border-radius: 24px !important;
            padding: 28px 26px 24px 26px !important;
            box-shadow: 0 18px 42px rgba(0, 0, 0, 0.32), inset 0 0 18px rgba(255, 255, 255, 0.08) !important;
        }

        /* Clean Underline Tabs (Log in | Sign up) */
        [data-testid="stTabs"] [data-baseweb="tab-list"] {
            justify-content: center;
            background: transparent !important;
            border-bottom: 1px solid rgba(255, 255, 255, 0.22);
            margin-bottom: 18px;
            gap: 0px;
        }
        [data-testid="stTabs"] [data-baseweb="tab"] {
            flex: 1;
            justify-content: center;
            background: transparent !important;
            color: rgba(255, 255, 255, 0.65) !important;
            font-size: 1.15rem !important;
            font-weight: 500 !important;
            padding: 10px 0 !important;
            border: none !important;
        }
        [data-testid="stTabs"] [aria-selected="true"] {
            color: #FFFFFF !important;
            font-weight: 600 !important;
        }
        [data-testid="stTabs"] [data-baseweb="tab-highlight"] {
            background-color: #F3E5AB !important;
            height: 2px !important;
        }

        /* Pill-Shaped Frosted Inputs */
        [data-testid="stForm"] label {
            display: none !important;
        }
        [data-baseweb="input"] {
            background: transparent !important;
            border: none !important;
        }
        [data-baseweb="input"] > div {
            background: rgba(255, 255, 255, 0.16) !important;
            border: 1.5px solid rgba(255, 255, 255, 0.35) !important;
            border-radius: 999px !important;
            padding: 6px 16px !important;
            box-shadow: inset 0 2px 6px rgba(0, 0, 0, 0.15) !important;
            transition: all 0.2s ease !important;
        }
        [data-baseweb="input"] > div:focus-within {
            border-color: #F3E5AB !important;
            background: rgba(255, 255, 255, 0.22) !important;
            box-shadow: 0 0 0 3px rgba(212, 175, 55, 0.25) !important;
        }
        [data-baseweb="input"] input {
            color: #FFFFFF !important;
            font-size: 0.95rem !important;
        }
        [data-baseweb="input"] input::placeholder {
            color: rgba(255, 255, 255, 0.78) !important;
        }

        /* Centered Pill CTA Button */
        [data-testid="stFormSubmitButton"] {
            display: flex;
            justify-content: center;
            margin-top: 10px;
        }
        [data-testid="stFormSubmitButton"] > button {
            width: auto !important;
            min-width: 155px !important;
            background: linear-gradient(135deg, #F3E5AB 0%, #D4AF37 60%, #B58E22 100%) !important;
            color: #09090B !important;
            border: none !important;
            border-radius: 999px !important;
            font-family: 'Outfit', sans-serif !important;
            font-weight: 700 !important;
            font-size: 0.95rem !important;
            padding: 0.55rem 2rem !important;
            box-shadow: 0 10px 24px rgba(212, 175, 55, 0.35) !important;
            transition: transform 0.2s ease, filter 0.2s ease !important;
        }
        [data-testid="stFormSubmitButton"] > button:hover {
            transform: translateY(-2px) !important;
            filter: brightness(1.08) !important;
        }
        </style>
        """,
        unsafe_allow_html=True,
    )


def require_login():
    init_auth_table()

    # 1. Already logged in this session
    if "user" in st.session_state and st.session_state["user"] is not None:
        return st.session_state["user"]

    # 2. Restore login after browser refresh using URL token
    token = st.query_params.get("token")
    if token:
        user = get_user_by_token(token)
        if user:
            st.session_state["user"] = user
            return user
        else:
            st.query_params.clear()

    _inject_login_css()

    # Top Glass Pill Navbar (matches reference)
    st.markdown(
        """
        <div class="glass-navbar">
            <div class="nav-group">
                <div class="nav-pill">Home</div>
                <div class="nav-pill">About</div>
            </div>
            <div class="nav-group">
                <div class="nav-pill nav-pill-active">Log in</div>
                <div class="nav-pill">Contact</div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    left_col, right_col = st.columns([1.1, 1], gap="large")

    # LEFT SIDE: Clean Editorial Title + Script Subtitle
    with left_col:
        st.markdown(
            """
            <div style="padding: 85px 10px 40px 28px;">
                <div style="font-family: 'Outfit', sans-serif; font-size: 3.8rem; font-weight: 600;
                            color: #FFFFFF; line-height: 1.06; letter-spacing: -0.01em;
                            text-shadow: 0 4px 20px rgba(0,0,0,0.35);">
                    FitTrack<br>Performance
                </div>
                <div style="font-family: 'Great Vibes', cursive; font-size: 2.15rem;
                            color: rgba(255, 255, 255, 0.92); margin-top: 8px;
                            text-shadow: 0 2px 12px rgba(0,0,0,0.4);">
                    Train with the best
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    # RIGHT SIDE: Nested Frosted Login / Signup Card
    with right_col:
        tab_login, tab_signup = st.tabs(["Log in", "Sign up"])

        with tab_login:
            with st.form("login_form"):
                u = st.text_input("Username", placeholder="Enter username")
                st.markdown("<div style='height: 6px;'></div>", unsafe_allow_html=True)
                p = st.text_input("Password", type="password", placeholder="Enter password")
                st.markdown("<div style='height: 8px;'></div>", unsafe_allow_html=True)
                if st.form_submit_button("Log in"):
                    user = authenticate_user(u, p)
                    if user:
                        st.session_state["user"] = user
                        st.query_params["token"] = user["token"]
                        st.rerun()
                    else:
                        st.error("Invalid username or password.")

        with tab_signup:
            with st.form("signup_form"):
                new_u = st.text_input("Username", placeholder="Choose username (3+ chars)")
                st.markdown("<div style='height: 4px;'></div>", unsafe_allow_html=True)
                new_p = st.text_input("Password", type="password", placeholder="Create password (4+ chars)")
                st.markdown("<div style='height: 4px;'></div>", unsafe_allow_html=True)
                confirm_p = st.text_input("Confirm Password", type="password", placeholder="Confirm password")
                st.markdown("<div style='height: 6px;'></div>", unsafe_allow_html=True)
                if st.form_submit_button("Sign up"):
                    if len(new_u.strip()) < 3 or len(new_p) < 4:
                        st.warning("Username (3+ chars) and password (4+ chars) required.")
                    elif new_p != confirm_p:
                        st.error("Passwords do not match.")
                    else:
                        ok, msg = register_user(new_u, new_p)
                        if ok:
                            st.success(msg)
                        else:
                            st.error(msg)

        st.markdown(
            """
            <div style="text-align: center; font-size: 12px; color: rgba(255,255,255,0.75); margin-top: 10px;">
                Private encrypted athlete vault
            </div>
            """,
            unsafe_allow_html=True,
        )

    st.stop()