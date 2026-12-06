from domain import Carte, Client, Inchiriere
import repository
import random

def adauga_carte(carti, id_carte, titlu, descriere, autor):
    carte = Carte(id_carte, titlu, descriere, autor)
    repository.adauga_carte(carti,carte)

def sterge_carte(carti, id_carte):
    repository.sterge_carte(carti, id_carte)

def modifica_carte(carti, id_carte, titlu, descriere, autor):
    carte_noua = Carte(id_carte, titlu, descriere, autor)
    repository.modifica_carte(carti, carte_noua)

def lista_carti(carti):
    return repository.get_all_carti(carti)

def adauga_client(clienti, id_client, nume, cnp):
    client = Client(id_client, nume, cnp)
    repository.adauga_client(clienti, client)

def sterge_client(clienti, id_client):
    repository.sterge_client(clienti, id_client)

def modifica_client(clienti, id_client, nume, cnp):
    client_nou = Client(id_client, nume, cnp)
    repository.modifica_client(clienti, client_nou)

def lista_clienti(clienti):
    return repository.get_all_clienti(clienti)

def genereaza_carti(carti):
    titluri = ["Ion", "Baltagul", "Enigma Otiliei", "Morometii", "Maitreyi", "Ultima noapte de dragoste",
               "Padurea spanzuratilor", "Luceafarul", "Amintiri din copilarie", "Moara cu noroc"]
    descrieri = ["Roman", "Nuvela", "Poezie", "Povestiri", "Drama"]
    autori = ["Liviu Rebreanu", "Mihail Sadoveanu", "George Calinescu", "Marin Preda", "Mircea Eliade",
              "Camil Petrescu", "Mihai Eminescu", "Ion Creanga", "Ioan Slavici", "Ion Luca Caragiale"]

    adaugate = 0
    while adaugate < 10:
        id_carte = random.randint(1, 1000)
        if repository.cauta_carte_dupa_id(carti, id_carte) is None:
            adauga_carte(carti, id_carte, random.choice(titluri), random.choice(descrieri), random.choice(autori))
            adaugate += 1

def genereaza_clienti(clienti):
    prenume = ["Ana", "Dan", "Maria", "Ion", "Elena", "Andrei", "Ioana", "Mihai", "Cristina", "Alex"]
    nume = ["Popescu", "Ionescu", "Pop", "Georgescu", "Dumitru", "Stan", "Radu", "Munteanu", "Ilie", "Constantin"]

    adaugati = 0
    while adaugati < 10:
        id_client = random.randint(1, 1000)
        if repository.cauta_client_dupa_id(clienti, id_client) is None:
            cnp = str(random.randint(1, 8))
            for i in range(12):
                cnp = cnp + str(random.randint(0, 9))
            adauga_client(clienti, id_client, random.choice(prenume) + " " + random.choice(nume), cnp)
            adaugati += 1

def cauta_carti(carti, text):
    if text.strip() == "":
        raise ValueError("Text de cautare invalid")
    text = text.strip().lower()
    rezultat = []
    for carte in carti:
        if text in carte.titlu.lower() or text in carte.autor.lower():
            rezultat.append(carte)
    return rezultat

def cauta_clienti(clienti, text):
    if text.strip() == "":
        raise ValueError("Text de cautare invalid")
    text = text.strip().lower()
    rezultat = []
    for client in clienti:
        if text in client.nume.lower():
            rezultat.append(client)
    return rezultat

def inchiriaza_carte(carti, clienti, inchirieri, id_carte, id_client):
    carte = repository.cauta_carte_dupa_id(carti, id_carte)
    client = repository.cauta_client_dupa_id(clienti, id_client)
    if carte is None:
        raise ValueError("Nu exista nicio carte cu acest id!")
    if client is None:
        raise ValueError("Nu exista niciun client cu acest id!")
    if repository.cauta_inchiriere_activa(inchirieri, id_carte) is not None:
        raise ValueError("Cartea este deja inchiriata!")
    inchiriere = Inchiriere(id_carte, id_client)
    repository.adauga_inchiriere(inchirieri, inchiriere)
    carte.nr_inchirieri += 1
    client.nr_inchirieri += 1

def returneaza_carte(inchirieri, id_carte):
    repository.returneaza_inchiriere(inchirieri, id_carte)

def ordoneaza_dupa_numar(lista):
    for i in range(len(lista) - 1):
        for j in range(i + 1, len(lista)):
            if lista[i][1] < lista[j][1]:
                aux = lista[i]
                lista[i] = lista[j]
                lista[j] = aux

def ordoneaza_dupa_nume(lista):
    for i in range(len(lista) - 1):
        for j in range(i + 1, len(lista)):
            if lista[i][0].nume > lista[j][0].nume:
                aux = lista[i]
                lista[i] = lista[j]
                lista[j] = aux

def numar_inchirieri_active(inchirieri, id_client):
    numar = 0
    for inchiriere in inchirieri:
        if inchiriere.id_client == id_client and not inchiriere.returnata:
            numar += 1
    return numar

def raport_carti_inchiriate(carti, inchirieri):
    rezultat = []
    for carte in carti:
        if carte.nr_inchirieri > 0:
            rezultat.append([carte, carte.nr_inchirieri])
    ordoneaza_dupa_numar(rezultat)
    return rezultat

def raport_clienti_cu_carti(clienti, inchirieri, ordonare):
    if ordonare != "nume" and ordonare != "numar":
        raise ValueError("Ordonare invalida")
    rezultat = []
    for client in clienti:
        numar = numar_inchirieri_active(inchirieri, client.id)
        if numar > 0:
            rezultat.append([client, numar])
    if ordonare == "nume":
        ordoneaza_dupa_nume(rezultat)
    else:
        ordoneaza_dupa_numar(rezultat)
    return rezultat

def raport_clienti_activi(clienti, inchirieri):
    rezultat = []
    for client in clienti:
        if client.nr_inchirieri > 0:
            rezultat.append([client, client.nr_inchirieri])
    ordoneaza_dupa_numar(rezultat)
    cati = len(clienti) // 5
    if cati == 0:
        cati = 1
    return rezultat[:cati]

def niciodata_inchiriate(carti):
    rezultat = []
    for carte in carti:
        if carte.nr_inchirieri == 0:
            rezultat.append(carte)
    return rezultat

