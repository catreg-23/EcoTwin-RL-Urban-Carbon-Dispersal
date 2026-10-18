# EcoTwin: Reinforcement Learning for Urban Carbon Dispersal

End-to-end project structure for SUMO + TraCI + Gymnasium + Ray RLlib PPO + localized carbon model + FastAPI/WebSockets + React/Vite dashboard.

## Run
Backend from project root:
```powershell
.\venv\Scripts\Activate.ps1
uvicorn backend.api.main:app --reload
```
Frontend in a second terminal:
```powershell
cd frontend
npm install
npm run dev
```
Frontend: http://localhost:5173
Backend: http://localhost:8000

Replace the SUMO network/routes and RL scaffolds with your project's full experimental implementations before running real PPO/SUMO training.
