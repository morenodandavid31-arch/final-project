#!/bin/bash
# Shell script to start the chatbot on macOS/Linux

echo "Activating virtual environment..."
source venv/bin/activate

echo "Starting Streamlit app..."
streamlit run app.py
