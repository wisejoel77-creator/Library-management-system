import json
import os

class DataStore:

    @staticmethod
    def load(filename):

        if not os.path.exists(filename):
            return []

        try:
            with open(filename, "r") as file:
                return json.load(file)

        except json.JSONDecodeError:
            return []

    @staticmethod
    def save(filename, data):

        with open(filename, "w") as file:
            json.dump(data, file, indent=4)