from pydantic import BaseModel
from typing import Optional

class UserAction(BaseModel):
    user_id: str
    phone_number: Optional[str] = None # for money transfer. Optional incase someone doesn't have phone number
    pin: str # for logging into the platform 
    amount: float # acc balance
    action_type: str # 'save', 'send', or 'receive'
    consent_given: bool

