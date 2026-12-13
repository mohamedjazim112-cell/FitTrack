import streamlit as st
import requests
from database import get_foods, add_custom_food


def search_open_food_facts(query: str, limit: int = 5) -> list[dict]:
    """Search Open Food Facts API for foods with macro data (per 100g)."""
    url = "https://world.openfoodfacts.org/cgi/search.pl"
    params = {
        "search_terms": query,
        "search_simple": 1,
        "action": "process",
        "json": 1,
        "page_size": limit * 2,
    }

    try:
        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status()
        products = response.json().get("products", [])
    except requests.RequestException:
        return []

    results = []
    for p in products:
        n = p.get("nutriments", {})
        name = p.get("product_name", "").strip()
        if name and "proteins_100g" in n and "fat_100g" in n:
            results.append({
                "name": name,
                "calories": round(float(n.get("energy-kcal_100g", 0)), 1),
                "protein": round(float(n.get("proteins_100g", 0)), 1),
                "carbs": round(float(n.get("carbohydrates_100g", 0)), 1),
                "fat": round(float(n.get("fat_100g", 0)), 1),
                "fiber": round(float(n.get("fiber_100g", 0)), 1),
                "sugar": round(float(n.get("sugars_100g", 0)), 1),
                "source": "Open Food Facts API",
            })
        if len(results) >= limit:
            break

    return results


def classify_food(protein: float, carbs: float, fat: float) -> list[str]:
    """Identify dominant nutrient traits based on per-100g values."""
    tags = []
    if protein >= 15:
        tags.append("🥩 High Protein")
    elif protein >= 8:
        tags.append("💪 Moderate Protein")

    if fat >= 15:
        tags.append("🥑 High Fat")
    elif fat <= 3:
        tags.append("✨ Low Fat")

    if carbs >= 25:
        tags.append("⚡ Carb-Rich")
    elif carbs <= 5:
        tags.append("🥗 Low Carb")

    return tags or ["⚖️ Balanced"]


def render_nutrient_identifier():
    st.header("🔬 Protein, Fat & Nutrient Identifier")
    st.write("Search any food to inspect its macro breakdown, nutrient profile, and save it to FitTrack.")

    col_search, col_weight = st.columns([3, 1])
    with col_search:
        query = st.text_input("Enter a food name", placeholder="e.g., Paneer, Chicken Breast, Peanut Butter")
    with col_weight:
        grams = st.number_input("Portion (grams)", min_value=1, max_value=2000, value=100)

    if st.button("Identify Nutrients"):
        if not query.strip():
            st.warning("Please enter a food name.")
            return

        # 1. Check local SQLite database first
        local_foods = get_foods()
        matches = [
            {
                "name": f[1],
                "calories": f[2],
                "protein": f[3],
                "carbs": f[4],
                "fat": f[5],
                "fiber": None,
                "sugar": None,
                "source": "FitTrack Local DB",
            }
            for f in local_foods
            if query.strip().lower() in f[1].lower()
        ]

        # 2. Also fetch from Open Food Facts API
        with st.spinner("Searching nutrition database..."):
            api_matches = search_open_food_facts(query)

        st.session_state["nutrient_results"] = matches + api_matches

    results = st.session_state.get("nutrient_results", [])

    if results:
        selected_idx = st.selectbox(
            "Select matching food",
            range(len(results)),
            format_func=lambda i: f"{results[i]['name']} ({results[i]['source']})"
        )
        food = results[selected_idx]
        scale = grams / 100.0

        cal = round(food["calories"] * scale, 1)
        pro = round(food["protein"] * scale, 1)
        carb = round(food["carbs"] * scale, 1)
        fat = round(food["fat"] * scale, 1)

        st.divider()
        st.subheader(f"{food['name']} — {grams}g")

        # Nutrient profile badges
        tags = classify_food(food["protein"], food["carbs"], food["fat"])
        st.write(" **Nutrient Profile:** " + "  |  ".join(tags))

        # Main macro metrics
        c1, c2, c3, c4 = st.columns(4)
        c1.metric("Calories", f"{cal} kcal")
        c2.metric("Protein", f"{pro} g")
        c3.metric("Carbs", f"{carb} g")
        c4.metric("Fat", f"{fat} g")

        # Calorie percentage breakdown
        total_macro_cals = (pro * 4) + (carb * 4) + (fat * 9)
        if total_macro_cals > 0:
            st.subheader("Calorie Breakdown by Macro")
            p_pct = round((pro * 4 / total_macro_cals) * 100, 1)
            c_pct = round((carb * 4 / total_macro_cals) * 100, 1)
            f_pct = round((fat * 9 / total_macro_cals) * 100, 1)

            st.progress(int(p_pct), text=f"Protein: {p_pct}%")
            st.progress(int(c_pct), text=f"Carbs: {c_pct}%")
            st.progress(int(f_pct), text=f"Fat: {f_pct}%")

        # Extra micronutrients if available from API
        if food["fiber"] is not None or food["sugar"] is not None:
            st.caption(
                f"Additional per {grams}g — "
                f"Fiber: {round((food['fiber'] or 0) * scale, 1)}g | "
                f"Sugar: {round((food['sugar'] or 0) * scale, 1)}g"
            )

        # Save API foods directly into your SQLite database
        if food["source"] != "FitTrack Local DB":
            if st.button("💾 Save to FitTrack Database"):
                saved = add_custom_food(
                    food["name"],
                    food["calories"],
                    food["protein"],
                    food["carbs"],
                    food["fat"],
                )
                if saved:
                    st.success(f"Saved '{food['name']}' to fittrack.db!")
                else:
                    st.info(f"'{food['name']}' is already in your database.")
    elif "nutrient_results" in st.session_state:
        st.warning("No matching foods found. Try a simpler search term.")