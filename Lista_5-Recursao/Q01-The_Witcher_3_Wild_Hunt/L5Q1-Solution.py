def fun_ele_login(n):
    if n <= 0:
        return 0
    else:
        if n % 2!=0:
            return n*3 + fun_ele_login(n-1)
        else:
            return n*2 + fun_ele_login(n-1)

def fun_ele_senha(N):
    if N == 0:
        return 1
    else:
        return N * fun_ele_senha(N-1)

entrada=input().split(":")

login=""
senha=""
for x in entrada:
    login+=str(fun_ele_login(int(x)))
    senha+=str(fun_ele_senha(int(x)))

print("As credenciais de acesso da área secreta da fortaleza foram decodificadas com sucesso!")
print(f"Login: {login}")
print(f"Senha: {senha}")