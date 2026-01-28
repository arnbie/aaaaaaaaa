
class Variable:
    def __init__(self, nom, fila, columna, orientacio, llargada, domini=None):
        self.nom = nom
        self.fila = fila
        self.columna = columna
        self.orientacio = orientacio
        self.llargada = llargada
        self.domini = domini if domini is not None else []
    
    def __repr__(self):
        return f"Variable({self.nom}, ({self.fila}, {self.columna}), {self.orientacio}, {self.llargada})"


def satisfaRestriccions(assignacio, LVA, R):
    var, value = assignacio
    #mirar encreuaments
    for (xi, xj, pos_i, pos_j) in R:
        # si la paraula participa en el encreuament
        if xi == var:
            for (v2, val2) in LVA:
                if v2 == xj and value[pos_i] != val2[pos_j]:
                    return False
        # igual que abans pero xj
        elif xj == var:
            for (v2, val2) in LVA:
                if v2 == xi and value[pos_j] != val2[pos_i]:
                    return False
    return True
