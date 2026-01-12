@echo off
REM Batch script to start the chatbot on Windows

echo Activating virtual environment...
call venv\Scripts\activate.bat

echo Starting Streamlit app...
streamlit run app.py

pause
