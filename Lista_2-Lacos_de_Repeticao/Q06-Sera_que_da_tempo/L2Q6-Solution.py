quantidade_veiculos=int(input())
acidente_info=input()
distancia_total=float(input())
codigo_serializacao=input()

#opção A - Jato Particular
tempoA=0
tempoA+=(36/60)*quantidade_veiculos
if acidente_info=="sim":
    tempoA+=20
tempoA+= (0.8*distancia_total)/(1089/60)   #temponojato
tempoA+= (0.2*distancia_total)  #temponocarro

#opção B - Seu ônibus personalizado
tempoB=0
tempoB+=(36/60)*quantidade_veiculos
if acidente_info=="sim":
    tempoB+=20
tempoB+= (distancia_total)/(40/60)

#opção C - Helicóptero
tempoC=0
tempoC+=5*(distancia_total/6)

codigo_desserializado="inicio"
for x in range(len(codigo_serializacao)):
    posicao=codigo_serializacao[x]
    if codigo_desserializado!="inicio":
        codigo_desserializado=codigo_desserializado+codigo_serializacao[x]
    else:
        codigo_desserializado=codigo_serializacao[x]
    if int(posicao)%2==0:
        codigo_desserializado=codigo_desserializado+"23"
    else:
        codigo_desserializado=codigo_desserializado+"78"


print("Análise das opções de transporte até o show!")
print(f"Opção A - Você chegará ao show em {(int(tempoA*10)/10)} minutos")
print(f"Opção B - Você chegará ao show em {(int(tempoB*10)/10)} minutos")
print(f"Opção C - Você chegará ao show em {(int(tempoC*10)/10)} minutos")
print("---")
print(f"Senha de serialização transformada: {codigo_desserializado}, guarde com segurança!")