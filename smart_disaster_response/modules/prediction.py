def predict_disaster(data):
    temp = data["temperature"]
    rain = data["rainfall"]
    quake = data["earthquake"]

    # Simple logic (acts like ML model)
    if rain > 200 or quake > 6 or temp > 45:
        return "HIGH"
    elif rain > 100 or quake > 4:
        return "MEDIUM"
    else:
        return "LOW"