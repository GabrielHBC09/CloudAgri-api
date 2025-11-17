#!/bin/bash

APP_DIR=/var/www/cloudagri_app

echo "Iniciando instalação de dependências."

cd $APP_DIR || { echo "Erro: Diretório de aplicação não encontrado."; exit 1; }

python3 -m venv venv || { echo "Erro ao criar venv"; exit 1; }
source venv/bin/activate

pip install -r requirements.txt || { echo "Erro ao instalar dependências"; exit 1; }

python3 -m unittest tests.test_os_calculo || { echo "ERRO: Testes Unitários falharam! Abortando deploy."; exit 1; }

deactivate

echo "Instalação e testes de CI concluídos com sucesso."