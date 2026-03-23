def adicao(a, b):
    ad=a+b
    return ad

def subtracao(a, b):
    sub=a-b
    return sub

def multiplicacao(a, b):
    multi=a*b
    return multi

def divisao(a, b):
    div=a/b
    return div

def potenciacao(a, b):
    pot=a**b
    return pot

def radiciacao(a, b):
    rad=a**(1/b)
    return rad

quantidade_operacoes=int(input())

if quantidade_operacoes != -1:
    for x in range(quantidade_operacoes):
        acao=input()
        status_pokemon=int(input())
        valor_item=int(input())
        if acao == "Quero deixar meu Pokemon mais forte!":
            status_final=int(adicao(status_pokemon, valor_item))
            operacao="Adição"
        if acao == "Deixa eu testar esse cogumelo estranho…":
            status_final=int(subtracao(status_pokemon, valor_item))
            operacao="Subtração"
        if acao == "Vou evoluir meu Pokemon!":
            status_final=int(multiplicacao(status_pokemon, valor_item))
            operacao="Multiplicação"
        if acao == "Não! Essa comida diminui o ataque…":
            status_final=int(divisao(status_pokemon, valor_item))
            operacao="Divisão"
        if acao == "E se eu colocar essa Mega Stone…":
            status_final=int(potenciacao(status_pokemon, valor_item))
            operacao="Potenciação"
        if acao == "Essa Mega Stone está estranha…":
            status_final=int(radiciacao(status_pokemon, valor_item))
            operacao="Radiciação"
        
        print(f"Ao dar esse item eu esperava uma operação de {operacao} e com isso o status do meu Pokemon de {status_pokemon} foi para {status_final}")
    
    print("Agora tenho confiança que vou vencer!")

else:
    print("Acho que vou desistir, confio no meu Pokemon sem nenhum item!")