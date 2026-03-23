agricultura=list(input().split(" - "))
criação_de_animais=list(input().split(" - "))
pesca=list(input().split(" - "))
mineração=list(input().split(" - "))

print("Itens selecionados! Hora de iniciar a mesclagem... Simbora!")

loop=True

while loop:
    print("Combinando Itens...")
    I1=int(input())
    I2=int(input())
    I3=int(input())
    I4=int(input())
    print(f"Item para agricultura: {agricultura[I1]}")
    print(f"Item para criação: {criação_de_animais[I2]}")
    print(f"Item para pesca: {pesca[I3]}")
    print(f"Item para mineração: {mineração[I4]}")
    
    consideração=input()
    if consideração=="Gostei de ver! Ir atrás desses itens vai me render boas horas de diversão...":
        print("Meu dia tá garantido, obrigado pela ajuda Pega Móvel!")
        loop=False
    else:
        consideração2=input()
        if consideração2=="Essa máquina deve estar com defeito...":
            loop=False
            print("É... acho que já chega de Stardew por hoje...")