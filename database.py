import sqlite3
import streamlit as st

DB_NAME = "fittrack.db"


def connect_db():
    return sqlite3.connect(DB_NAME)


def _uid(user_id=None):
    if user_id is not None:
        return user_id
    return st.session_state.get("active_user_id", 1)


def _ensure_column(cursor, table, column, col_def):
    cursor.execute(f"PRAGMA table_info({table})")
    cols = [row[1] for row in cursor.fetchall()]
    if column not in cols:
        cursor.execute(f"ALTER TABLE {table} ADD COLUMN {column} {col_def}")


def get_xp_stats(user_id=None):
    uid = _uid(user_id)
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(*) FROM workout_log WHERE user_id = ?", (uid,))
    workout_count = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM food_log WHERE user_id = ?", (uid,))
    food_count = cursor.fetchone()[0]

    conn.close()

    # 50 XP per workout, 20 XP per logged meal
    total_xp = (workout_count * 50) + (food_count * 20)
    level = (total_xp // 200) + 1
    current_level_xp = total_xp % 200

    if level < 3:
        rank = "Rookie"
    elif level < 6:
        rank = "Iron Regular"
    elif level < 10:
        rank = "Gym Warrior"
    else:
        rank = "Beast Mode"

    return {
        "total_xp": total_xp,
        "level": level,
        "current_level_xp": current_level_xp,
        "xp_needed": 200,
        "rank": rank,
    }


def create_tables():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS foods (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT UNIQUE NOT NULL,
            calories REAL NOT NULL,
            protein REAL NOT NULL,
            carbs REAL NOT NULL,
            fat REAL NOT NULL
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS food_log (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL DEFAULT 1,
            food_id INTEGER NOT NULL,
            food_name TEXT NOT NULL,
            meal TEXT NOT NULL,
            quantity REAL NOT NULL,
            calories REAL NOT NULL,
            protein REAL NOT NULL,
            carbs REAL NOT NULL,
            fat REAL NOT NULL,
            log_date TEXT NOT NULL
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS workout_log (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL DEFAULT 1,
            exercise TEXT NOT NULL,
            muscle_group TEXT NOT NULL,
            sets INTEGER NOT NULL,
            reps INTEGER NOT NULL,
            weight REAL NOT NULL,
            workout_date TEXT NOT NULL,
            notes TEXT
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS user_profiles (
            user_id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            birthdate TEXT NOT NULL,
            gender TEXT NOT NULL,
            weight REAL NOT NULL,
            height REAL NOT NULL,
            activity_level TEXT NOT NULL,
            goal TEXT NOT NULL
        )
    """)

    # Safely upgrade existing tables if fittrack.db already exists
    _ensure_column(cursor, "food_log", "user_id", "INTEGER NOT NULL DEFAULT 1")
    _ensure_column(cursor, "workout_log", "user_id", "INTEGER NOT NULL DEFAULT 1")

    sample_foods = [
        ("Egg", 143, 12.6, 0.7, 9.5),
        ("Chicken Breast", 165, 31, 0, 3.6),
        ("White Rice (Cooked)", 130, 2.7, 28.2, 0.3),
        ("Banana", 89, 1.1, 22.8, 0.3),
        ("Milk", 61, 3.2, 4.8, 3.3),
        ("Oats", 389, 16.9, 66.3, 6.9),
        ("Paneer", 265, 18.3, 1.2, 20.8),
        ("Almonds", 579, 21.2, 21.6, 49.9),
        ("Apple", 52, 0.3, 13.8, 0.2),
        ("Potato (Boiled)", 87, 1.9, 20.1, 0.1),
    ]

    cursor.executemany("""
        INSERT OR IGNORE INTO foods (name, calories, protein, carbs, fat)
        VALUES (?, ?, ?, ?, ?)
    """, sample_foods)

    conn.commit()
    conn.close()


def get_foods():
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute("SELECT id, name, calories, protein, carbs, fat FROM foods ORDER BY name")
    foods = cursor.fetchall()
    conn.close()
    return foods


def add_custom_food(name, calories, protein, carbs, fat):
    conn = connect_db()
    cursor = conn.cursor()
    try:
        cursor.execute(
            "INSERT INTO foods (name, calories, protein, carbs, fat) VALUES (?, ?, ?, ?, ?)",
            (name, calories, protein, carbs, fat),
        )
        conn.commit()
        return True
    except sqlite3.IntegrityError:
        return False
    finally:
        conn.close()


def add_food_log(food, meal, quantity, log_date, user_id=None):
    uid = _uid(user_id)
    food_id, name, calories, protein, carbs, fat = food
    factor = quantity / 100

    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO food_log
        (user_id, food_id, food_name, meal, quantity, calories, protein, carbs, fat, log_date)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        uid, food_id, name, meal, quantity,
        calories * factor, protein * factor, carbs * factor, fat * factor,
        log_date,
    ))
    conn.commit()
    conn.close()


def get_daily_food(log_date, user_id=None):
    uid = _uid(user_id)
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT id, food_name, meal, quantity, calories, protein, carbs, fat
        FROM food_log
        WHERE user_id = ? AND log_date = ?
        ORDER BY id DESC
    """, (uid, log_date))
    records = cursor.fetchall()
    conn.close()
    return records


def delete_food_log(record_id, user_id=None):
    uid = _uid(user_id)
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM food_log WHERE id = ? AND user_id = ?", (record_id, uid))
    conn.commit()
    conn.close()


def add_workout(exercise, muscle_group, sets, reps, weight, workout_date, notes="", user_id=None):
    uid = _uid(user_id)
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO workout_log
        (user_id, exercise, muscle_group, sets, reps, weight, workout_date, notes)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
    """, (uid, exercise, muscle_group, sets, reps, weight, workout_date, notes))
    conn.commit()
    conn.close()


def get_workouts(workout_date=None, user_id=None):
    uid = _uid(user_id)
    conn = connect_db()
    cursor = conn.cursor()
    if workout_date:
        cursor.execute(
            """
            SELECT id, exercise, muscle_group, sets, reps, weight, workout_date, notes
            FROM workout_log
            WHERE user_id = ? AND workout_date = ?
            ORDER BY id DESC
            """,
            (uid, workout_date),
        )
    else:
        cursor.execute(
            """
            SELECT id, exercise, muscle_group, sets, reps, weight, workout_date, notes
            FROM workout_log
            WHERE user_id = ?
            ORDER BY workout_date DESC, id DESC
            """,
            (uid,),
        )
    records = cursor.fetchall()
    conn.close()
    return records


def delete_workout(workout_id, user_id=None):
    uid = _uid(user_id)
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM workout_log WHERE id = ? AND user_id = ?", (workout_id, uid))
    conn.commit()
    conn.close()


def save_user_profile(name, birthdate, gender, weight, height, activity_level, goal, user_id=None):
    uid = _uid(user_id)
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute("""
        INSERT OR REPLACE INTO user_profiles
        (user_id, name, birthdate, gender, weight, height, activity_level, goal)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
    """, (uid, name, birthdate, gender, weight, height, activity_level, goal))
    conn.commit()
    conn.close()


def get_user_profile(user_id=None):
    uid = _uid(user_id)
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT name, birthdate, gender, weight, height, activity_level, goal
        FROM user_profiles WHERE user_id = ?
    """, (uid,))
    row = cursor.fetchone()
    conn.close()
    if not row:
        return None
    return {
        "name": row[0],
        "birthdate": row[1],
        "gender": row[2],
        "weight": row[3],
        "height": row[4],
        "activity_level": row[5],
        "goal": row[6],
    }


def get_all_users_details():
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT
            u.id,
            u.username,
            u.role,
            COALESCE(p.name, 'Not set') AS name,
            COALESCE(p.birthdate, '-') AS birthdate,
            COALESCE(p.gender, '-') AS gender,
            COALESCE(p.weight, 0) AS weight_kg,
            COALESCE(p.height, 0) AS height_cm,
            COALESCE(p.activity_level, '-') AS activity,
            COALESCE(p.goal, '-') AS goal,
            (SELECT COUNT(*) FROM workout_log w WHERE w.user_id = u.id) AS workouts,
            (SELECT COUNT(*) FROM food_log f WHERE f.user_id = u.id) AS meals_logged
        FROM users u
        LEFT JOIN user_profiles p ON u.id = p.user_id
        ORDER BY u.id
    """)
    cols = [d[0] for d in cursor.description]
    rows = cursor.fetchall()
    conn.close()
    return [dict(zip(cols, r)) for r in rows]