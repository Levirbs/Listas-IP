torre_do_mago= [700 , 6, 00, 23, 00]
rancho_da_marnie= [260, 9, 00, 16, 00]
saloon= [1200, 12, 00, 00, 00]
armazem_do_pierre= [1100, 9, 00, 17, 00]
casa_do_prefeito= [1500, 8, 30, 22, 00]
peixaria= [1900, 9, 00, 17, 00]
museu= [1870, 8, 00, 18, 00]
ferreiro= [1700, 9, 00, 16, 00]
mercado_joja= [1800, 9, 00, 23, 00]
carpintaria= [1500, 9, 00, 17, 00]
minas= [1850, "Todo o dia"]
centro_comunitario= [1300, "Todo o dia"]

lista_lugares=["Torre do Mago", "Rancho da Marnie", "Saloon", "Armazém do Pierre", "Casa do Prefeito", "Peixaria", "Museu", "Ferreiro", "Mercado Joja", "Carpintaria", "Minas", "Centro Comunitário"]


lista_dados=[]
for x in range(6):
    partes=input().split(":")
    parte1=partes[0].split(" - ")
    parte2=partes[1].split(" - ")
    dados=parte1+parte2
    lista_dados.append(dados)

#checagem de lugar
nomes_mentirosos=[]
lugares_dos_mentirosos=[]
for x in range(6):
    if lista_dados[x][3] not in lista_lugares:
        if nomes_mentirosos != []:
            nomes_mentirosos.append(lista_dados[x][0])
            lugares_dos_mentirosos.append(lista_dados[x][3])
        else:
            nomes_mentirosos=[lista_dados[x][0]]
            lugares_dos_mentirosos=[lista_dados[x][3]]

if len(nomes_mentirosos) == 1:
    print(f"Esse lugar {lugares_dos_mentirosos[0]} nem existe! {nomes_mentirosos[0]} foi quem roubou os melões!")
elif len(nomes_mentirosos) > 1:
    nomes_mentirosos.sort()
    lugares_dos_mentirosos.sort()
    output=""
    for x in nomes_mentirosos:
        if output != "":
            output=f"{output}, {x}"
        else:
            output=x
    output1=""
    for y in lugares_dos_mentirosos:
        if output1 != "":
            output1=f"{output1}, {y}"
        else:
            output1=y
    
    print(f"{output1} nem existem! {output} roubaram os melões!")


