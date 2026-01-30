from fastapi import FastAPI, BackgroundTasks, HTTPException
from fastapi.middleware.cors import CORSMiddleware

# Absolute imports based on your folder names
from app.schemas import UserAction
from core_business_logic.logic import handle_save_action, handle_send_action
from apis.ledger_service import credit_wallet, get_balance
from apis.consent_service import check_consent
from apis.payment_service import initiate_withdrawal # (Assuming this is your payment API)
from partner_service_folder.partner_service import get_education_content 




app = FastAPI(title="Imali Direct: Behavioral Engine")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def read_root():
    return {"status": "Imali Direct Engine Active"}


@app.post("/v1/transaction")
async def process_transaction(data: UserAction, background_tasks: BackgroundTasks):

    if not data.consent_given:
        raise HTTPException(status_code=403, detail="Consent Required")

    if data.action_type == "send":
        if not data.phone_number:
            raise HTTPException(status_code=400, detail="Phone number required for P2P")

        result = handle_send_action(data.user_id, data.phone_number, data.amount)

        return {
            "type": "p2p",
            "status": "Complete",
            "detail": result
        }

    if data.action_type == "save":
        score, reward_status = handle_save_action(
            data.user_id,
            data.amount,
            background_tasks
        )

        return {
            "type": "save",
            "user_id": data.user_id,
            "score": score,
            "reward": reward_status
        }

    raise HTTPException(status_code=400, detail="Invalid action_type")

# Ledger API EndPoints
from apis.ledger_service import credit_wallet, get_balance

@app.post("/v1/wallet/credit")
def wallet_credit(user_id: str, amount: float):
    balance = credit_wallet(user_id, amount)
    return {"balance": balance}

@app.get("/v1/wallet/balance")
def wallet_balance(user_id: str):
    return {"balance": get_balance(user_id)}

# Payment API End Point
from apis.payment_service import initiate_withdrawal

@app.post("/v1/payment")
def payment(sender_id: str, phone: str, amount: float):
    return initiate_withdrawal(sender_id, phone, amount)
