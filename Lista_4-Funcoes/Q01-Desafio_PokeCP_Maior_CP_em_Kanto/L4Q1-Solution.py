def calcular_CP(ataque, defesa, stamina, multiplicador):
    CP=(ataque * (defesa**0.5) * (stamina**0.5) * (multiplicador**2)) / 10
    return CP

def decidir(nome1, nome2):
    if len(nome1)>len(nome2):
        return nome1
    else:
        return nome2

lista_checados=[]
maior_CP=""
nome_maior_CP=""
loop=True
decisao=False
while loop:
    nome_pokemon=input()
    if nome_pokemon == "Fim":
        loop=False
    elif nome_pokemon in lista_checados:
        print("Opa, esse Pokémon já foi analisado.")
    else:
        qt_ataque=int(input())
        qt_defesa=int(input())
        qt_stamina=int(input())
        cp_multiplicador=float(input())
        CP=calcular_CP(qt_ataque, qt_defesa, qt_stamina, cp_multiplicador)
        
        if maior_CP == "":
            maior_CP = CP
            nome_maior_CP=nome_pokemon
        elif maior_CP<CP:
            maior_CP = CP
            nome_maior_CP=nome_pokemon
        elif maior_CP==CP:
            nome_maior_CP=decidir(nome_maior_CP, nome_pokemon)
            decisao=True
        
        lista_checados.append(nome_pokemon)
        print("Pokémon computado com sucesso.")

if decisao==False:
    print(f"O Pokémon com o maior CP na região de Kanto é: {nome_maior_CP}, com CP máximo de","{:.2f}".format(maior_CP))
else:
    print(f"Foi uma análise difícil, mas o Pokémon vencedor com maior CP é: {nome_maior_CP}, com CP máximo de","{:.2f}".format(maior_CP))