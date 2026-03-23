def def_id(nome, a):
    lista_alfabeto=["a", "b", "c", "d", "e", "f", "g", "h", "i", "j", "k", "l", "m", "n", "o", "p", "q", "r", "s", "t", "u", "v", "w", "x", "y", "z"]
    lista_ascii=[97, 98, 99, 100, 101, 102, 103, 104, 105, 106, 107, 108, 109, 110, 111, 112, 113, 114, 115, 116, 117, 118, 119, 120, 121, 122,]
    novo_id=0
    while a >=26:
        a+=-26
    for letra in nome.lower():
        indice=lista_alfabeto.index(letra)
        if (indice+a) < 26:
            novo_id+=lista_ascii[indice+a]
        else:
            novo_id+=lista_ascii[(indice+a)-26]
    return novo_id

def ultima_digito(palavra):
    tamanho=len(str(palavra))
    last=str(palavra)[tamanho-1]
    return last

n_participantes=int(input())

lista_registros=[]
lista_nomes=[]
for p in range(n_participantes):
    apresentacao=input().split(" ")
    nome=apresentacao[4].strip(",")
    pokemon=apresentacao[9]
    pokebola=int(apresentacao[12])
    id_jogador=def_id(nome, 3)
    novoregistro=[nome, id_jogador, pokemon, pokebola]
    lista_nomes.append(nome)
    lista_registros.append(novoregistro)

    lista_capturados=[]
    lista_capturadosS=[]
    for x in range(len(lista_nomes)):
        lista_capturados.append([])
        lista_capturadosS.append([])

loop=True
while loop:
    shiny=False
    pokemon_favorito=False
    selvagem=input().split(" ")
    nome=selvagem[15]
    pokemon=selvagem[1]
    tempo=int(selvagem[5])
    passos=int(selvagem[8])
    indice_nome=lista_nomes.index(nome)
    q_bolas=lista_registros[indice_nome][3]
    pokemon_favorito=lista_registros[indice_nome][2]
    
    if ultima_digito(def_id(pokemon, (passos))*tempo) == ultima_digito(lista_registros[indice_nome][1]):
        shiny=True
    
    #1
    if shiny==True and pokemon_favorito==pokemon and q_bolas==1:
        print(f"{nome}: Que sorte! Não apenas achei meu shiny favorito, como também o capturei em minha última pokébola!!!")
        loop=False
        lista_capturadosS[indice_nome].append(pokemon)
        lista_registros[indice_nome][3]+=-1
    #2
    elif shiny==True and pokemon_favorito==pokemon and q_bolas>1:
        print(f"{nome}: Consegui capturar um {pokemon_favorito} shiny!")
        loop=False
        lista_capturadosS[indice_nome].append(pokemon)
        lista_registros[indice_nome][3]+=-1
    #3
    elif shiny==True and pokemon not in lista_capturadosS[indice_nome] and q_bolas>0:
        print(f"{nome}: Mais um shiny para a coleção, mas ainda não é um {pokemon_favorito}")
        lista_capturadosS[indice_nome].append(pokemon)
        lista_registros[indice_nome][3]+=-1
    #4
    elif shiny==True and pokemon in lista_capturadosS[indice_nome] and q_bolas>0:
        print(f"{nome}: Achei um {pokemon} shiny, mas não posso desperdiçar pokébolas em um shiny que já tenho...")
    #5
    elif shiny==False and pokemon == pokemon_favorito and q_bolas>0:
        print(f"{nome}: Uau, um {pokemon_favorito}! Pena que não é um shiny...")
        lista_capturados[indice_nome].append(pokemon)
        lista_registros[indice_nome][3]+=-1
    #6
    elif shiny==True and pokemon == pokemon_favorito and q_bolas==0:
        print(f"{nome}: Só pode ser brincadeira, um {pokemon_favorito} shiny logo agora?!")
    #7
    elif shiny==True and pokemon != pokemon_favorito and q_bolas==0:
        print(f"{nome}: Péssimo momento, encontrei um {pokemon} shiny, mas não tenho mais pokébolas!")
    #8
    elif shiny==False and pokemon==pokemon_favorito and q_bolas==0:
        print(f"{nome}: Desculpa, meu querido {pokemon_favorito}, mas não poderei lhe capturar hoje")
    #9
    elif q_bolas==0 and shiny==False and pokemon!=pokemon_favorito:
        print(f"{nome}: Só um {pokemon} normal?Bom, não é como se eu tivesse pokébolas para capturar algo raro mesmo...")
    #10
    elif q_bolas>0 and pokemon != pokemon_favorito and shiny == False:
        print(f"{nome}: Ainda não é um {pokemon_favorito} shiny, tenho que continuar procurando...")


print("\n---Vamos verificar o que todos encontraram!---")

for x in lista_nomes:
    index=lista_nomes.index(x)
    if lista_capturadosS[index]==[]:
        print(f"Coitado, {x} não conseguiu capturar um único shiny hoje")
    else:
        lista_saida=""
        for y in lista_capturadosS[index]:
            if lista_saida=="":
                lista_saida=y
            else:
                lista_saida+=f", {y}"
        print(f"{x} capturou os seguintes shinies: {lista_saida}")
