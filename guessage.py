
import requests

def guess_age(name):
    try:
        response = requests.get(
            "https://api.agify.io/",
            params={"name": name},
            timeout=10
        )

        if response.status_code != 200:
            return None

        data = response.json()
        return data.get("age")

    except requests.RequestException:
        return None

    except ValueError:
        return None


names = ["rasheed", "john", "mary"]

for name in names:
    age = guess_age(name)
    print(f"{name} -> {age}")

