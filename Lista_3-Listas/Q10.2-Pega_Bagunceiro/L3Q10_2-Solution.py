possiveis_objetos=["B", "C", "L", "M", "T", "P", "t"]
planta_casa=input()
matriz_base=[]
nova_linha=[]
for x in planta_casa:
    if x in possiveis_objetos:
        nova_linha.append(x)
    else:
        nova_linha.append("#")
    if len(nova_linha) == 10:
        matriz_base.append(nova_linha)
        nova_linha=[]

q_cadeiras=planta_casa.count("C")
q_plantas=planta_casa.count("P")
q_lareiras=(planta_casa.count("L"))//2
q_tvs=(planta_casa.count("T"))//4
q_mesas=(planta_casa.count("M"))//4
q_tapetes=(planta_casa.count("t"))//4
q_camas=(planta_casa.count("B"))//6
q_total_moveis=q_cadeiras+q_plantas+q_lareiras+q_tvs+q_mesas+q_tapetes+q_camas

planta_casa_baguncada=input()
matriz_baguncada=[]
nova_linha=[]
for y in planta_casa_baguncada:
    if y in possiveis_objetos:
        nova_linha.append(y)
    else:
        nova_linha.append("#")
    if len(nova_linha) == 10:
        matriz_baguncada.append(nova_linha)
        nova_linha=[]

#quantidade de moveis adicionados
#quantidade de moveis removidos 
#quantidade de plantas removidas 
#quantidade de tapetes removidos 

q_cadeiras_b=planta_casa_baguncada.count("C")
q_plantas_b=planta_casa_baguncada.count("P")
q_lareiras_b=(planta_casa_baguncada.count("L"))//2
q_tvs_b=(planta_casa_baguncada.count("T"))//4
q_mesas_b=(planta_casa_baguncada.count("M"))//4
q_tapetes_b=(planta_casa_baguncada.count("t"))//4
q_camas_b=(planta_casa_baguncada.count("B"))//6
q_total_moveis_b=q_cadeiras_b+q_plantas_b+q_lareiras_b+q_tvs_b+q_mesas_b+q_tapetes_b+q_camas_b

q_moveis_removidos=0
q_moveis_adicionados=0
q_plantas_removidas=0
q_tapetes_removidos=0

if q_cadeiras != q_cadeiras_b:
    if q_cadeiras > q_cadeiras_b:
        q_moveis_removidos+=q_cadeiras-q_cadeiras_b
    else:
        q_moveis_adicionados+=q_cadeiras_b-q_cadeiras

if q_plantas != q_plantas_b:
    if q_plantas > q_plantas_b:
        q_moveis_removidos+=q_plantas-q_plantas_b
        q_plantas_removidas=q_plantas-q_plantas_b
    else:
        q_moveis_adicionados+=q_plantas_b-q_plantas

if q_lareiras != q_lareiras_b:
    if q_lareiras > q_lareiras_b:
        q_moveis_removidos+=q_lareiras-q_lareiras_b
    else:
        q_moveis_adicionados+=q_lareiras_b-q_lareiras

if q_tvs != q_tvs_b:
    if q_tvs > q_tvs_b:
        q_moveis_removidos+=q_tvs-q_tvs_b
    else:
        q_moveis_adicionados+=q_tvs_b-q_tvs

if q_mesas != q_mesas_b:
    if q_mesas > q_mesas_b:
        q_moveis_removidos+=q_mesas-q_mesas_b
    else:
        q_moveis_adicionados+=q_mesas_b-q_mesas

if q_tapetes != q_tapetes_b:
    if q_tapetes > q_tapetes_b:
        q_moveis_removidos+=q_tapetes-q_tapetes_b
        q_tapetes_removidos=q_tapetes-q_tapetes_b
    else:
        q_moveis_adicionados+=q_tapetes_b-q_tapetes

if q_camas != q_camas_b:
    if q_camas > q_camas_b:
        q_moveis_removidos+=q_camas-q_camas_b
    else:
        q_moveis_adicionados+=q_camas_b-q_camas

#quantidade de moveis que mudaram de lugar
q_moveis_movidos=0
if q_total_moveis>0 and q_total_moveis == q_total_moveis_b:
    for t in range(7):
        for i in range(6):
            for j in range(10):
                if matriz_base[i][j] == possiveis_objetos[t] and matriz_baguncada[i][j] != possiveis_objetos[t]:
                    q_moveis_movidos += 1
                    break

if matriz_base == matriz_baguncada:
    print("Ufa! A casa tá do jeitinho que eu deixei.")

elif (q_moveis_adicionados >= 1) and (q_moveis_movidos >= 2) and (q_plantas_removidas == 1) and (q_tapetes_removidos == 1):
    print("Caramba, a casa tá uma bagunça! Não sei quem foi o responsável.")

elif q_moveis_adicionados >= 3:
    print("Thomaz bagunçou a casa. Ele sempre enche a casa de bugiganga!!.")

elif q_moveis_movidos >= 5:
    print("João bagunçou a casa. Não aguento mais tudo fora do lugar! Toda vez isso.")

elif q_plantas_removidas >= 1:
    print("Poxa, Pedro Elias! Não basta vender toda a plantação de melões, ainda quer vender minha planta??")

elif q_total_moveis_b == 1 and q_camas_b == 1:
    print("CADÊ MEUS MÓVEIS?!?! SÓ FICOU A CAMA! Só pode ter sido Welton.")

else:
    print("Hum, tem algo diferente aqui... Deve ter sido só impressão minha.")