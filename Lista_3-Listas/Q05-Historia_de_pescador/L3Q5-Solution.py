lista_total=["Anchova", "Atum", "Bagre", "Baiacu", "Cioba", "Enguia", "Esturjão", "Linguado", "Pepino-do-mar", "Polvo", "Salmão", "Sardinha", "Tilápia", "Truta", "Robalo"]

for x in range(3):
    nome_econquintas = input()
    partes = nome_econquintas.split(': ')
    detalhes = partes[1].split(', ')
    lnome_conquistas = [partes[0]] + detalhes
    loop=True
    lista_pescados=[]
    contagem=0
    while loop:
        entrada=input()
        if entrada == "FIM":
            loop=False
        else:
            contagem+=1
            if (entrada in lista_pescados) == False:
                lista_pescados.append(entrada)
    mentiroso=False
    for i in range(len(lnome_conquistas)-1):
        if lnome_conquistas[i+1]=="Pescador":
            if len(lista_pescados) < 5:
                mentiroso=True
        elif lnome_conquistas[i+1] == "Velho Marinheiro":
            if len(lista_pescados) < 10:
                mentiroso=True
        elif lnome_conquistas[i+1] == "Velho Pescador":
            if len(lista_pescados)!=len(lista_total):
                mentiroso=True
        elif lnome_conquistas[i+1] == "Deus Pescador":
            if contagem < 25:
                mentiroso=True
    if mentiroso==True:
        print(f"{lnome_conquistas[0]} é um mentiroso, ele não tem todas essas conquistas!")
    else:
        print(f"{lnome_conquistas[0]} realmente estava falando a verdade!!!")