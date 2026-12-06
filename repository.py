def cauta_carte_dupa_id(carti,id_carte):
    for carte in carti:
        if carte.id == id_carte:
            return carte
    return None

def adauga_carte(carti, carte):
    if cauta_carte_dupa_id(carti,carte.id) is not None:
        raise ValueError("Exista deja o carte cu acest id")
    carti.append(carte)

def sterge_carte(carti, id_carte):
    carte = cauta_carte_dupa_id(carti, id_carte)
    if carte is None:
        raise ValueError("Nu exista nicio carte cu acest id!")
    carti.remove(carte)

def modifica_carte(carti, carte_noua):
    for i in range(len(carti)):
        if carti[i].id == carte_noua.id:
            carti[i] = carte_noua
            return
    raise ValueError("Nu exista nicio carte cu caest id")

def get_all_carti(carti):
    return carti

def cauta_client_dupa_id(clienti, id_client):
    for client in clienti:
        if client.id == id_client:
            return client
    return None

def adauga_client(clienti, client):
    if cauta_client_dupa_id(clienti, client.id) is not None:
        raise ValueError("Exista deja un client cu acest id")
    clienti.append(client)

def sterge_client(clienti, id_client):
    client = cauta_client_dupa_id(clienti, id_client)
    if client is None:
        raise ValueError("Nu exista niciun client cu acest id")
    clienti.remove(client)

def modifica_client(clienti, client_nou):
    for i in range(len(clienti)):
        if clienti[i].id == client_nou.id:
            clienti[i] = client_nou
            return
    raise ValueError("Nu exista niciun client cu acest id")

def get_all_clienti(clienti):
    return clienti

def cauta_inchiriere_activa(inchirieri, id_carte):
    for inchiriere in inchirieri:
        if inchiriere.id_carte == id_carte and not inchiriere.returnata:
            return inchiriere
    return None

def adauga_inchiriere(inchirieri, inchiriere):
    inchirieri.append(inchiriere)

def returneaza_inchiriere(inchirieri, id_carte):
    inchiriere = cauta_inchiriere_activa(inchirieri, id_carte)
    if inchiriere is None:
        raise ValueError("Cartea nu este inchiriata!")
    inchiriere.returnata = True

def get_all_inchirieri(inchirieri):
    return inchirieri




