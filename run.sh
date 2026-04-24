#!/bin/bash
# RAP BATTLE AI - Launch Script
# ============================
# Runs the FastAPI backend and opens the React UI

echo "🚀 Starting RAP BATTLE AI..."

# Set working directory
cd "$(dirname "$0")"

# Install dependencies if needed
if [ ! -d "venv" ] && [ ! -d ".venv" ]; then
    echo "📦 Installing dependencies..."
    pip install -r requirements.txt
fi

# Create necessary directories
mkdir -p data/beats data/knowledge cache

# Start backend server in background
echo "🎤 Starting backend server..."
python -m rap_battle_ai.main &
BACKEND_PID=$!

# Wait for backend to start
sleep 3

# Open UI in browser
if command -v xdg-open &> /dev/null; then
    echo "🌐 Opening UI in browser..."
    xdg-open http://localhost:5173
elif command -v open &> /dev/null; then
    open http://localhost:5173
fi

# Show URLs
echo ""
echo "✅ RAP BATTLE AI is running!"
echo "   Frontend:  http://localhost:5173"
echo "   Backend:   http://localhost:8000"
echo "   API Docs:  http://localhost:8000/docs"
echo ""
echo "Press Ctrl+C to stop"
echo ""

# Wait for interrupt
trap "kill $BACKEND_PID 2>/dev/null; exit" INT TERM

wait