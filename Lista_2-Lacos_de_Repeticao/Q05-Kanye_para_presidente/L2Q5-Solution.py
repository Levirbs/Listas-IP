loop=True
votos=0
contravotos=0
turno2=False
while loop:
    N=input()
    if N == "FIM":
        loop=False

    else:
        N=int(N)
        if (N%7)==0 and (N%2)!=0:
            votos+=20
        elif (N%7)!=0 and (N%2)==0:
            votos+=10
        elif (N%7)!=0 and (N%2)!=0:
            contravotos+=14
        if (votos + contravotos)>=300:
            loop=False
if votos >170:
    print("O Kanye West conseguiu! Se tornou o próximo presidente dos Estados Unidos e realizou o sonho da sua carreira.")
elif votos<130:
    print("Caramba, não foi dessa vez pro Kanye, voltaremos mais fortes na próxima.")
else:
    print("A eleição está disputada, vamos ter um segundo turno!")
    turno2=True
print(f"Kanye conseguiu ao final da campanha um total de {(votos*1000000)} votos.")
if turno2==True:
    votos=0
    contravotos=0
    while turno2:
        N=input()
        if N == "FIM":
            turno2=False

        else:
            N=int(N)
            if (N%7)==0 and (N%2)!=0:
                votos+=20
            elif (N%7)!=0 and (N%2)==0:
                votos+=10
            elif (N%7)!=0 and (N%2)!=0:
                contravotos+=14
            if (votos + contravotos)>=300:
                turno2=False
    if votos >170:
        print("Depois de um pleito muito acirrado, O Kanye West conseguiu! Se tornou o próximo presidente dos Estados Unidos e realizou o sonho da sua carreira.")
    else:
        print("Caramba, foi uma disputa muito acirrada, mas não foi dessa vez pro Kanye, voltaremos mais fortes na próxima.")
    print(f"Kanye conseguiu ao final da campanha um total de {(votos*1000000)} votos.")