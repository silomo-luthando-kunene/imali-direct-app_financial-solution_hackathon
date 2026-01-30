consents = {}

def store_consent(user_id: str):
    consents[user_id] = True


def revoke_consent(user_id: str):
    consents[user_id] = False


def check_consent(user_id: str):
    return consents.get(user_id, False)
