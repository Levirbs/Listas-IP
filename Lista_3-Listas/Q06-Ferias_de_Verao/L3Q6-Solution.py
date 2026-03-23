#Anjolina

quantidade_de_galinheiros=int(input())
Coelhos=0
Galinhas=0
Patos=0
for x in range(quantidade_de_galinheiros):
    animais_presentes=list(input().split(", "))
    for y in animais_presentes:
        if y == "Coelho":
            Coelhos+=1
        elif y == "Galinha":
            Galinhas+=1
        else:
            Patos+=1
    
if Coelhos!=0:
    print(f"A fazenda tem {Coelhos} coelhos!")
else:
    print("Poxa que pena, não temos coelhos.")
if Galinhas!=0:
    print(f"A fazenda tem {Galinhas} galinhas!")
else:
    print("Poxa que pena, não temos galinhas.")
if Patos!=0:
    print(f"A fazenda tem {Patos} patos!")
else:
    print("Poxa que pena, não temos patos.")

#Ricardo

lista_de_compras=list(input().split(", "))
sementes_disponiveis=list(input().split(", "))

if "Melão" in lista_de_compras:
    print("Eita parece que não estão vendendo melões, ouvi boatos que tem alguém roubando eles. Um tal de Pedro Elias...")

compradas=[]
for x in lista_de_compras:
    if x in sementes_disponiveis:
        compradas.append(x)

if len(compradas)==len(lista_de_compras):
    print("Consegui comprar todas as frutas que queria!")
elif len(compradas)==0:
    print("Poxa, acho que ficaremos sem plantações.")
else:
    print("Consegui comprar as seguintes sementes:")
    Routput=""
    for k in (sorted(compradas)):
        if Routput=="":
            Routput=k
        else:
            Routput+=f", {k}"
    print(Routput)

#Stefan

itens_na_mochila=list(input().split(", "))
q_cada_item=list(input().split(", "))
barras=0
quartzos=0
asas=0
if "Barra de ferro" in itens_na_mochila:
    barras=q_cada_item[itens_na_mochila.index("Barra de ferro")]
if "Quartzo refinado" in itens_na_mochila:
    quartzos=q_cada_item[itens_na_mochila.index("Quartzo refinado")]
if "Asa de morcego" in itens_na_mochila:
    asas=q_cada_item[itens_na_mochila.index("Asa de morcego")]

ordem=sorted([int(barras), int(quartzos), (int(asas)//5)])
print(f"Com os itens que tenho, consigo fazer {ordem[0]} para-raios!")