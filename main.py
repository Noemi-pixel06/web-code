from flask import Flask
import random

app = Flask(__name__)

facts_list = [
    "Más del 50% de los jóvenes dicen sentirse dependientes de su smartphone.",
    "Las redes sociales tienen aspectos positivos y negativos.",
    "La adicción tecnológica es una de las áreas más estudiadas hoy en día."
]

@app.route("/")
def hello_web():
    return "<p>Hola mundo! Esta es mi primera pagina en flask</p>" \
    "<p>Dato curioso:</p>" \
    "<a href='/datos'>Al azar</a>"

@app.route("/datos")
def datos():
    return f"<p>{random.choice¨[facts_list]}</p>"

app.run(debug=True)
