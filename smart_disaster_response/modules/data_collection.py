def get_data():
    print("\nEnter Disaster Data:")

    temperature = float(input("Temperature (°C): "))
    rainfall = float(input("Rainfall (mm): "))
    earthquake = float(input("Earthquake Magnitude: "))

    return {
        "temperature": temperature,
        "rainfall": rainfall,
        "earthquake": earthquake
    }