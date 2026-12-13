def calculate_bmr(age, gender, weight, height):
    if gender == "Male":
        return (10 * weight) + (6.25 * height) - (5 * age) + 5
    else:
        return (10 * weight) + (6.25 * height) - (5 * age) - 161


def calculate_tdee(bmr, activity):
    activity_factors = {
        "Sedentary": 1.2,
        "Light": 1.375,
        "Lightly Active": 1.375,
        "Moderate": 1.55,
        "Moderately Active": 1.55,
        "Very Active": 1.725,
        "Extremely Active": 1.9,
    }
    return bmr * activity_factors.get(activity, 1.2)


def calculate_calorie_target(tdee, goal):
    if goal == "Weight Loss":
        return tdee - 300
    elif goal == "Maintenance":
        return tdee
    elif goal == "Muscle Gain":
        return tdee + 200
    return tdee


def calculate_macros(weight, calories):
    protein = weight * 1.6
    fat = weight * 0.8
    remaining_calories = calories - (protein * 4) - (fat * 9)
    carbs = max(0, remaining_calories / 4)

    return {
        "protein": round(protein),
        "carbs": round(carbs),
        "fat": round(fat),
    }