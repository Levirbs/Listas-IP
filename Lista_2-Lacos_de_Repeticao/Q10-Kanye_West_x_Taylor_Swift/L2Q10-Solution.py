num_rodadas=int(input())
a="boa"
b="média"
c="ruim"
d="péssima"
pdk=0
pdt=0
vencedor=""
rodadask=0
rodadast=0
for x in range(num_rodadas):
    pontuacaok=0
    pontuacaot=0
    if vencedor=="":
        print(f"{(x+1)}° RODADA:")
        musica_kanye=input()
        for k in range(3):
            avaliacao_kanye=input()
            if avaliacao_kanye==a:
                pontuacaok+=2
            elif avaliacao_kanye==b:
                pontuacaok+=1
            elif avaliacao_kanye==c:
                pontuacaok+=-3
            else:
                loop=True
                while loop:
                    desordem=input()
                    if desordem=="ORDEM":
                        loop=False
                    else:
                        pdk+=1
        if pdk>=5:
                    print("Os fãs do(a) Kanye West causaram tanta desordem que ele(a) perdeu o prêmio!")
                    print("O(a) vencedor(a) do Cin Awards é Taylor Swift, parabéns!")
                    vencedor="Taylor Swift"        

    if vencedor=="":
        musica_taylor=input()
        for k in range(3):
            avaliacao_taylor=input()
            if avaliacao_taylor==a:
                pontuacaot+=2
            elif avaliacao_taylor==b:
                pontuacaot+=1
            elif avaliacao_taylor==c:
                pontuacaot+=-3
            else:
                loop=True
                while loop:
                    desordem=input()
                    if desordem=="ORDEM":
                        loop=False
                    else:
                        pdt+=1
        if pdt>=5:
                    print("Os fãs do(a) Taylor Swift causaram tanta desordem que ele(a) perdeu o prêmio!")
                    print("O(a) vencedor(a) do Cin Awards é Kanye West, parabéns!")
                    vencedor="Kanye West"        
    if vencedor=="":
        if pontuacaok > pontuacaot:
            print(f"O(a) vencedor(a) da {(x+1)}° rodada foi Kanye West")
            rodadask+=1
            if rodadask==3:
                vencedor="Kanye West"
                print(f"O(a) vencedor(a) do Cin Awards, com um total de {rodadask} vitórias, é Kanye West, parabéns!")
        elif pontuacaok < pontuacaot:
            print(f"O(a) vencedor(a) da {(x+1)}° rodada foi Taylor Swift")
            rodadast+=1
            if rodadask==3:
                vencedor="Taylor Swift"
                print(f"O(a) vencedor(a) do Cin Awards, com um total de {rodadast} vitórias, é Taylor Swift, parabéns!")
        else:
            print(f"Não houve vencedor na {(x+1)}° rodada")
if vencedor=="":
    if rodadask > rodadast:
        print(f"O(a) vencedor(a) do Cin Awards, com um total de {rodadask} vitórias, é Kanye West, parabéns!")
    elif rodadask < rodadast:
        print(f"O(a) vencedor(a) do Cin Awards, com um total de {rodadast} vitórias, é Taylor Swift, parabéns!")
    else:
        print("Como tivemos um empate, agora todos sabem que vocês são grandes artistas, parabéns!")