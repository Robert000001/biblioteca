import controller

def afiseaza_meniu():
    print("========= Biblioteaca =========")
    print("1. Adauga carte")
    print("2. Sterge carte")
    print("3. Modifica carte")
    print("4. Lista carti")
    print("5. Adauga client")
    print("6. Sterge client")
    print("7. Modifica client")
    print("8. Lista clienti")
    print("9. Cauta carte")
    print("10. Cauta client")
    print("11. Inchiriaza carte")
    print("12. Returneaza carte")
    print("13. Cele mai inchiriate carti")
    print("14. Clienti cu carti inchiriate")
    print("15. Cei mai activi clienti (20%)")
    print("0. Iesire")

def citeste_int(mesaj):
    text = input(mesaj)
    if not text.isdigit():
        raise ValueError("Id invalid! Trebuie sa fie un numar intreg")
    return int(text)

def ui_adauga_carte(carti):
    id_carte = citeste_int("Id: ")
    titlu = input("Titlu: ")
    descriere = input("Descriere: ")
    autor = input("Autor: ")
    controller.adauga_carte(carti, id_carte, titlu, descriere, autor)
    print("Carte adaugata cu succes")

def ui_sterge_carte(carti):
    id_carte = citeste_int("Id-ul cartii de sters: ")
    controller.sterge_carte(carti, id_carte)
    print("Carte stearsa cu succes")

def ui_modifica_carte(carti):
    id_carte = citeste_int("Id-ul cartii de modificat: ")
    titlu = input("Titlu nou: ")
    descriere = input("Descriere noua: ")
    autor = input("Autor nou: ")
    controller.modifica_carte(carti, id_carte, titlu, descriere, autor)
    print("Carte modificata cu succes!")

def ui_lista_carti(carti):
    lista = controller.lista_carti(carti)
    if len(lista) == 0:
        print("Nu exista carti.")
    for carte in lista:
        print(f"{carte.id}. {carte.titlu} - {carte.autor} ({carte.descriere})")

def ui_adauga_client(clienti):
    id_client = citeste_int("Id: ")
    nume = input("Nume: ")
    cnp = input("CNP: ")
    controller.adauga_client(clienti, id_client, nume, cnp)
    print("Client adaugat cu succes!")

def ui_sterge_client(clienti):
    id_client = citeste_int("Id-ul clientului de sters: ")
    controller.sterge_client(clienti, id_client)
    print("Client sters cu succes!")

def ui_modifica_client(clienti):
    id_client = citeste_int("Id-ul clientului de modificat: ")
    nume = input("Nume nou: ")
    cnp = input("CNP nou: ")
    controller.modifica_client(clienti, id_client, nume, cnp)
    print("Client modificat cu succes!")

def ui_lista_clienti(clienti):
    lista = controller.lista_clienti(clienti)
    if len(lista) == 0:
        print("Nu exista clienti.")
    for client in lista:
        print(f"{client.id}. {client.nume} (CNP: {client.cnp})")

def ui_cauta_carti(carti):
    text = input("Text cautat (titlu sau autor): ")
    gasite = controller.cauta_carti(carti, text)
    if len(gasite) == 0:
        print("Nu s-a gasit nicio carte.")
    for carte in gasite:
        print(f"{carte.id}. {carte.titlu} - {carte.autor} ({carte.descriere})")


def ui_cauta_clienti(clienti):
    text = input("Nume cautat: ")
    gasiti = controller.cauta_clienti(clienti, text)
    if len(gasiti) == 0:
        print("Nu s-a gasit niciun client.")
    for client in gasiti:
        print(f"{client.id}. {client.nume} (CNP: {client.cnp})")


def ui_inchiriaza_carte(carti, clienti, inchirieri):
    id_carte = citeste_int("Id-ul cartii de inchiriat: ")
    id_client = citeste_int("Id-ul clientului: ")
    controller.inchiriaza_carte(carti, clienti, inchirieri, id_carte, id_client)
    print("Carte inchiriata cu succes!")


def ui_returneaza_carte(inchirieri):
    id_carte = citeste_int("Id-ul cartii de returnat: ")
    controller.returneaza_carte(inchirieri, id_carte)
    print("Carte returnata cu succes!")

def ui_raport_carti(carti, inchirieri):
    rezultat = controller.raport_carti_inchiriate(carti, inchirieri)
    if len(rezultat) == 0:
        print("Nicio carte nu a fost inchiriata.")
    for pereche in rezultat:
        carte = pereche[0]
        print(f"{carte.titlu} - {carte.autor}: inchiriata de {pereche[1]} ori")

def ui_raport_clienti(clienti, inchirieri):
    ordonare = input("Ordonare (nume/numar): ")
    rezultat = controller.raport_clienti_cu_carti(clienti, inchirieri, ordonare)
    if len(rezultat) == 0:
        print("Niciun client nu are carti inchiriate.")
    for pereche in rezultat:
        client = pereche[0]
        print(f"{client.id}. {client.nume}: {pereche[1]} carti")

def ui_raport_activi(clienti, inchirieri):
    rezultat = controller.raport_clienti_activi(clienti, inchirieri)
    if len(rezultat) == 0:
        print("Nu exista clienti activi.")
    for pereche in rezultat:
        client = pereche[0]
        print(f"{client.id}. {client.nume}: {pereche[1]} inchirieri")
def ui_niciodata_inchiri

def ruleaza(carti, clienti, inchirieri):
    while True:
        afiseaza_meniu()
        optiune = input("Optiune: ")
        if optiune == "0":
            print("La revedere!")
            return
        try:
            if optiune == "1":
                ui_adauga_carte(carti)
            elif optiune == "2":
                ui_sterge_carte(carti)
            elif optiune == "3":
                ui_modifica_carte(carti)
            elif optiune == "4":
                ui_lista_carti(carti)
            elif optiune == "5":
                ui_adauga_client(clienti)
            elif optiune == "6":
                ui_sterge_client(clienti)
            elif optiune == "7":
                ui_modifica_client(clienti)
            elif optiune == "8":
                ui_lista_clienti(clienti)
            elif optiune == "9":
                ui_cauta_carti(carti)
            elif optiune == "10":
                ui_cauta_clienti(clienti)
            elif optiune == "11":
                ui_inchiriaza_carte(carti, clienti, inchirieri)
            elif optiune == "12":
                ui_returneaza_carte(inchirieri)
            elif optiune == "13":
                ui_raport_carti(carti, inchirieri)
            elif optiune == "14":
                ui_raport_clienti(clienti, inchirieri)
            elif optiune == "15":
                ui_raport_activi(clienti, inchirieri)
            elif optiune == "16":

            else:
                print("Optiune invalida!")
        except ValueError as erori:
            print(erori)



