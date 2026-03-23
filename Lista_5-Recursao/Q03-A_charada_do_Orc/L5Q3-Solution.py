def fun_todas_presentes(palavras_frase, senha):
    # Caso base: se todas as palavras da frase foram encontradas na senha
    if not palavras_frase:
        return True

    primeira_palavra = palavras_frase[0]
    tamanho_palavra = len(primeira_palavra)
    i=0
    while i <= len(senha) - tamanho_palavra:
        existe = senha.startswith(palavras_frase[0], i)
        if existe == True:
            return fun_todas_presentes(palavras_frase[1:], senha)
        i+=1

    return False

n=1
ganhou=False
senha=input()
loop=True
while loop:
    frase=input()
    if frase != "Decifra-me ou te devoro!":
        frase=frase.split()
        if fun_todas_presentes(frase, senha) == True:
            print(f"Já sei, a senha é a frase número {n}")
            ganhou = True
            break
    else:
        loop=False
    n+=1

if ganhou == False:
    print("Pensou que me enganaria? A magia da recursão me disse que a senha não pode ser nenhuma dessas")
    