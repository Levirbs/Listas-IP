num_animais=int(input())
registro=[]
while len(registro) != num_animais:
    comando=input()
    if comando == "REGISTRA":
        animal=input()
        if animal in registro:
            print(f"{animal} já foi registrado antes!")
        else:
            registro.append(animal)
            print(f"{animal} registrado com sucesso.")
    elif comando == "CORRIGE":
        if len(registro)!=0: 
            registro.pop()
            print("Último registro apagado com sucesso.")
        else:
            print("O catálogo ainda está vazio.")
    else:
        registro.clear()
        print("Catálogo redefinido com sucesso.")

print("Todos os animais foram registrados!")
print("")
print("Catálogo de animais:")
n=1
for x in registro:
    print(f"{n}º: {x}")
    n+=1