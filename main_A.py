import time
from utils import llegeix_diccionari ,llegeix_crossword, construeix_restriccions, imprimeix_crossword
from utils_B import detecta_variables
from ac3 import ac3
from backtracking_fc_mrv import backtracking_fc_mrv

def main():
    diccionari = llegeix_diccionari("MaterialsPractica/diccionari_A.txt")
    tauler = llegeix_crossword("MaterialsPractica/crossword_A.txt")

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

    print(f"Tamany de l'espai de solucions inicial: {espai_de_solucions}")

    """
    inici = time.time()
    solucio = backtracking_fc([], LVNA, R)
    fi = time.time()
    temps_total = fi - inici
    """
    # 3. OPTIMITZACIÓ CLAU PER A LA PART A: Arc Consistency inicial [cite: 68, 69]
    inici_ac3 = time.time()
    ac3(LVNA, R)
    fi_ac3 = time.time()
    print(f"AC-3 finalitzat en {fi_ac3 - inici_ac3:.2f}s")

    # 4. Iniciar cerca amb Backtracking + FC + MRV [cite: 53, 69]
    inici_bt = time.time()
    solucio = backtracking_fc_mrv([], LVNA, R)
    fi_bt = time.time()
    temps_total = fi_bt - inici_bt

    if solucio:
        print("Solució trobada amb Forward Checking:\n")
        for var, paraula in solucio:
            print(f"{var}: {paraula}")
    else:
        print("No s'ha trobat cap solució.")
    print(f"\nTemps d'execució: {temps_total:.2f} segons")

if __name__ == "__main__":
    main()
