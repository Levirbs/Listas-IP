lista=list(input().split(", "))
listan=lista[:]
lista_tem=list(input().split(", "))

comum=False
adquirir=0
for x in lista:
    if x in lista_tem:
        comum=True
    else:
        listan.remove(x)
        adquirir+=1

if comum==True:
    print("Estes são os itens que já tenho na fazenda:")
    n=1
    for elemento in listan:
        print(f'{n}º item: {elemento}')
        n+=1
  
    if listan==lista:
        print(f"Perfeito, encontrei todos os {len(lista)} itens aqui na fazenda!")

    else:
      print(f"Vou precisar adquirir {adquirir} itens antes do festival!")

    print("Estou pronto para o festival de Stardew Valley! Que comece a diversão!")
else:
    print(f"Parece que estou precisando fazer mais algumas colheitas! Não encontrei nenhum dos {len(lista)} itens aqui na fazenda.")
