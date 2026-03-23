def fun_tamanho_lista(lista):
    soma=0
    for x in lista:
        if isinstance(x, list):
            resultado=fun_tamanho_lista(x)
            soma+=resultado
            print(f"{resultado} -> {x}")
        else:
            soma+=x
    return soma

lista=[eval(input())]

fun_tamanho_lista(lista)
