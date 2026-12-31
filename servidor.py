from flask import Flask, request, jsonify
from datetime import datetime

app = Flask(__name__)
dispositivos = {}

@app.route("/enviar", methods=["POST"])
def enviar():
    dados = request.get_json()

    if not dados or "id" not in dados:
        return jsonify({"erro": "Dados invalidos"}), 400

    dispositivos[dados["id"]] = {
        "dados": dados,
        "atualizacao": datetime.now().strftime("%H:%M:%S")
    }

    return jsonify({"status": "recebido"})

@app.route("/")
def painel():
    return """
    <h1>CP - Painel</h1>
    <div id="dados">Carregando...</div>
    <script>
    async function atualizar() {
        let resposta = await fetch('/dispositivos');
        let dados = await resposta.json();
        document.getElementById('dados').innerHTML =
        dados.map(d => '<pre>' + JSON.stringify(d,null,2) + '</pre>').join('');
    }
    atualizar();
    setInterval(atualizar, 5000);
    </script>
    """

@app.route("/dispositivos")
def listar():
    return jsonify(list(dispositivos.values()))

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000)
