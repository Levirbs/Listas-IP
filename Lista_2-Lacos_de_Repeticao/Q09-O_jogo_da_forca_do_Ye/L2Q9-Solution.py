N=int(input())
print("Bem vindo ao jogo da forca do ye!")
total_de_pontos=0
for x in range(N):
    if x==N-1:
        print("Última música!")
    else:
        print(f"Esta é a música {x+1} de {N}.")
    musica=input()
    loop=True
    ntentativas=2*len(musica.replace(" ", ""))
    ganhou=False
    letrasacertadas=""
    while ntentativas > 0 and ganhou==False:
        saida="Resposta atual: "
        tentativa=input()
        musica_sem_repetidos=musica.replace(" ", "")
        musica_sem_repetidos=""
        for x in musica:
            if x not in musica_sem_repetidos and x != " ":
                musica_sem_repetidos+=x
        if tentativa in letrasacertadas:
            print("Já tinha colocado essa letra antes, preciso de mais atenção.")
        elif tentativa in musica and tentativa != " ":
            print("Uhuuuuu! Consegui adivinhar uma letra!")
            letrasacertadas=f"{letrasacertadas}{tentativa}"
        else:
            print(f"Eita! Parece que a letra {tentativa} não está na música secreta!")
        ntentativas+=-1
        for letra in musica:
            if letra == " ":
                saida+=" "
            elif letra in letrasacertadas:
                saida+=letra
            else:
                saida+="_"
        print(saida)

        if len(letrasacertadas) == len(musica_sem_repetidos):
            ganhou=True

    if ganhou==True:
        print("Isso! Consegui acertar uma música!")
        total_de_pontos+=1
    else:
        print(f"Vish, essa tava difícil, a música era {musica}. Espero acertar a próxima!")

print(f"Consegui acertar {total_de_pontos} músicas de {N}!")

if total_de_pontos/N <=0.5:
    print("Poxa, eu conseguiria ter ido bem melhor, vou escutar todos os álbuns em repeat!")
elif total_de_pontos/N<=0.75:
    print("Foi um bom resultado, vou começar a escutar mais músicas do Kanye West.")
elif total_de_pontos/N<1:
    print("Estou quase chegando na perfeição! Só não consegui porque não gosto de todos os álbuns.")
else:
    print("Eu sou o próprio Kanye West.")