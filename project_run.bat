@echo off
echo ==========================================
echo UPI FRAUD DETECTION PROJECT SETUP
echo ==========================================
echo.

REM -------------------------------
REM Step 0: Check Python
REM -------------------------------
python --version
IF ERRORLEVEL 1 (
    echo Python is not installed or not in PATH
    pause
    exit /b
)

echo Python detected successfully
echo.

REM -------------------------------
REM Step 1: Upgrade pip
REM -------------------------------
echo Upgrading pip...
python -m pip install --upgrade pip
echo.

REM -------------------------------
REM Step 2: Install required packages
REM -------------------------------
echo Installing required Python packages...
pip install ^
Flask==3.1.2 ^
flask-cors==6.0.2 ^
Flask-Login==0.6.3 ^
Flask-SQLAlchemy==3.1.1 ^
numpy==1.23.5 ^
pandas==1.5.3 ^
scikit-learn==1.2.2 ^
scipy==1.12.0 ^
joblib==1.5.3 ^
matplotlib==3.10.8 ^
seaborn==0.13.2 ^
tensorflow==2.8.0 ^
keras==2.8.0

echo.
echo All packages installed successfully
echo.

REM -------------------------------
REM Step 3: Train the ML model
REM -------------------------------
echo Running model training...
python train_model.py
IF ERRORLEVEL 1 (
    echo Error occurred during model training
    pause
    exit /b
)
echo Model training completed
echo.

REM -------------------------------
REM Step 4: Generate graphs
REM -------------------------------
echo Generating training & evaluation graphs...
python plot_graphs.py
IF ERRORLEVEL 1 (
    echo Error occurred while generating graphs
    pause
    exit /b
)
echo Graphs generated successfully
echo.

REM -------------------------------
REM Step 5: Start Flask application
REM -------------------------------
echo Starting Flask application...
echo Open browser and go to http://127.0.0.1:5000
echo.
python app.py

pause
