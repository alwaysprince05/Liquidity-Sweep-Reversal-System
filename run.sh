#!/bin/bash
echo "Starting Liquidity Sweep Reversal Dashboard..."

# Start Backend
echo "Starting FastAPI Backend..."
source venv/bin/activate
cd backend
python -m uvicorn app:app --host 0.0.0.0 --port 8000 --reload &
BACKEND_PID=$!

# Start Frontend
echo "Starting Vite Frontend..."
cd ../frontend
npm run dev &
FRONTEND_PID=$!

# Handle shutdown
trap "kill $BACKEND_PID $FRONTEND_PID; exit" SIGINT SIGTERM

echo "Dashboard running! Backend on port 8000. Frontend usually on port 5173."
echo "Press Ctrl+C to stop."
wait
