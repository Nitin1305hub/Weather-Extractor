import requests


def get_schematic_weather(city: str = None) -> None:
    """Fetches schematic weather data from wttr.in using auto-IP detection or explicit city input."""
    try:
        if not city:
            # Step 1: Detect current city via IP location lookup
            print("Detecting location via IP...")
            ip_res = requests.get("https://ipinfo.io/")
            ip_res.raise_for_status()
            ip_data = ip_res.json()
            city = ip_data.get("city", "")
            print(f"Current Location: {city}\n")

        # Step 2: Query wttr.in weather service
        url = f"https://wttr.in/{city}"
        weather_res = requests.get(url)
        weather_res.raise_for_status()

        # Step 3: Print visual output
        print(weather_res.text)

    except Exception as e:
        print(f"Failed to retrieve weather data: {e}")


if __name__ == "__main__":
    input_city = input(
        "Enter city name (leave empty for current IP location): "
    ).strip()
    get_schematic_weather(input_city if input_city else None)
