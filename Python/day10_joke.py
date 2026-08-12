import requests

def get_joke():
    url = "https://official-joke-api.appspot.com/random_joke"
    timeout = 5

    try:
        response = requests.get(url, timeout = timeout)
        response.raise_for_status()

        data = response.json()

        print(data['setup'])
        print(data['punchline'])
    except requests.exceptions.Timeout as e:
        print(f'Timeout Error: {e}')

    except requests.exceptions.ConnectionError as e:
        print(f'Connection Error: {e}')

    except requests.exceptions.HTTPError as e:
        print(f'Http Error: {e}')

    except requests.exceptions.JSONDecodeError as e:
        print(f'Json Error: {e}')

get_joke()