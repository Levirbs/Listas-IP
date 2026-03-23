def pc_inicial(x, y, pa):
    l=True
    pc=[]
    if pa == 0:
        nova_pagina=[]
        for linha in range(5):
            nova_linha=[]
            for coluna in range(6):
                nova_linha.append(0)
            nova_pagina.append(nova_linha)
        pc.append(nova_pagina)
    else:
        n=pa
        while l:
            if n >=30:
                nova_pagina=[]
                for linha1 in range(x):
                    nova_linha=[]
                    for coluna1 in range(y):
                        nova_linha.append(1)
                    nova_pagina.append(nova_linha)
                pc.append(nova_pagina)
                n+=-30
            
            elif n<30 and n !=0:
                nova_pagina=[]
                for linha in range(x):
                    nova_linha=[]
                    for coluna in range(y):
                        nova_linha.append(0)
                    nova_pagina.append(nova_linha)
                pc.append(nova_pagina)  
                l=False
            if n==0:
                l=False

            for linha in range(len(pc[len(pc)-1])): #linha vai ser as linhas da matriz da ultima pagina do pc
                i=0
                for espaco in pc[len(pc)-1][linha]: #espaco vai ser cada espaco de cada linha
                    if espaco == 0 and n>0:
                        pc[len(pc)-1][linha][i]=1
                        n-=1
                    i+=1
    return pc

def espaços(pokemons_armazenados):
    boxes=1
    x=30
    while x < pokemons_armazenados:
        boxes+=1
        x+=30
    return (boxes*30)

def capturar(q, lista_PC):
    n=q
    pc=lista_PC[:]
    while q_espacos(pc)<(q_pokemons(pc)+q):
        nova_pagina=[]
        for linha in range(5):
            nova_linha=[]
            for coluna in range(6):
                nova_linha.append(0)
            nova_pagina.append(nova_linha)
        pc.append(nova_pagina)
    
    for pagina in range(len(pc)):
        for linha in range(len(pc[pagina])):
            i=0
            for espaco in pc[pagina][linha]:
                if espaco==0 and n>0:
                    n+=-1
                    pc[pagina][linha][i]=1
                i+=1

    return pc

def q_pokemons(lista_PC):
    q=0
    for pagina in range(len(lista_PC)):
        for linha in range(len(lista_PC[pagina])):
            for espaco in lista_PC[pagina][linha]:
                if espaco==1:
                    q+=1
    return q

def q_espacos(lista_PC):
    return len(lista_PC)*30

def transferir(q, q_pokemons):
    return pc_inicial(5,6, (q_pokemons-q))

def formatacao(lista_PC):
    pc=lista_PC
    N=0
    for pagina in range(len(pc)):
        N+=1
        print(f"BOX {N}:")
        for linha in range(len(pc[pagina])):
            print(*pc[pagina][linha], sep = ' ')
        print()

pokemons_armazenados=int(input())
PC=pc_inicial(5, 6, pokemons_armazenados)

#inicio de pegar os comandos

loop=True
while loop:
    comando=input()
    if comando != "Finalizar":
        quantidade_pokemons=int(input())
        if comando == "Capturar":
            PC=capturar(quantidade_pokemons, PC)
            formatacao(PC)
        if comando == "Transferir":
            PC=transferir(quantidade_pokemons, q_pokemons(PC))
            formatacao(PC)
    else:
        loop=False

print("RELATÓRIO FINAL:")
print()
print(f"BOXES: {len(PC)}")
print(f"POKEMONS: {q_pokemons(PC)}")