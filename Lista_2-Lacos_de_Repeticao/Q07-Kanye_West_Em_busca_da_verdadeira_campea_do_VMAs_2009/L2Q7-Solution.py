quantidade_alunos=int(input())
b=0
t=0
for x in range(quantidade_alunos):
    resposta=input()
    if resposta == "beyonce":
        print(f"Aluno {(x+1)} votou na Beyoncé.")
        b+=1
    else:
        print(f"Aluno {(x+1)} votou na Taylor Swift.")
        t+=1
print("Contagem de votos:")
print(f"Taylor Swift: {t} votos")
print(f"Beyoncé: {b} votos")

if t>b:
    print(f"Taylor Swift venceu com {t} votos! Kanye West tá irritado com isso.")
if b>t:
    print(f"Beyoncé venceu com {b} votos! Será que Kanye West estava certo?")

if t==b:
    print("Empate! Iniciando rodada de debate.")
    print("Alunos, agora é a sua chance de convencer os outros a mudar de voto!")
    for x in range(quantidade_alunos):
        mudar=input()
        if mudar=="sim":
            nomemudar=input()
            if nomemudar == "beyonce":
                print(f"Aluno {x+1} mudou seu voto para Beyoncé.")
                b+=1
            else:
                print(f"Aluno {x+1} mudou seu voto para Taylor Swift.")
                t+=1
        else:
            print(f"Aluno {x+1} não mudou seu voto.")
    
    print("Nova contagem de votos após o debate:")
    print(f"Taylor Swift: {t} votos")
    print(f"Beyoncé: {b} votos")

    if t>b:
        print(f"Taylor Swift venceu com {t} votos! Kanye West tá irritado com isso.")
    if b>t:
        print(f"Beyoncé venceu com {b} votos! Será que Kanye West estava certo?")
    if b==t:
        print("Aldo, como presidente do evento, tem o voto decisivo.")
        decisivo=input()
        if decisivo=="beyonce":
            print("Beyoncé é a vencedora com o voto decisivo de Aldo! Será que Kanye West estava certo?")
        else:
            print("Taylor Swift é a vencedora com o voto decisivo de Aldo! Kanye West tá irritado com isso.")