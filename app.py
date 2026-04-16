from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route('/imc', methods=['GET'])
def calcular_imc():
    try:
        # Obtenemos el peso (en kg) y la altura (en metros)
        peso = float(request.args.get('peso'))
        altura = float(request.args.get('altura'))
        
        # Calculamos el IMC: peso dividido por la altura al cuadrado
        imc = peso / (altura ** 2)
        
        # Clasificamos el resultado
        if imc < 18.5:
            categoria = "Bajo peso"
        elif 18.5 <= imc <= 24.9:
            categoria = "Peso normal"
        elif 25.0 <= imc <= 29.9:
            categoria = "Sobrepeso"
        else:
            categoria = "Obesidad"

        return jsonify({
            "peso_kg": peso,
            "altura_m": altura,
            "imc": round(imc, 2),
            "categoria": categoria
        })
    except (TypeError, ValueError, ZeroDivisionError):
        return jsonify({"error": "Parámetros inválidos. Usa 'peso' (en kg) y 'altura' (en metros)."}), 400

if __name__ == '__main__':
    # Usamos 0.0.0.0 para que funcione bien dentro de Docker
    app.run(host='0.0.0.0', port=5000, debug=True)
