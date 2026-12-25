@echo off
cd /d "%~dp0"
if not exist venv py -3.12 -m venv venv
if not exist venv\Scripts\activate.bat goto fail
call venv\Scripts\activate.bat
python -m pip install -r requirements.txt
if errorlevel 1 goto fail
if not exist .env (
  copy .env.example .env >nul
  echo Add your keys in Notepad, save, then close it.
  notepad .env
)
start "" cmd /c "timeout /t 6 >nul & start http://127.0.0.1:8000"
python manage.py runserver
pause
exit /b
:fail
echo Setup failed. Copy the error above and ask for help.
pause
