from model import Variable, satisfaRestriccions
from forward_checking import forward_checking

def backtracking_fc(LVA, LVNA, R):
    if len(LVNA) == 0:
        return LVA
    var = LVNA[0]

    for value in var.domini:
        #conprovar 
        if satisfaRestriccions([var.nom, value], LVA, R):
            LVA.append((var.nom, value))
            #copiar variables, per podar
            LVNA_copia = [Variable(v.nom, v.fila, v.columna, v.orientacio, v.llargada, v.domini[:]) for v in LVNA[1:]]
            #mirar opcions restants 
            if forward_checking(LVA, LVNA_copia, R):
                res = backtracking_fc(LVA, LVNA_copia, R)
                if res is not None:
                    return res

            LVA.pop() #treure si falla

    return None
