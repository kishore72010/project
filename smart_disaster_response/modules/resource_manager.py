resources = {
    "ambulance": 5,
    "rescue_team": 3,
    "food_packets": 100
}

def show_resources():
    print("\nAvailable Resources:")
    for key, value in resources.items():
        print(f"{key}: {value}")