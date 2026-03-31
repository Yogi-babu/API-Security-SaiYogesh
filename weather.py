import os
from dotenv import load_dotenv
import requests

load_dotenv()
API_KEY = os.getenv("API_KEY")

if not API_KEY:
    raise ValueError("API_KEY is missing. Check your .env file.")

def get_weather(city):

    if not city:
        print("City name cannot be empty.")
        return None
    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}"

    try:
        response = requests.get(url)

        if response.status_code == 429:
            print("Rate limit exceeded. Please try again later.")
            return None

        elif response.status_code != 200:
            print(f"API error: {response.status_code}")
            return None

        return response.json()

    except requests.exceptions.RequestException:
        print("Network error occurred. Please check your connection.")
        return None


# Test run (optional)
if __name__ == "__main__":
    data = get_weather("London")
    print(data)


# Avoid logging user-provided location data.
# City names can be considered personal data under GDPR,
# which requires minimizing exposure of user information.

# The original code had a hardcoded API key, which is a security risk.
# The revised code loads the API key from an environment variable, 
# which is a best practice for handling sensitive information. The .env file is included in .gitignore to prevent it from being committed to version control.

#    import os
#   from dotenv import load_dotenv
#    import requests

#   load_dotenv()

#   API_KEY = os.getenv("API_KEY")

#   def get_weather(city):
#       url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}"

#       try:
#           response = requests.get(url)
#
#           if response.status_code == 429:
#               print("Rate limit exceeded.")
#               return None

#           elif response.status_code != 200:
#               print(f"API error: {response.status_code}")
#               return None

#           return response.json()

#       except requests.exceptions.RequestException:
#           print("Network error.")
#           return None


#   if __name__ == "__main__":
#       data = get_weather("London")

#       if data:
#           print("City:", data["name"])
#           print("Weather:", data["weather"][0]["description"])
#           print("Temperature (K):", data["main"]["temp"])