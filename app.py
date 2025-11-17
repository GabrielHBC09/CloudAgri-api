from flask import Flask, jsonify
import os

app = Flask(__name__)

DB_HOST = os.environ.get('DB_HOST', 'localhost')
DB_STATUS = f"Conectado ao RDS PostgreSQL em: {DB_HOST} (Simulado)"


def calcular_custo_total_os(valor_pecas, horas_trabalhadas, taxa_hora=50.00):
    if valor_pecas < 0 or horas_trabalhadas < 0:
        raise ValueError("Valores de peças e horas não podem ser negativos.")

    custo_mao_obra = horas_trabalhadas * taxa_hora
    custo_total = valor_pecas + custo_mao_obra
    return round(custo_total, 2)


@app.route('/')
def home():
    return jsonify({
        "status": "online",
        "service": "CloudAgri API",
        "db_connection": DB_STATUS,
        "environment": os.environ.get('FLASK_ENV', 'development')
    })


@app.route('/api/os/calcular/<float:pecas>/<int:horas>')
def calcular_os_endpoint(pecas, horas):
    try:
        custo = calcular_custo_total_os(pecas, horas)
        return jsonify({
            "mensagem": "Cálculo realizado com sucesso.",
            "detalhe": {
                "custo_pecas": pecas,
                "horas_servico": horas,
                "taxa_hora": 50.00,
                "custo_total_final": custo
            }
        })
    except ValueError as e:
        return jsonify({"erro": str(e)}), 400


if __name__ == '__main__':
    port = int(os.environ.get("PORT", 5000))
    app.run(host='0.0.0.0', port=port)
