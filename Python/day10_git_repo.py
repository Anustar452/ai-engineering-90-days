import requests

def search_repositories(language):
    url = "https://api.github.com/search/repositories"
    params = {
        "q": f"language:{language}",
        "sort": "stars",
        "page": 1,
        "per_page": 5
    }
    timeout = 5

    try:
        response = requests.get(url, params=params, timeout=timeout)
        response.raise_for_status()

        repositories = response.json()
        # count_printed = 0
        print(f'For {language}')
        for i, repository in enumerate (repositories["items"], 1):
            print(f'{i}. {repository["name"]}: {repository["stargazers_count"]}')
            # count_printed += 1
            # if count_printed > 4:
            #     break

    except requests.exceptions.ConnectionError:
        print('Connection Error')

    except requests.exceptions.Timeout:
        print('Timeout Error')

    except requests.exceptions.JSONDecodeError as e:
        print(f"Decoding Error: {e}")

    except requests.exceptions.HTTPError as e:
        print(f"HTTP Error: {e}")

search_repositories("python")
search_repositories("java")
