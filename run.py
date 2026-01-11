import pandas as pd
from flask import Flask, jsonify, redirect, request
from games import Json

app = Flask(__name__)


            
@app.get("/")
def indices():
    return Json.indices()

@app.route("/all")
def primeraPag():
    return redirect("/all/0")


@app.get("/all/<pag>")
def all(pag):
    return Json.todos(int(pag))

@app.route("/so")
def SOPag():
    return redirect("/so/win/1")

@app.get("/so/<sistem>/<pag>")
def sistemaOp(sistem, pag):
    sistemas = ['win', 'mac', 'linux']
    if not sistem in sistemas:
        return {'No se reconoce como un Sistema operativo'}, 401
    
    return Json.sistO(sistem, int(pag))

@app.route("/rating")
def ratingPag():
    return redirect("/rating/Very Positive/1")

@app.get("/rating/<rate>/<pag>")
def gameRate(rate, pag):
    return Json.rating(rate, int(pag))

@app.route("/steam_deck")
def steamDeckPag():
    return redirect("/steam_deck/1")

@app.get("/steam_deck/<pag>")
def inSteamDeck(pag):
    return Json.steamDeck(int(pag))

@app.route("/bajada")
def bajadaPag():
    return redirect("/bajada/1")

@app.get("/bajada/<pag>")
def bajadaPrecio(pag):
    return Json.bajadaPrecio(int(pag))

@app.route("/worldPremier")
def esteAnioPag():
    return redirect("/worldPremier/1")

@app.get("/worldPremier/<pag>")
def esteAnio(pag):
    return Json.esteAnio(int(pag))

@app.route("/positiveRatio")
def positivePag():
    return redirect("/positiveRatio/1")

@app.get("/positiveRatio/<pag>")
def positiveRat(pag):
    return Json.positiveRatio(int(pag))

@app.route("/porNombre")
def nameDefault():
    return redirect("/porNombre/METAL SLUG 3")

@app.get("/porNombre/<name>")
def busqPorNombre(name):     
    return Json.busqNombre(name) 

@app.post("/aniadir")
def aniadirEntrada():
    data = request.get_json()

    return Json.aniadirContenido(data)

@app.delete("/borrar/<name>")
def borrarEntrada(name):
    return Json.eliminarContenido(name)



if __name__ == "__main__":
    app.run(host='0.0.0.0', port=8000, debug=True)

