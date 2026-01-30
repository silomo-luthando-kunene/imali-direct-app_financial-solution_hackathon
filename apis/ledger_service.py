ledger = {}

def credit_wallet(user_id: str, amount: float):
    ledger[user_id] = ledger.get(user_id, 0) + amount
    return ledger[user_id]


def debit_wallet(user_id: str, amount: float):
    ledger[user_id] = ledger.get(user_id, 0) - amount
    return ledger[user_id]


def get_balance(user_id: str):
    return ledger.get(user_id, 0)
