candidato_1=input()
candidato_2=input()


if candidato_1=="Kanye West" or candidato_2=="Kanye West":
    loop=True
    totaldelegados1=0
    totalvotos1=0
    totaldelegados2=0
    totalvotos2=0    

    while loop:
        EeN=input()
        if EeN != "FIM":
            EeN=EeN.split(", ")
            loop2=True
            while loop2:
                votos_candidato1=input()
                if votos_candidato1!="Taylor Swift roubou as urnas!":
                    votos_candidato2=input()
                    if votos_candidato2!="Taylor Swift roubou as urnas!":
                        votos_candidato1=int(votos_candidato1)
                        votos_candidato2=int(votos_candidato2)
                        loop2=False
                    else:
                        print("A Taylor boicotou o Kanye! HOW COULD BE SO HEARTLESS?!")
                else:
                    print("A Taylor boicotou o Kanye! HOW COULD BE SO HEARTLESS?!")
            if votos_candidato1>votos_candidato2:
                vencedor=candidato_1
                nvencedor=votos_candidato1
                totaldelegados1+=int(EeN[1])
                totalvotos1+=votos_candidato1
            else:
                vencedor=candidato_2
                nvencedor=votos_candidato2
                totaldelegados2+=int(EeN[1])
                totalvotos2+=votos_candidato2
            print(f"{vencedor} obteve maioria no(a) {EeN[0]} com {int((100*nvencedor/(votos_candidato1+votos_candidato2)))}% dos votos.")
            
        else:
            loop=False
    
    if totaldelegados1 > totaldelegados2:
        vencedortotal=candidato_1
        totaldelegados=totaldelegados1
        totalvotos=totalvotos1
    else:
        vencedortotal=candidato_2
        totaldelegados=totaldelegados2
        totalvotos=totalvotos2
    print(f"Temos o resultado final! {vencedortotal} vence a disputa pela presidência, com o apoio de {totaldelegados} delegados do colégio eleitoral e {totalvotos} votos populares.")
    if vencedortotal=="Kanye West":
        print("\"Everybody wanted to know what I would do if I didn't win... I Guess We'll Never Know.\"")
    else:
        print("\"Não tem problema, eu obtive o molho!\"")
else:
    print("Sem o Ye, sem eleição!")
