import requests
import os
from dotenv import load_dotenv
load_dotenv()
api_key = os.getenv("EXCHANGE_API_KEY")

def get_rate(base = "USD", target = "ETB"):
    URL = f"https://v6.exchangerate-api.com/v6/{api_key}/latest/{base}"

    try:
        response = requests.get(URL, timeout=5)
        response.raise_for_status()
        data = response.json()
        rate = data["conversion_rates"][target]

        print(f"1 {target} -> {rate:.2f}")

    except requests.exceptions.RequestException as e:
        print(f"Error: {e}")

    except KeyError as e:
        print(f"Currency Code '{target}' Not found: {e}")

get_rate("USD", "ETB")
