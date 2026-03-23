n=int(input())
pontos=0
media=0

for x in range(n):
    boa_pratica=input()
    if boa_pratica == "Programar utilizando uma boa IDE":
        pontos+=3
    elif boa_pratica == "Códigos limpos e organizados" or boa_pratica == "Assistir às aulas do REDU" or boa_pratica == "Tirar dúvidas com os monitores e professores":
        pontos+=10
    elif boa_pratica == "Nomenclatura objetiva e de fácil identificação de variáveis":
        pontos+=7
    elif boa_pratica == "Comentários significativos" or boa_pratica == "Evitar repetições desnecessárias de códigos":
        pontos+=5
    
    elif boa_pratica == "Programar sem utilizar IDE" or boa_pratica == "Nomenclatura confusa e difícil de identificar variáveis":
        pontos+=-5
    elif boa_pratica == "Código bagunçado e mal estruturado":
        pontos+=-6
    elif boa_pratica == "Não tirar dúvidas com professores e monitores":
        pontos+=-10

if n!=0:
    if pontos <0:
        media=0
    elif pontos>10:
        media=10

    media=pontos/n

    if media < 3:
        print("É melhor voltar a cantar mesmo!")
    elif media <7:
        print("Vai precisar se esforçar um pouco mais, meu cantor!")
    elif media==7:
        print("Na conta certa!")
    elif media<9:
        print("Nasceu para programar!")
    else:
        print("Já pode ser chamado de Kanye, the dev, West!")

else:
    print("É melhor voltar a cantar mesmo!")