else:  #checagem de horario
    nomes_mentirosos=[]
    horario_fechamento=""
    lugares_dos_mentirosos=[]
    for x in range(6):
        lugar_checagem=lista_dados[x][3]
        tava_fechado=False
        if (lugar_checagem != "Minas") and (lugar_checagem != "Centro Comunitário"):
            if lugar_checagem == "Torre do Mago":
                lugar=torre_do_mago
            elif lugar_checagem == "Rancho da Marnie":
                lugar=rancho_da_marnie
            elif lugar_checagem == "Saloon":
                lugar=saloon
            elif lugar_checagem == "Armazém do Pierre":
                lugar=armazem_do_pierre
            elif lugar_checagem == "Casa do Prefeito":
                lugar=casa_do_prefeito
            elif lugar_checagem == "Peixaria":
                lugar=peixaria
            elif lugar_checagem == "Museu":
                lugar=museu
            elif lugar_checagem == "Ferreiro":
                lugar=ferreiro
            elif lugar_checagem == "Mercado Joja":
                lugar=mercado_joja
            elif lugar_checagem == "Carpintaria":
                lugar=carpintaria
            
            if int(lista_dados[x][1]) < lugar[1]:
                tava_fechado=True
            elif int(lista_dados[x][1]) == lugar[1]:
                if int(lista_dados[x][2]) < lugar[2]:
                    tava_fechado=True
            elif lugar[3]!=0:
                if int(lista_dados[x][1]) > lugar[3]:
                    tava_fechado=True
                elif int(lista_dados[x][1]) == lugar[3]:
                    tava_fechado=True
            
        if tava_fechado==True:
            if nomes_mentirosos!=[]:
                nomes_mentirosos.append(lista_dados[x][0])
                lugares_dos_mentirosos.append(lista_dados[x][3])           
            else:
                nomes_mentirosos=[lista_dados[x][0]]
                lugares_dos_mentirosos=[lista_dados[x][3]]
            if lugar[3]==0 and lugar[4]==0:
                horario_fechamento=f"{lugar[3]}0:{lugar[4]}0"
            elif lugar[3]==0:
                horario_fechamento=f"{lugar[3]}0:{lugar[4]}"
            elif lugar[4]==0:
                horario_fechamento=f"{lugar[3]}:{lugar[4]}0"
            else:
                horario_fechamento=f"{lugar[3]}:{lugar[4]}"

    if len(nomes_mentirosos) == 1:
        print(f"{lugares_dos_mentirosos[0]} nem estava aberto nessa hora, esse lugar foi fechado às {horario_fechamento}! {nomes_mentirosos[0]} roubou os melões!")
    elif len(nomes_mentirosos) > 1:
        nomes_mentirosos.sort()
        lugares_dos_mentirosos.sort()
        output=""
        for x in nomes_mentirosos:
            if output != "":
                output=f"{output}, {x}"
            else:
                output=x
        output1=""
        for y in lugares_dos_mentirosos:
            if output1 != "":
                output1=f"{output1}, {y}"
            else:
                output1=y

        print(f"{output1} nem estavam abertos nessa hora, esses lugares foram fechados beeem antes! {output} se uniram e roubaram os melões!")
    
    else: #checagem da distancia
        lista_menor=[]
        for x in range(6):
            lugar_checagem=lista_dados[x][3]
            if lugar_checagem == "Torre do Mago":
                nome_e_distancia=[lista_dados[x][0], 700]
            elif lugar_checagem == "Rancho da Marnie":
                nome_e_distancia=[lista_dados[x][0], 260]
            elif lugar_checagem == "Saloon":
                nome_e_distancia=[lista_dados[x][0], 1200]
            elif lugar_checagem == "Armazém do Pierre":
                nome_e_distancia=[lista_dados[x][0], 1100]
            elif lugar_checagem == "Casa do Prefeito":
                nome_e_distancia=[lista_dados[x][0], 1500]
            elif lugar_checagem == "Peixaria":
                nome_e_distancia=[lista_dados[x][0], 1900]
            elif lugar_checagem == "Museu":
                nome_e_distancia=[lista_dados[x][0], 1870]
            elif lugar_checagem == "Ferreiro":
                nome_e_distancia=[lista_dados[x][0], 1700]
            elif lugar_checagem == "Mercado Joja":
                nome_e_distancia=[lista_dados[x][0], 1800]
            elif lugar_checagem == "Carpintaria":
                nome_e_distancia=[lista_dados[x][0], 1500]
            elif lugar_checagem == "Minas":
                nome_e_distancia=[lista_dados[x][0], 1850]
            elif lugar_checagem == "Centro Comunitário":
                nome_e_distancia=[lista_dados[x][0], 1300]
            
            if lista_menor==[]:
                lista_menor.append(nome_e_distancia)
            elif nome_e_distancia[1]<lista_menor[0][1]:
                lista_menor=[]
                lista_menor.append(nome_e_distancia)
            elif nome_e_distancia[1]==lista_menor[0][1]:
                lista_menor.append(nome_e_distancia)
        
        if len(lista_menor)==1:
            print(f"{lista_menor[0][0]} estava a {lista_menor[0][1]} metros da plantação! Agora é nosso suspeito número um. Fiquem de olho!")
        elif len(lista_menor)!=0:
            lista_menor.sort(key=lambda lista_menor: lista_menor[0])
            output=""
            for x in lista_menor:
                if output != "":
                    output=f"{output}, {x[0]}"
                else:
                    output=x[0]
            
            print(f"{output} estavam a {lista_menor[0][1]} metros da plantação! Eles podiam estar cometendo o roubo juntos... Fiquem de olho!")