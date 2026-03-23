linhasxcolunas=list(input().split(" x "))
X=int(linhasxcolunas[0])
Y=int(linhasxcolunas[1])

#matriz base

matrizbase=[]
for x in range(X):
    novalinha=[]
    for y in range(Y):
        novalinha.append(0)
    matrizbase.append(novalinha)

#nova matriz

quantidade_elementos=int(input())

for a in range(quantidade_elementos):
    partes=input().split(' (')
    parte_numeros=partes[1].rstrip(')')
    numeros=parte_numeros.split(',')
    nivel_atratividade=[partes[0]] + numeros
    elemento=int(nivel_atratividade[0])
    i=int(nivel_atratividade[1])
    j=int(nivel_atratividade[2])
    matrizbase[i][j]=elemento

loop=True
while loop:
    operacao=input()
    if operacao == "Fim":
        loop=False
    elif operacao == "Permutar":
        partes = input().split(') (')
        partes[0] = partes[0].lstrip('(')
        partes[1] = partes[1].rstrip(')')
        primeira_parte = partes[0].split(',')
        segunda_parte = partes[1].split(',')
        permutacao = primeira_parte + segunda_parte
        i=int(permutacao[0])
        j=int(permutacao[1])
        k=int(permutacao[2])
        l=int(permutacao[3])
        matrizbase[i][j], matrizbase[k][l] = matrizbase[k][l], matrizbase[i][j]
    elif operacao == "Transposição":
        transposição=[]
        for x in range(Y):
            novalinha=[]
            for y in range(X):
                novalinha.append(matrizbase[y][x])
            transposição.append(novalinha)
        matrizbase=transposição[:]
        X, Y = Y, X
    else:  #remover
        menorelemento=(99999, (0, 0))
        for x in range(X):
            for y in range(Y):
                if matrizbase[x][y] < menorelemento[0] and matrizbase[x][y] != 0:
                    menorelemento=(matrizbase[x][y], (x, y))
        
        i=menorelemento[1][0]
        j=menorelemento[1][1]
        matrizbase[i][j]=0

print("Atual Arranjo:")

for x in range(X):
    output=""
    for y in range(Y):
        if output=="":
            output=matrizbase[x][y]
        else:
            output=f"{output} {matrizbase[x][y]}"
    print(output)