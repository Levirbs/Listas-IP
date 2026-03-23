# Função para encontrar o enésimo número primo
def encontrarEnesimoPrimo(num):
    lista=[2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71]
    return lista[num - 1]
    
# Gera uma lista de números primos até o enésimo número
def gerarListaPrimos(quantidade):
    listaprimos=[]
    for n in range(1, quantidade + 1):
        listaprimos.append(encontrarEnesimoPrimo(n))
    return listaprimos

# Obtém listas de números primos para as armas
def obterListasPrimos(hp, contagemArmas):
    listaPrimos = gerarListaPrimos(max(contagemArmas))
    todasListas = []
    for idx in range(len(contagemArmas)):
        sublista = []
        for cont in range(contagemArmas[idx]):
            if hp % listaPrimos[cont] == 0:
                sublista += [cont + 1]
        todasListas += [sublista]
    return todasListas

# Gera todos os caminhos possíveis
def obterCaminhos(opcoes, caminhoAtual, listas):
    indice = 0
    novasOpcoes = []
    novoCaminho = []
    if any(val > 1 for val in opcoes):
        indice = len(opcoes) - 1 - [(val > 1) for val in opcoes][::-1].index(True)
        novasOpcoes, novoCaminho = opcoes[:indice], caminhoAtual[0][:indice]
    for sublista in listas[indice:]:
        novaSublista = [elem for elem in sublista if elem not in novoCaminho]
        if opcoes and (len(novoCaminho) == indice):
            novaSublista = [elem for elem in novaSublista if (elem > caminhoAtual[0][indice])]
        novasOpcoes += [len(novaSublista)]
        if not novaSublista:
            novoCaminho += [0]
        else:
            novoCaminho += [novaSublista[0]]
    if any(val > 1 for val in novasOpcoes):
        return obterCaminhos(novasOpcoes, [novoCaminho] + caminhoAtual, listas)
    else:
        return [novoCaminho] + caminhoAtual

# Função principal para batalha
def batalha(vidaInimigo, valoresDano, caminho, contagemArmas):
    listasPrimos = obterListasPrimos(vidaInimigo, contagemArmas)
    if any(listasPrimos):
        sequenciasPossiveis = obterCaminhos([], [], listasPrimos)
        for seqArmas in sequenciasPossiveis:
            vidaAtual = vidaInimigo
            for idx in range(len(seqArmas)):
                seqArmas[idx] *= (vidaAtual > 0)
                if seqArmas[idx] > 0:
                    vidaAtual -= valoresDano[idx][seqArmas[idx] - 1]
            if vidaAtual <= 0:
                return caminho + [seqArmas]
            else:
                proximaRodada = batalha(vidaAtual, valoresDano, caminho + [seqArmas], contagemArmas)
                if proximaRodada:
                    return proximaRodada
    return False

valoresDano = []
contagemArmas = []
nomesArmas = []
numeroBatalhas = int(input())
for idx in range(numeroBatalhas):
    nome, qtdArmas = input().split()
    nomesArmas += [nome]
    contagemArmas += [int(qtdArmas)]
    valoresDano += [[int(valor) for valor in input().split()]]
vidaInimigo = int(input())

sequencia = batalha(vidaInimigo, valoresDano, [], contagemArmas)
if sequencia:
    print("Felizmente conseguimos vencer!")
    print("A seguinte sequencia de acoes pode ser usada:")
    for idx in range(numeroBatalhas):
        saida=nomesArmas[idx]
        for j in range(len(sequencia)):
            if (sequencia[j][idx] > 0):
                saida+=f" arma_{sequencia[j][idx]}"
            else:
                saida+=" nada"
        print(f"{saida}")
else:
    print("Infelizmente nao conseguiremos vencer dessa vez.")