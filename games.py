from pymongo import MongoClient
from datetime import date, datetime


class Json:
    dataset = MongoClient("mongodb://localhost:27017/")["Steam"]["Review"]

    def paginacion(pag):
        aux = 0
        if pag != 0:
            aux = 50 * (pag - 1)
        return aux
    
    @classmethod
    def indices(cls):
        indices = cls.dataset.find_one()
        return list(indices.keys())

    @classmethod
    def todos(cls, pag):
        aux = Json.paginacion(pag)
        all = list(cls.dataset.find({},{"_id": 0}).skip(aux).limit(50))
        return all
    
    @classmethod
    def sistO(cls, sistemaOp, pag):
        aux = Json.paginacion(pag)
        busqueda = list(cls.dataset.find({sistemaOp: True},{"_id": 0}).skip(aux).limit(50))
        return busqueda
    
    @classmethod
    def rating(cls, rate, pag):
        aux = Json.paginacion(pag)
        busqueda = list(cls.dataset.find({'rating': rate},{"_id": 0}).skip(aux).limit(50))
        return busqueda
    
    @classmethod
    def steamDeck(cls, pag):
        aux = Json.paginacion(pag)
        busqueda = list(cls.dataset.find({'steam_deck': True},{"_id": 0}).skip(aux).limit(50))
        return busqueda
    
    @classmethod
    def bajadaPrecio(cls, pag):
        aux = Json.paginacion(pag)
        
        busqueda = list(cls.dataset.find({'price_final' : {"$lt" : '$price_original'}},{"_id": 0}).skip(aux).limit(50))
        return busqueda
    
    @classmethod
    def esteAnio(cls, pag):
        aux = Json.paginacion(pag)
        hoy = date.today()
        
        inicoAnio = datetime(hoy.year,1,1)
        finalAnio = datetime(hoy.year+1,1,1)
        
        busqueda = list(cls.dataset.find(
                {'date_release' : {
                    "$gte" : inicoAnio,
                    "$lt": finalAnio
                }},{"_id": 0}).skip(aux).limit(50))
        return busqueda
   
    @classmethod
    def positiveRatio(cls, pag):
        aux = Json.paginacion(pag)
        
        busqueda = list(cls.dataset.find(
                {'positive_ratio' : {
                    "$gte" : 85
                }},{"_id": 0}).skip(aux).limit(50))
        return busqueda

    @classmethod
    def busqNombre(cls, nombre):
        busqueda = list(cls.dataset.find({'title' : nombre },{"_id": 0}))
        return busqueda
    
    @classmethod
    def aniadirContenido(cls,contenido):
        busqueda = cls.dataset.insert_one(contenido)
        return {"message": "Inserted successfully"}, 201
    
    @classmethod
    def eliminarContenido(cls,contenido):
        filtro = {"title": contenido}
        busqueda = cls.dataset.delete_many(filtro)
        return {"message": "Delete successfully"}, 201
    