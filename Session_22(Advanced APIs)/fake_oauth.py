# Task 4: Simulated OAuth flow

import time

saved_token = None
expiry_time = 0


def token_endpoint(client_id, client_secret):
    if client_id == "demo_app" and client_secret == "demo_secret":
        return {
            "access_token": "tok_" + str(time.time()),
            "token_type": "Bearer",
            "expires_in": 3
        }
    raise PermissionError("Wrong client id or secret")


def get_profile():
    global saved_token, expiry_time

    if saved_token is None or time.time() > expiry_time:
        data = token_endpoint("demo_app", "demo_secret")
        saved_token = data["access_token"]
        expiry_time = time.time() + data["expires_in"]

        with open("oauth_flow.log", "a") as f:
            f.write("New token: " + saved_token + "\n")

    return {"name": "Yaksh", "token_used": saved_token}


open("oauth_flow.log", "w").close()

print(get_profile())
time.sleep(4)
print(get_profile())
