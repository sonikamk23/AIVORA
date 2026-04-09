@echo off
echo Installing dependencies...
pip install -r requirements.txt

echo.
echo Dependencies installed! Starting the application...
echo.
echo Opening http://localhost:5000 in your browser...

python app.py
pause
