lista=[]
loop=True
while loop:
    entrada=input()
    if entrada == "Já temos nossa lista de suspeitos":
        loop=False
    else:
        if entrada == "Novo suspeito - altíssima periculosidade":
            nome=input()
            lista.insert(0, nome)
        elif entrada == "Novo suspeito - pouco perigoso":
            nome=input()
            lista.append(nome)
        elif entrada == "Livre de suspeita, pode remover":
            nome=input()
            lista.remove(nome)
        elif entrada == "Sujeito mais perigoso do que pensávamos":
            pos_atual=int(input())
            pos_nova=int(input())
            lista[pos_atual], lista[pos_nova] = lista[pos_nova], lista[pos_atual]
        elif entrada == "Que estranho, esses dois meliantes… troque-os de lugar":
            meliante1=input()
            meliante2=input()
            pos_meliante1=lista.index(meliante1)
            pos_meliante2=lista.index(meliante2)
            lista[pos_meliante1], lista[pos_meliante2] = lista[pos_meliante2], lista[pos_meliante1]
        elif entrada == "Essa posição não esta de acordo, ele não e tão perigoso assim":
            nome=input()
            lista.remove(nome)
            lista.append(nome)
        elif entrada == "Como a lista esta ficando?":
            output=""
            for x in lista:
                if x != lista[0]:
                    output+=f", {x}"
                else:
                    output=x
            print(output)

print("O resultado final ficou assim:")

output=""
for x in lista:
    if x != lista[0]:
        output+=f", {x}"
    else:
        output=x
print(output)