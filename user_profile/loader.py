import json

def load_profile():
    with open("user_profile/user_profile.json", "r") as f:
        return json.load(f)
