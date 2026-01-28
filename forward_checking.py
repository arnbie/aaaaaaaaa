def forward_checking(LVA, LVNA, R):
    #revisar cada restriccio
    for (xi, xj, pos_i, pos_j) in R:
        assignats = dict(LVA)
        #si i ja esta 
        if xi in assignats:
            lletra = assignats[xi][pos_i]
            for v in LVNA:
                if v.nom == xj:
                    #quedar-se només amb paraules que vagin bé amb la paraula
                    nou_domini = [p for p in v.domini if p[pos_j] == lletra]
                    #si no queda opcio, poda
                    if len(nou_domini) == 0:
                        return False
                    v.domini = nou_domini
        #igual amb j
        elif xj in assignats:
            lletra = assignats[xj][pos_j]
            for v in LVNA:
                if v.nom == xi:
                    nou_domini = [p for p in v.domini if p[pos_i] == lletra]
                    if len(nou_domini) == 0:
                        return False
                    v.domini = nou_domini
    return True
