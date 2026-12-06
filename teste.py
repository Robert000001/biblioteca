import repository
import controller
from domain import Carte, Client, Inchiriere

def test_creeaza_carte():
    carte = Carte(1, "Ion", "Roman", "Liviu Rebreanu")
    assert carte.id == 1
    assert carte.titlu == "Ion"
    assert carte.descriere == "Roman"
    assert carte.autor == "Liviu Rebreanu"

    for date in [(0, "Ion", "Roman", "Liviu Rebreanu"),
                 (-5, "Ion", "Roman", "Liviu Rebreanu"),
                 (1, "", "Roman", "Liviu Rebreanu"),
                 (1, "Ion", "Roman", "   ")]:
        try:
            Carte(*date)
            assert False
        except ValueError:
            assert True

    try:
        Carte(0, "", "Roman", "")
        assert False
    except ValueError as eroare:
        assert str(eroare) == "Id invalid"

def test_creeaza_client():
    client = Client(1, "Ana Pop", "1234567890123")
    assert client.id == 1
    assert client.nume == "Ana Pop"
    assert client.cnp == "1234567890123"

    for date in [(0, "Ana", "1234567890123"),
                 (1, "", "1234567890123"),
                 (1, "   ", "1234567890123"),
                 (1, "Ana", "123"),
                 (1, "Ana", "12345678901ab")]:
        try:
            Client(*date)
            assert False
        except ValueError:
            assert True

def test_creeaza_inchiriere():
    inchiriere = Inchiriere(1, 2)
    assert inchiriere.id_carte == 1
    assert inchiriere.id_client == 2
    assert inchiriere.returnata is False
    inchiriere.returnata = True
    assert inchiriere.returnata is True

    for date in [(0, 2), (1, 0)]:
        try:
            Inchiriere(*date)
            assert False
        except ValueError:
            assert True

def test_repo_carti():
    carti = []
    c1 = Carte(1, "Ion", "Roman", "Liviu Rebreanu")
    c2 = Carte(2, "Enigma Otiliei", "Roman", "George Calinescu")

    repository.adauga_carte(carti, c1)
    repository.adauga_carte(carti, c2)
    assert len(repository.get_all_carti(carti)) == 2
    try:
        repository.adauga_carte(carti, c1)
        assert False
    except ValueError:
        assert True

    assert repository.cauta_carte_dupa_id(carti, 2) == c2
    assert repository.cauta_carte_dupa_id(carti, 99) is None

    repository.modifica_carte(carti, Carte(1, "Ion v2", "Nou", "Liviu Rebreanu"))
    assert repository.cauta_carte_dupa_id(carti, 1).titlu == "Ion v2"
    try:
        repository.modifica_carte(carti, Carte(99, "X", "Y", "Z"))
        assert False
    except ValueError:
        assert True

    repository.sterge_carte(carti, 1)
    assert len(carti) == 1
    assert repository.cauta_carte_dupa_id(carti, 1) is None
    try:
        repository.sterge_carte(carti, 1)
        assert False
    except ValueError:
        assert True

def test_rapoarte():
    carti = [Carte(1, "Ion", "Roman", "Liviu Rebreanu"),
             Carte(2, "Enigma Otiliei", "Roman", "George Calinescu"),
             Carte(3, "Moara cu noroc", "Nuvela", "Ioan Slavici")]
    clienti = [Client(1, "Maria Pop", "1111111111111"),
               Client(2, "Ana Ionescu", "2222222222222"),
               Client(3, "Dan Alexe", "3333333333333"),
               Client(4, "Radu Ban", "4444444444444"),
               Client(5, "Eva Munteanu", "5555555555555")]
    inchirieri = []
    controller.inchiriaza_carte(carti, clienti, inchirieri, 1, 1)
    controller.returneaza_carte(inchirieri, 1)
    controller.inchiriaza_carte(carti, clienti, inchirieri, 2, 1)
    controller.inchiriaza_carte(carti, clienti, inchirieri, 1, 2)
    controller.returneaza_carte(inchirieri, 1)
    controller.inchiriaza_carte(carti, clienti, inchirieri, 1, 3)
    controller.inchiriaza_carte(carti, clienti, inchirieri, 3, 1)

    assert carti[0].nr_inchirieri == 3
    assert clienti[0].nr_inchirieri == 3

    # F13
    r = controller.raport_carti_inchiriate(carti, inchirieri)
    assert len(r) == 3
    assert r[0][0].id == 1
    assert r[0][1] == 3

    # F14
    r = controller.raport_clienti_cu_carti(clienti, inchirieri, "nume")
    assert len(r) == 2
    assert r[0][0].id == 3
    r = controller.raport_clienti_cu_carti(clienti, inchirieri, "numar")
    assert r[0][0].id == 1
    assert r[0][1] == 2
    try:
        controller.raport_clienti_cu_carti(clienti, inchirieri, "altceva")
        assert False
    except ValueError:
        assert True

    # F15
    r = controller.raport_clienti_activi(clienti, inchirieri)
    assert len(r) == 1
    assert r[0][0].id == 1
    assert r[0][1] == 3

def ruleaza_teste():
    test_creeaza_carte()
    test_creeaza_client()
    test_creeaza_inchiriere()
    test_repo_carti()
    test_rapoarte()