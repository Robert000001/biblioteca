"""def creeaza_carte(id_carte, titlu, descriere, autor):
    erori = ""
    if id_carte <= 0:
        raise ValueError("Id invalid")
    if titlu.strip() == "":
        raise ValueError("Titlu invalid")
    if autor.strip() == "":
        raise ValueError("Autor invalidnu po")
    return {"id": id_carte,"titlu": titlu,"descriere": descriere,"autor": autor}

def get_id_carte(carte):
    return carte["id"]

def get_titlu(carte):
    return carte["titlu"]

def get_descriere(carte):
    return carte["descriere"]

def get_autor(carte):
    return carte["autor"]"""

class Carte:
    def __init__(self, id, titlu, descriere, autor):
        if id <= 0:
            raise ValueError("Id invalid")
        if titlu.strip() == "":
            raise ValueError("Titlu invalid")
        if autor.strip() == "":
            raise ValueError("Autor invalid")
        self.id = id
        self.titlu = titlu
        self.descriere = descriere
        self.autor = autor
        self.nr_inchirieri = 0

"""def creeaza_client(id_client, nume, cnp):
    if id_client <= 0:
        raise ValueError("Id invalid")
    if nume.strip() == "":
        raise ValueError("Nume invalid")
    if len(cnp) != 13 or not cnp.isdigit():
        raise ValueError("CNP invalid")

    return {"id": id_client,"nume": nume,"cnp": cnp}

def get_id_client(client):
    return client["id"]

def get_nume(client):
    return client["nume"]

def get_cnp(client):
     return client["cnp"]"""

class Client:
    def __init__(self, id, nume, cnp):
        if id <= 0:
            raise ValueError("Id invalid")
        if nume.strip() == "":
            raise ValueError("Nume invalid")
        if len(cnp) != 13 or not cnp.isdigit():
            raise ValueError("CNP invalid")
        self.id = id
        self.nume = nume
        self.cnp = cnp
        self.nr_inchirieri = 0

"""def creeaza_inchiriere(id_carte, id_client):
    if id_carte <= 0:
        raise ValueError("Id carte invalid")
    if id_client <= 0:
        raise ValueError("Id client invalid")
    return {"id_carte": id_carte, "id_client": id_client, "returnata": False}

def get_id_carte_inchiriere(inchiriere):
    return inchiriere["id_carte"]


def get_id_client_inchiriere(inchiriere):
    return inchiriere["id_client"]


def este_returnata(inchiriere):
    return inchiriere["returnata"]

def marcheaza_returnata(inchiriere):
    inchiriere["returnata"] = True"""

class Inchiriere:
    def __init__(self, id_carte, id_client):
        if id_carte <= 0:
            raise ValueError("Id ul cartii este invalid")
        if id_client <= 0:
            raise ValueError("Id ul cartii este invalid")
        self.id_carte = id_carte
        self.id_client = id_client
        self.returnata = False