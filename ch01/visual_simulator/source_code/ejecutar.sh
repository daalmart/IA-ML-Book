#!/bin/bash

echo "Creando entorno virtual..."
python3 -m venv venv

echo "Activando entorno virtual..."
source venv/bin/activate

echo "Instalando dependencias..."
python -m pip install --upgrade pip
pip install pygame-ce numpy pyinstaller
pip install pygame-menu --no-deps
pip install pyperclip typing-extensions


echo "Iniciando el simulador..."
python3 run.py
