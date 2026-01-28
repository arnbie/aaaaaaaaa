import time
from utils import llegeix_diccionari, llegeix_crossword, imprimeix_crossword, construeix_restriccions
from utils_B import detecta_variables
from backtracking_fc import backtracking_fc

def main():
    diccionari = llegeix_diccionari("MaterialsPractica/diccionari_CB_v3.txt")
    tauler = llegeix_crossword("MaterialsPractica/crossword_CB_v3.txt")

    print("Tauler:")
    imprimeix_crossword(tauler)

    LVNA = detecta_variables(tauler, diccionari)
    R = construeix_restriccions(LVNA)

    print(f"S'han trobat {len(LVNA)} variables.")
    print(f"S'han trobat {len(R)} restriccions.\n")

    #calcul de l'espai de solucions que ens faltava
    espai_de_solucions = 1
    for var in LVNA:
        paraules_posibles = len([p for p in diccionari if len(p) == var.llargada])
        espai_de_solucions *= paraules_posibles

    print(f"Espai de solucions: {espai_de_solucions}")

    inici = time.time()
    solucio = backtracking_fc([], LVNA, R)
    fi = time.time()
    temps_total = fi - inici

    if solucio:
        print("Solució trobada amb Forward Checking:\n")
        for var, paraula in solucio:
            print(f"{var}: {paraula}")
    else:
        print("No s'ha trobat cap solució.")
    print(f"\nTemps d'execució: {temps_total:.2f} segons")

if __name__ == "__main__":
    main()
