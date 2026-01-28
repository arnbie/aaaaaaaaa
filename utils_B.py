from model import Variable

def detecta_variables(tauler, diccionari):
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
                    #busca paraules del tamany
                    domini = [p for p in diccionari if len(p) == llargada]
                    variables.append(Variable(f"H{nom}", i, inici, 'H', llargada, domini))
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
                    #busca paraules del tamany
                    domini = [p for p in diccionari if len(p) == llargada]
                    variables.append(Variable(f"V{nom}", inici, j, 'V', llargada, domini))
            else:
                i += 1

    return variables
