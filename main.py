import teste
import ui
import controller

def main():
    teste.ruleaza_teste()
    print("Toate testele au trecut")

    carti = []
    clienti = []
    inchirieri = []
    controller.genereaza_carti(carti)
    controller.genereaza_clienti(clienti)
    ui.ruleaza(carti, clienti, inchirieri)

main()