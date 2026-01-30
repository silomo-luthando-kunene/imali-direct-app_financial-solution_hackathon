# Scoring of user based on wallet account

import random

# In real life this would involve more complex logic considering user activity, historical data etc
def calculate_retention_score(user_id: str, amount: float):
    # higher savings = higher retention score - we look a balance 
    score = random.uniform(0.5, 0.95) #IDEALLY an Machine Learning model would work to predict score on beahavioural data
    return round(score, 2) 
# exmaple thresholds for random.uniform function (mean and max probability)

# Peer 2 Peer Functionality Simulation

def process_p2p_transfer(sender_id: str, recipient_phone: str, amount: float):
    print(f"P2P ENGINE: Transferring R{amount} from {sender_id} to {recipient_phone}")
    return f"Successfully sent R{amount} to {recipient_phone}"