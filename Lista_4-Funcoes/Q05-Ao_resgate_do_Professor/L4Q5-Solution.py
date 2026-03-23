def efetividade(tipo_meu, tipo_inimigo):
    if tipo_meu == "fogo":
        if tipo_inimigo=="agua":
            return 0.5
        elif tipo_inimigo=="grama":
            return 2
        else:
            return 1
    elif tipo_meu == "agua":
        if tipo_inimigo=="grama":
            return 0.5
        elif tipo_inimigo=="fogo":
            return 2
        else:
            return 1
    elif tipo_meu == "grama":
        if tipo_inimigo=="fogo":
            return 0.5
        elif tipo_inimigo=="agua":
            return 2
        else:
            return 1
    else:
        return 1
    
def dano_causado(nivel, poder, defesa_inimigo, poder_ataque, efetividade):
    d = int(((((2* nivel) + 10) / 250) * (poder/defesa_inimigo * poder_ataque) + 2) * (efetividade))
    return d



informacoes=input().split(", ")
pokemon=informacoes[0]
tipo=informacoes[1]
nivel=int(informacoes[2])
vida=int(informacoes[3])
poder=int(informacoes[4])
defesa=int(informacoes[5])
velocidade=int(informacoes[6])
nome_ataque=informacoes[7]
poder_ataque=int(informacoes[8])

print(f"escolho você {pokemon}")

loop=True
rocket=False
while loop:
    combate=input()
    if combate == "Equipe Rocket":
        print(f"{pokemon}, bora acabar com a raça desses bandidos e salvar o professor!")
        rocket=True
    else:
        print("vamo botar pra quebrar!")
    informacoes_inimigo=input().split(", ")
    pokemon_inimigo=informacoes_inimigo[0]
    tipo_inimigo=informacoes_inimigo[1]
    nivel_inimigo=int(informacoes_inimigo[2])
    vida_inimigo=int(informacoes_inimigo[3])
    poder_inimigo=int(informacoes_inimigo[4])
    defesa_inimigo=int(informacoes_inimigo[5])
    velocidade_inimigo=int(informacoes_inimigo[6])
    nome_ataque_inimigo=informacoes_inimigo[7]
    poder_ataque_inimigo=int(informacoes_inimigo[8])

    print()

    #combate

    dano_meu=dano_causado(nivel, poder, defesa_inimigo, poder_ataque, efetividade(tipo, tipo_inimigo))
    dano_dele=dano_causado(nivel_inimigo, poder_inimigo, defesa, poder_ataque_inimigo, efetividade(tipo_inimigo, tipo))

    ordem=[]
    combate=True
    if velocidade>velocidade_inimigo:
        ordem=[informacoes, informacoes_inimigo]
    else:
        ordem=[informacoes_inimigo, informacoes]
    informacoes.append(vida)
    informacoes_inimigo.append(vida_inimigo)
    vez=1
    rounds=-1
    while combate:
        rounds+=1
        if informacoes[9]==0 or informacoes_inimigo[9]==0:
            rounds=2
        if rounds == 2:
            rounds=0
            print(f"HP: {informacoes[9]}/{vida} | HP inimigo: {informacoes_inimigo[9]}/{vida_inimigo}")
            if informacoes[9]==0:
                print(f"{pokemon} derrotado!")
                print()
                print("Você perdeu esta batalha, infelizmente não conseguiu salvar o professor.")
                loop=False
                break
            elif informacoes_inimigo[9]==0:
                print(f"{pokemon_inimigo} derrotado!")
                print()
                if rocket==True:
                    print(f"Ufa, derrotei esses bandidos, consegui resgatar o professor! Está pronto para uma nova jornada {pokemon}?")
                    loop=False
                combate=False
                break
        if vez == 1:
            vez=0
            acao=input()
        elif vez == 0:
            vez=1

        while acao == "correr":
            if rocket==False:
                print("ufa, consegui meter o pé!")
                combate=False
                break
            else:
                print("lascou, eles não largam do meu pé!")
            acao=input()
        if combate==True:
            if ordem[vez] == informacoes:
                if acao == "atacar":
                    print(f"{pokemon} usou {nome_ataque}")
                    informacoes_inimigo[9]-=dano_meu
                    if informacoes_inimigo[9] <0:
                        informacoes_inimigo[9]=0
                    if efetividade(tipo, tipo_inimigo) == 2:
                        print("foi super efetivo!")
                    elif efetividade(tipo, tipo_inimigo) == 0.5:
                        print("não foi muito efetivo")
                else:#fugir
                    while acao == "correr":
                        if rocket==False:
                            print("ufa, consegui meter o pé!")
                            combate=False
                            break
                        else:
                            print("lascou, eles não largam do meu pé!")
                        acao=input()
            else:
                print(f"{pokemon_inimigo} usou {nome_ataque_inimigo}")
                if efetividade(tipo_inimigo, tipo)==2:
                    print("foi super efetivo!")
                elif efetividade(tipo_inimigo, tipo)==0.5:
                    print("não foi muito efetivo")
                informacoes[9]-=dano_dele
                if informacoes[9] < 0:
                    informacoes[9]=0
