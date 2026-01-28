
def ac3(variables, restricciones):
    print("AC-3:")
    canvis = True
    while canvis:
        canvis = False
        for (xi_nom, xj_nom, pos_i, pos_j) in restricciones:
            #busquem els objectes 
            vi = next(v for v in variables if v.nom == xi_nom)
            vj = next(v for v in variables if v.nom == xj_nom)
            
            # lletres vj pot oferir en la intersecció
            lletres_possibles_vj = set(paraula[pos_j] for paraula in vj.domini)
            
            #filtrem el domini, paraules que tinguin una lletra compatible amb vj
            nou_domini_vi = [p for p in vi.domini if p[pos_i] in lletres_possibles_vj]
            
            if len(nou_domini_vi) < len(vi.domini):
                vi.domini = nou_domini_vi
                canvis = True
                    
            #el mateix altre direccio
            lletres_possibles_vi = set(paraula[pos_i] for paraula in vi.domini)
            nou_domini_vj = [p for p in vj.domini if p[pos_j] in lletres_possibles_vi]
            
            if len(nou_domini_vj) < len(vj.domini):
                vj.domini = nou_domini_vj
                canvis = True
