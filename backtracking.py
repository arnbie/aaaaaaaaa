from model import satisfaRestriccions

def backtracking(LVA, LVNA, R, D):
    if len(LVNA) == 0:
        return LVA
    var = LVNA[0]
    #filtrar per longitud
    possibles_values = [p for p in D if len(p) == var.llargada]

    for value in possibles_values: 
        #comprovacio
        if satisfaRestriccions([var.nom, value], LVA, R):
            LVA.insert(0, [var.nom, value])
            res=backtracking(LVA, LVNA[1:],R, D) 
            if res is not None:
                return res
            LVA.pop(0) #treure si falla 
    return None