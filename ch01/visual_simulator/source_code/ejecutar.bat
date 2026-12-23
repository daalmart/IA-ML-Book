@echo off
echo Creando entorno virtual e instalando dependencias...
python -m venv venv
call venv\Scripts\activate
pip install -r requirements.txt
echo Iniciando el simulador...
python run.py
pause
