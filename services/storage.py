import json
import os


FILE = "data/database.json"



def save(data):

    os.makedirs("data", exist_ok=True)

    with open(FILE, "w") as file:
        json.dump(data, file, indent=4)



def load():

    try:

        if not os.path.exists(FILE):
            return {
                "users": [],
                "projects": [],
                "tasks": []
            }


        with open(FILE, "r") as file:

            content = file.read()

            if not content.strip():

                return {
                    "users": [],
                    "projects": [],
                    "tasks": []
                }


            return json.loads(content)



    except json.JSONDecodeError:

        print("Database corrupted. Creating new database.")

        return {
            "users": [],
            "projects": [],
            "tasks": []
        }