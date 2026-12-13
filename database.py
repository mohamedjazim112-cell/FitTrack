import sqlite3

DB_NAME = "fittrack.db"


def connect_db():
    return sqlite3.connect(DB_NAME)


def get_xp_stats():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(*) FROM workout_log")
    workout_count = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM food_log")
    food_count = cursor.fetchone()[0]

    conn.close()

    # 50 XP per workout, 20 XP per logged meal
    total_xp = (workout_count * 50) + (food_count * 20)
    level = (total_xp // 200) + 1
    current_level_xp = total_xp % 200

    if level < 3:
        rank = "🌱 Rookie"
    elif level < 6:
        rank = "🔩 Iron Regular"
    elif level < 10:
        rank = "⚡ Gym Warrior"
    else:
        rank = "🏆 Beast Mode"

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
        CREATE TABLE IF NOT EXISTS user_profile (
            id INTEGER PRIMARY KEY CHECK (id = 1),
            name TEXT NOT NULL,
            birthdate TEXT NOT NULL,
            gender TEXT NOT NULL,
            weight REAL NOT NULL,
            height REAL NOT NULL,
            activity_level TEXT NOT NULL,
            goal TEXT NOT NULL
        )
    """)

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
        ("Potato (Boiled)", 87, 1.9, 20.1, 0.1)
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
            (name, calories, protein, carbs, fat)
        )
        conn.commit()
        return True
    except sqlite3.IntegrityError:
        return False
    finally:
        conn.close()


def add_food_log(food, meal, quantity, log_date):
    food_id, name, calories, protein, carbs, fat = food
    factor = quantity / 100

    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO food_log
        (food_id, food_name, meal, quantity, calories, protein, carbs, fat, log_date)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        food_id, name, meal, quantity,
        calories * factor, protein * factor, carbs * factor, fat * factor,
        log_date
    ))
    conn.commit()
    conn.close()


def get_daily_food(log_date):
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT id, food_name, meal, quantity, calories, protein, carbs, fat
        FROM food_log
        WHERE log_date = ?
        ORDER BY id DESC
    """, (log_date,))
    records = cursor.fetchall()
    conn.close()
    return records


def delete_food_log(record_id):
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM food_log WHERE id = ?", (record_id,))
    conn.commit()
    conn.close()


def add_workout(exercise, muscle_group, sets, reps, weight, workout_date, notes=""):
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO workout_log
        (exercise, muscle_group, sets, reps, weight, workout_date, notes)
        VALUES (?, ?, ?, ?, ?, ?, ?)
    """, (exercise, muscle_group, sets, reps, weight, workout_date, notes))
    conn.commit()
    conn.close()


def get_workouts(workout_date=None):
    conn = connect_db()
    cursor = conn.cursor()
    if workout_date:
        cursor.execute(
            "SELECT * FROM workout_log WHERE workout_date = ? ORDER BY id DESC",
            (workout_date,)
        )
    else:
        cursor.execute("SELECT * FROM workout_log ORDER BY workout_date DESC, id DESC")
    records = cursor.fetchall()
    conn.close()
    return records


def delete_workout(workout_id):
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM workout_log WHERE id = ?", (workout_id,))
    conn.commit()
    conn.close()


def save_user_profile(name, birthdate, gender, weight, height, activity_level, goal):
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute("""
        INSERT OR REPLACE INTO user_profile
        (id, name, birthdate, gender, weight, height, activity_level, goal)
        VALUES (1, ?, ?, ?, ?, ?, ?, ?)
    """, (name, birthdate, gender, weight, height, activity_level, goal))
    conn.commit()
    conn.close()


def get_user_profile():
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT name, birthdate, gender, weight, height, activity_level, goal
        FROM user_profile WHERE id = 1
    """)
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