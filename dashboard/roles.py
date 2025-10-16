def get_role(username):
    roles = {
        "admin": "admin",
        "reviewer": "reviewer"
    }
    return roles.get(username, None)