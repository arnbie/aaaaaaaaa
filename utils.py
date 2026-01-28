from model import Variable
             
def llegeix_diccionari(nom_fitxer):
    with open(nom_fitxer, 'r') as f:
        return [paraula.strip() for paraula in f.readlines()]
    
def llegeix_crossword(nom_fitxer):
    with open(nom_fitxer, 'r') as f:
        tauler=[list(linia.strip().split()) for linia in f.readlines()]
    return tauler

def imprimeix_crossword(tauler):
    for linia in tauler:
        print(''.join(linia))

def detecta_variables(tauler):
    variables = []
    nom = 0

    # Horitzontals, busca seqüencies de 0
    for i, fila in enumerate(tauler):
        j = 0
        while j < len(fila):
            if fila[j] == '0':
                inici = j
                while j < len(fila) and fila[j] == '0':
                    j += 1
                llargada = j - inici
                if llargada > 1:
                    nom += 1
                    variables.append(Variable(f"H{nom}", i, inici, 'H', llargada))
            else:
                j += 1

    # Verticals
    for j in range(len(tauler[0])):
        i = 0
        while i < len(tauler):
            if tauler[i][j] == '0':
                inici = i
                while i < len(tauler) and tauler[i][j] == '0':
                    i += 1
                llargada = i - inici
                if llargada > 1:
                    nom += 1
                    variables.append(Variable(f"V{nom}", inici, j, 'V', llargada))
            else:
                i += 1

    return variables


def construeix_restriccions(variables):
    R = []
    #comparar paraules
    for i in range(len(variables)):
        v1 = variables[i]
        for j in range(i + 1, len(variables)):
            v2 = variables[j]

            #cas v1 h i v2 v
            if v1.orientacio == 'H' and v2.orientacio == 'V':  # intersecció horitzontal vs vertical
                if (v1.fila >= v2.fila and v1.fila < v2.fila + v2.llargada
                    and v2.columna >= v1.columna and v2.columna < v1.columna + v1.llargada):
                    pos_i = v2.columna - v1.columna
                    pos_j = v1.fila - v2.fila
                    R.append((v1.nom, v2.nom, pos_i, pos_j))

            #v1 v i v2 h
            elif v1.orientacio == 'V' and v2.orientacio == 'H':
                if (v2.fila >= v1.fila and v2.fila < v1.fila + v1.llargada
                    and v1.columna >= v2.columna and v1.columna < v2.columna + v2.llargada):
                    pos_i = v2.fila - v1.fila
                    pos_j = v1.columna - v2.columna
                    R.append((v1.nom, v2.nom, pos_i, pos_j))
    return R

