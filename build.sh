#!/usr/bin/env bash

# Instala dependencias
pip install -r requirements.txt

# Recoge archivos estáticos
python manage.py collectstatic --noinput

# Ejecuta migraciones
python manage.py migrate
