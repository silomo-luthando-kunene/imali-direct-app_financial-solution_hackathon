
def link_bank_account(user_id: str, consent_token: str):
    print("OPEN BANKING: Linking account")
    return {"status": "linked"}


def fetch_transactions(user_id: str):
    print("OPEN BANKING: Fetching transactions")
    return [{"amount": 500, "type": "income"}]


def initiate_withdrawal(user_id: str, amount: float):
    print(f"OPEN BANKING: Withdrawal R{amount}")
    return {"status": "processing"}
