def suggest_level(distance):
    if distance > 20:
        return "Hard"
    elif distance > 10:
        return "Moderate"
    return "Easy"