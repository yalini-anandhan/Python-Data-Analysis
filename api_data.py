
import requests
import json


def fetch_api_data():

    url = "https://jsonplaceholder.typicode.com/users"

    try:
        response = requests.get(url, timeout=15)

        response.raise_for_status()

        users = response.json()

        print("\nAPI Data Retrieved Successfully!")

        print("\nSample User Details:")

        for user in users[:5]:
            print("Name:", user["name"])
            print("Email:", user["email"])
            print("City:", user["address"]["city"])
            print("--------------------")

        with open("outputs/api_data.json", "w") as file:
            json.dump(users, file, indent=4)

        print("API data saved successfully!")

        return users

    except requests.exceptions.RequestException as error:
        print("API connection error:", error)

    except (ValueError, KeyError, TypeError) as error:
        print("Error processing API data:", error)

    return []
