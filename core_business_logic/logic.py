from models.savings_behaviour_algorithm import calculate_retention_score, process_p2p_transfer
from services.mno_service import trigger_mno_reward

def handle_save_action(user_id: str, amount: float, background_tasks):
    
    score = calculate_retention_score(user_id, amount) 

    if score > 0.7: # Example threshold - behavioural score for saving - predicting probability of saving
        background_tasks.add_task(trigger_mno_reward, user_id)
        reward_status = "Incentive Dispatched"
    else:
        reward_status = "Monitoring"

    return score, reward_status


def handle_send_action(user_id: str, phone_number: str, amount: float):
    return process_p2p_transfer(user_id, phone_number, amount)