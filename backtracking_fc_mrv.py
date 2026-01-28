from model import Variable, satisfaRestriccions
from forward_checking import forward_checking

def backtracking_fc_mrv(LVA, LVNA, R):
    if len(LVNA) == 0:
        return LVA

    #MRV
    var = min(LVNA, key=lambda v: len(v.domini))
    #evitar repetir paraula
    for value in var.domini:
        if any(value == val for _, val in LVA):
            continue  #Si una paraula ja està assignada, la saltem
        #comprovar
        if satisfaRestriccions([var.nom, value], LVA, R):
            LVA.append((var.nom, value))
             #copiar variables restants
            LVNA_copia = [
                Variable(v.nom, v.fila, v.columna, v.orientacio, v.llargada, v.domini[:])
                for v in LVNA if v.nom != var.nom
            ]
            #mirar opcions restants 
            if forward_checking(LVA, LVNA_copia, R):
                res = backtracking_fc_mrv(LVA, LVNA_copia, R)
                if res is not None:
                    return res

            LVA.pop() #treure si falla
    return None
