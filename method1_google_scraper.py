import requests
from bs4 import BeautifulSoup


def get_google_weather(city: str) -> None:
    """Scrapes weather details for a given city from Google search results."""
    # Format search query URL
    formatted_city = city.replace(" ", "+")
    url = f"https://www.google.com/search?q=weather+{formatted_city}"

    # Use custom headers so Google renders standard web layout
    headers = {
        "User-Agent": (
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
            "AppleWebKit/537.36 (KHTML, like Gecko) "
            "Chrome/114.0.0.0 Safari/537.36"
        )
    }

    try:
        response = requests.get(url, headers=headers)
        response.raise_for_status()

        soup = BeautifulSoup(response.content, "html.parser")

        # Extract temperature
        temp_element = soup.find("div", attrs={"class": "BNeawe iBp4i AP7Wnd"})
        temp = temp_element.text if temp_element else "N/A"

        # Extract time and sky description
        str_element = soup.find("div", attrs={"class": "BNeawe tAd8D AP7Wnd"})
        if str_element:
            data = str_element.text.split("\n")
            time = data[0] if len(data) > 0 else "N/A"
            sky = data[1] if len(data) > 1 else "N/A"
        else:
            time, sky = "N/A", "N/A"

        # Extract extra details like Wind, Humidity, etc.
        list_div = soup.findAll("div", attrs={"class": "BNeawe s3v9rd AP7Wnd"})
        other_data = "N/A"
        if len(list_div) > 5:
            strd = list_div[5].text
            pos = strd.find("Wind")
            if pos != -1:
                other_data = strd[pos:]

        # Print output
        print(f"--- Weather Info for {city.title()} ---")
        print(f"Temperature: {temp}")
        print(f"Time: {time}")
        print(f"Sky Description: {sky}")
        print(f"Other Data: {other_data}")

    except Exception as e:
        print(f"An error occurred: {e}")


if __name__ == "__main__":
    target_city = input("Enter city name (e.g., lucknow): ").strip()
    if not target_city:
        target_city = "lucknow"
    get_google_weather(target_city)
