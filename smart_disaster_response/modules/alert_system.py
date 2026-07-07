def get_alert(level):
    if level == "HIGH":
        return "🚨 HIGH RISK! Immediate action required!"
    elif level == "MEDIUM":
        return "⚠️ Moderate risk. Stay alert."
    else:
        return "✅ Low risk. Situation normal.".partition