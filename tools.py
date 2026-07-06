from langchain_core.tools import tool
import requests

@tool
def get_weather(city:str) -> str:
    """
    Get weather information for a city.
    """

    try:
        geo_url = (
        f"https://geocoding-api.open-meteo.com/v1/search"
        f"?name={city}&count=1"
        )

        geo_response = requests.get(geo_url).json()

        if "results" not in geo_response:
            return f"Could not find city:{city}"
        
        latitude = geo_response["results"][0]["latitude"]
        longitude = geo_response["results"][0]["longitude"]

        #Get weather
        weather_url = (
            f"https://api.open-meteo.com/v1/forecast"
            f"?latitude={latitude}"
            f"&longitude={longitude}"
            f"&current=temperature_2m"
        )

        weather_response = requests.get(weather_url).json()

        temperature = weather_response["current"]["temperature_2m"]

        return(
            f"Current temperature in {city}"
            f" is {temperature}°C"
        )
    
    except Exception as e:
        return f"Error:{str(e)}"
    

if __name__ == "__main__":
    print(get_weather.invoke("Mumbai"))


@tool
def github_search(topic: str) -> str:
    """
    Search GitHub repositories related to a topic.
    """

    try:

        url = (
            f"https://api.github.com/search/repositories"
            f"?q={topic}&sort=stars&order=desc"
        )

        response = requests.get(url)

        data = response.json()

        repos = data["items"][:5]

        result = []

        for repo in repos:

            result.append(
                f"{repo['full_name']} "
                f"({repo['stargazers_count']} stars)"
            )

        return "\n".join(result)

    except Exception as e:

        return f"Error: {str(e)}"
