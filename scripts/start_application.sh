#!/bin/bash

APP_DIR=/var/www/cloudagri_app

echo "Iniciando a aplicação CloudAgri com Gunicorn."

cd $APP_DIR
source venv/bin/activate

pkill -f 'gunicorn app:app'

nohup gunicorn -w 3 -b 0.0.0.0:8000 app:app > /dev/null 2>&1 &

echo "CloudAgri iniciado via Gunicorn na porta 8000."

deactivate