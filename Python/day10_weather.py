# # import requests
# # from urllib3.util import url
# #
# #
# # def get_weather(lat=9.03, lon=38.74, city="Addis Ababa"):
# #     # url = "https://api.open-meteo.com/v1/forecast"
# #     params = {
# #         "latitude": lat,
# #         "longitude": lon,
# #         "current_weather": True
# #     }
# #     timeout = 5
# #     try:
# #         response = requests.get("https://api.open-meteo.com/v1/forecast", params=params, timeout=timeout)
# #         response.raise_for_status()
# #         data = response.json()
# #         # print(data)
# #         weather = data["current_weather"]
# #         temperature = weather["temperature"]
# #         wind_speed = weather["windspeed"]
# #         print(f"Temperature: {temperature}°c")
# #         print(f"Wind speed: {wind_speed}km/h")
# #
# #     except requests.exceptions.HTTPError as e:
# #         print(e)
# #
# #     except requests.exceptions.Timeout as e:
# #         print(e)
# #
# #     except requests.exceptions.ConnectionError as e:
# #         print(e)
# #
# #     except requests.exceptions.JSONDecodeError as e:
# #         print(e)
# #
# # get_weather()
# import requests
#
#
# def get_repo_info(username, repo):
#     # url = f"https://api.github.com/repos/{username}/{repo}"
#     url = f"https://api.github.com/repos/no-end-point/{username}/{repo}"
#     timeout = 5
#
#     try:
#         response = requests.get(url, timeout=timeout)
#         response.raise_for_status()
#         data = response.json()
#
#         print(F"Repository: {data['full_name']}")
#         print(f"stars: {data['stargazers_count']}")
#         print(f"Created: {data['created_at'][:10]}")
#         print(f"Description: {data['description'] or 'No Description'}")
#
#     except requests.exceptions.HTTPError as e:
#         print(f"HTTP Error: {e}")
#
#     except requests.exceptions.Timeout as e:
#         print(f"Timeout Error: {e}")
#
#     except requests.exceptions.JSONDecodeError as e:
#         print(f"JSONDecodeError: {e}")
#
#     except requests.exceptions.ConnectionError as e:
#         print(f"ConnectionError: {e}")
#
#     except requests.exceptions.RequestException as e:
#         print(f"RequestException: {e}")
#
# get_repo_info("Anustar452", "ai-engineering-90-days")

import requests

def get_country(name):
    # url= "https://restcountries.com/v3.1/name/{name}"
    timeout = 5

    try:
        response = requests.get("https://restcountries.com/v5.0/{name}", timeout=timeout)
        response.raise_for_status()

        data = response.json()
        print(data)

    except requests.exceptions.HTTPError as e:
        print(f"HTTP Error: {e}")


get_country("Ethiopia")