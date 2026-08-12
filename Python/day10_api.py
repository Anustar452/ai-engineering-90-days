import requests

# url = "https://api.github.com/search/repositories"
# params = {"q":"language:python",
#           "sort":"stars",
#           "page":1,
#           "per_page":100,
#           }
# headers = {"Accept": "application/vnd.github.v3+json"}
# timeout = 5
#
# try:
#     response = requests.get(url, params=params, headers=headers, timeout=timeout)
#     response.raise_for_status()
#     data = response.json()
#
# except requests.exceptions.Timeout:
#     print("Timeout")
#
# except requests.exceptions.ConnectionError:
#     print("Connection Error")
#
# except requests.exceptions.HTTPError as e:
#     print(f"HTTPError: {e}")
#
# except requests.exceptions.JSONDecodeError:
#     print("JSONDecodeError")

# def get_github():
#     url = "https://api.github.com/search/repositories"
#     params = {"q":"language:python", "sort":"stars", "page":1, "per_page":100}
#     headers = {"Accept": "application/vnd.github.v3+json"}
#     timeout = 5
#
#     try:
#         response = requests.get(url, params=params, headers=headers,timeout=timeout)
#         response.raise_for_status()
#
#         data = response.json()
#         print(data)
#
#     except requests.exceptions.Timeout:
#         print("Timeout")
#
#     except requests.exceptions.ConnectionError:
#         print("Connection Error")
#
#     except requests.exceptions.HTTPError as e:
#         print(f"HTTPError: {e}")
#
#     except requests.exceptions.JSONDecodeError:
#         print("JSONDecodeError")
#
#     get_github()

