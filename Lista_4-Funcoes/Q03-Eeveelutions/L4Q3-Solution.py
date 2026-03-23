def evolucao(nome, idade):
    lista_evolucoes=["Vaporeon", "Jolteon", "Flareon", "Espeon", "Umbreon", "Glaceon", "Leafeon", "Sylveon"]
    lista_alfabeto=["a", "b", "c", "d", "e", "f", "g", "h", "i", "j", "k", "l", "m", "n", "o", "p", "q", "r", "s", "t", "u", "v", "w", "x", "y", "z"]
    soma=0
    for x in (nome.lower()):
        soma+=(lista_alfabeto.index(x)+1) 
    resultado=(soma*idade)%8
    return lista_evolucoes[resultado]

def def_nome(a):
    n=a[0].capitalize()
    return n

def def_idade(a):
    i=int(a[1])
    return i

agua=["Misty", "Gary", "Ivy", "Blanche"]
eletrico=["Ash", "Ritchie", "Surge", "Spark"]
fogo=["May", "Blaine", "Candela"]
psiquico=["Agatha", "Sabrina", "Fantina"]
sombrio=["Jessie", "James", "Giovanni"]
gelo=["Lorelei", "Dawn"]
planta=["Max", "Erika", "Tracey", "Mallow"]
fada=["Whitney"]

N=int(input())
for n in range(N):
    nome_idade=input().split(" - ")
    nome=def_nome(nome_idade)
    idade=def_idade(nome_idade)
    if nome in agua:
        tipo="Vaporeon"
    elif nome in eletrico:
        tipo="Jolteon"
    elif nome in fogo:
        tipo="Flareon"
    elif nome in psiquico:
        tipo="Espeon"
    elif nome in sombrio:
        tipo="Umbreon"
    elif nome in gelo:
        tipo="Glaceon"
    elif nome in planta:
        tipo="Leafeon"
    elif nome in fada:
        tipo="Sylveon"
    else:
        tipo=evolucao(nome, idade)

    if tipo=="Vaporeon":
        print(f"A evolução do Eevee de {nome} é para Vaporeon, o mestre das águas!")
    if tipo=="Jolteon":
        print(f"O Eevee de {nome} evoluiu para Jolteon, cheio de energia elétrica!")
    if tipo=="Flareon":
        print(f"O Eevee de {nome} se transformou em Flareon, dominando o calor do fogo!")
    if tipo=="Espeon":
        print(f"Espeon é a evolução do Eevee de {nome}, mostrando sua mente brilhante!")
    if tipo=="Umbreon":
        print(f"A evolução sombria do Eevee de {nome} é Umbreon, deslizando pelas sombras!")
    if tipo=="Glaceon":
        print(f"Glaceon é o novo estágio do Eevee de {nome}, tão frio quanto o gelo!")
    if tipo=="Leafeon":
        print(f"O Eevee de {nome} se transformou em Leafeon, um espírito da floresta!")
    if tipo=="Sylveon":
        print(f"Sylveon é a evolução mágica do Eevee de {nome}, irradiando bondade e misticismo!")