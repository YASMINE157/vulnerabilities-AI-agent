# OT/ICS Vulnerability Intelligence Agent

A Python-based AI agent that automatically fetches, filters, and analyzes new CVEs to identify threats specific to Operational Technology (OT) and Industrial Control Systems (ICS).

## Architecture & Logic
The system is built with a modular pipeline to ensure efficiency and scalability:
1. **Data Pipeline:** Polling the NVD API 2.0 every 10 minutes for new vulnerabilities using time-based filtering.
2. **Keyword Filtering:** A pre-LLM gate that checks for OT-specific terms (SCADA, PLC, Modbus, etc.) to optimize performance.
3. **AI Reasoning:** Using an LLM (GPT-Neo) to perform specialized risk analysis, focusing on physical impacts like production downtime or equipment damage.
4. **Live Dashboard:** A Streamlit interface that reads the processed JSON and displays threats in real-time.

## 🚀 How to Run

### 1. Installation
Clone the repository and install the required libraries:
```bash
pip install -r requirements.txt
```
2. Run the Backend Agent
This will start the 10-minute polling cycle:
```bash
python main.py
```
3. Start the Dashboard
Open a new terminal and run:
```bash
streamlit run dashboard/app.py
```
Prompt Strategy
The AI agent is instructed to act as an ICS Security Expert. The prompt focuses on:

Identifying the specific industrial component affected.

Explaining the "Physical Risk" (e.g., loss of control, safety hazards).

Eliminating generic IT boilerplate text.

📁 Project Structure
main.py: The orchestrator that manages the timing and execution.

agent/: Contains the logic for fetching, filtering, and AI analysis.

dashboard/: The Streamlit frontend code.


output/: Storage for the generated cve_results.json.
