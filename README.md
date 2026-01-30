# Imali Direct - Backend API (Mock Open Finance Solution)
2026 FinTech Summer School Hackathon | UCT Cortex Hub FinTech Lab

## 🌍 The Mission
Imali Direct is a trust-first, peer-to-peer (P2P) payment and savings platform designed to solve the "Mailbox Effect" in the Eastern Cape. By leveraging Open Finance, we turn dormant bank accounts into active tools for financial resilience.

## 🛠 Tech Stack & Architecture
Framework: FastAPI (Python)

Deployment: Publicly exposed via Ngrok for real-time frontend integration.

System Logic: Asynchronous background tasks for behavioral scoring and Mobile Network Operator rewards.

Data Design: Secure, consent-based API architecture (aligning with SARB Directive No. 2 of 2024).

## 🚀 Key Features (API Endpoints)
Behavioral Incentives: POST /v1/transaction with an action_type: save trigger that calculates a behavioral score and issues MNO rewards (Data/Airtime).

Peer-to-Peer Transfers: Optimized POST endpoints for low-friction digital cash movement.

Wallet Management: Real-time balance checks and simulated "Cash-In" (credit).

Compliance: Integrated consent-gate to ensure POPIA and FSCA compliance before data processing.

## 📊 Industrial Engineering Perspective
This backend isn't just a server; it's a System Optimizer.

Process Optimization: Reduces the friction and cost incurred of digital saving and money transfer.

ML Readiness: The modular logic is built to pipe transaction data into Machine Learning models for alternative credit scoring for credit elligibility.

Scalability: Containerization-ready design for deployment in fragmented infrastructure environments.

## 📖 Demo Link
Access the live Swagger UI: https://fawningly-vulnerable-trista.ngrok-free.dev/docs or http://localhost:8000/docs

## Setup Instructions
1. Clone the repo
2. Create a virtual environment: `python -m venv venv`
3. Activate venv: `.\venv\Scripts\activate`
4. Install dependencies: `pip install -r requirements.txt`
5. Run server: `python main.py` 
