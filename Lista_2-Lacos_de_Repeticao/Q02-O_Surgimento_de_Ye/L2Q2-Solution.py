N=int(input())
aprovacao="Adorei a troca de nome! Ficou mais legal e próximo dos fãs!!!"
rejeicao="Não gostei. Muito sem graça, onde já se viu nome com duas letras?"
abstencao="Ainda estou me acostumando. Não tenho uma opinião formada sobre isso."
na=0
nr=0
nab=0

for x in range(N):
    resposta=input()
    if resposta == aprovacao:
        na+=1
    elif resposta == rejeicao:
        nr+=1
    else:
        nab+=1

print("A pesquisa terminou e os resultados foram os seguintes:")

print("Taxa de aprovação: {:.2f}".format(100*na/N))
print("Taxa de rejeição: {:.2f}".format(100*nr/N))
print("Taxa de abstenção: {:.2f}".format(100*nab/N))

if na>nr and na>nab:
    print("YES!!! Sabia que as pessoas gostariam!")
elif nr>na and nr>nab:
    print("Ops... Por essa eu não esperava.")
else:
    print("Bom... Vou olhar para o copo meio cheio!")