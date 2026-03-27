def calculate_poverty_score(income, family_size, employment_status):
    score = 0

    # Income scoring
    if income < 5000:
        score += 3
    elif income < 10000:
        score += 2
    elif income < 20000:
        score += 1

    # Employment scoring
    if employment_status == "unemployed":
        score += 3
    else:
        score += 1

    # Family burden
    if family_size >= 6:
        score += 2
    elif family_size >= 4:
        score += 1

    if score >= 6:
        return "High"
    elif score >= 3:
        return "Medium"
    else:
        return "Low"


def get_recommendations(user):
    rec = {
        "schemes": [],
        "jobs": [],
        "skills": []
    }

    # Schemes
    if user.income < 10000:
        rec["schemes"].extend([
            "Free Ration Scheme",
            "PM Awas Yojana",
            "Ayushman Bharat"
        ])

    if user.employment_status == "unemployed":
        rec["schemes"].append("MGNREGA")

    # Jobs
    if user.employment_status == "unemployed":
        rec["jobs"].extend([
            "Delivery Jobs",
            "Construction Work",
            "Local Shop Helper"
        ])
    else:
        rec["jobs"].append("Part-time Online Work")

    # Skills
    if user.income < 10000:
        rec["skills"].extend([
            "Basic Computer Skills",
            "Mobile Repairing",
            "Tailoring"
        ])
    else:
        rec["skills"].extend([
            "Data Entry",
            "Freelancing",
            "Digital Marketing"
        ])

    return rec


def generate_advice(user, risk):
    advice = []

    if risk == "High":
        advice.append("Focus on reducing expenses immediately.")
        advice.append("Apply for all government schemes available.")
        advice.append("Try daily wage or temporary jobs.")

    elif risk == "Medium":
        advice.append("Try to increase income sources.")
        advice.append("Learn new skills for better jobs.")

    else:
        advice.append("Start saving small amounts monthly.")
        advice.append("Invest in skill development.")

    return advice