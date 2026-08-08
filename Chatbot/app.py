from flask import Flask, render_template, request, jsonify

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

import unidecode
import requests

app = Flask(__name__)
TMDB_API_KEY = "2777ea09c75efd22fb7a09baa9e9fcef"
# ROTA PRINCIPAL
@app.route("/")
def index():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():

    pergunta_usuario = request.json["mensagem"]

    url = f"https://api.themoviedb.org/3/search/movie?api_key={TMDB_API_KEY}&query={pergunta_usuario}&language=pt-BR"
    resposta_api = requests.get(url)

    dados = resposta_api.json()

    if dados["results"]:

        filme = dados["results"][0]
        if filme["poster_path"]:

            imagem = (
              "https://image.tmdb.org/t/p/w500"
               + filme["poster_path"]
          )

        resposta = f"""
        Filme encontrado:
        {filme['title']}

        Nota: {filme['vote_average']}

        Sinopse:
        {filme['overview']}
        """

    else:

        resposta = "Nenhum filme encontrado."
        imagem = ""
    return jsonify({
        "resposta": resposta
    })

if __name__ == "__main__":
    app.run(debug=True)