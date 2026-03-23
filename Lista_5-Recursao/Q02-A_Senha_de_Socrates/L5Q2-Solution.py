def fun_mdc(a, b): #algoritimo de Euclides: O MDC de dois números a e b é o mesmo que o MDC de b e a % b
    if b == 0:
        return a
    else:
        return fun_mdc(b, (a % b))

N=int(input())
soma=0
for x in range(N):
    par=input().split(" ")
    mdc=fun_mdc(int(par[0]), int(par[1]))
    soma+=mdc
    print(f"O MDC entre {par[0]} e {par[1]} é {mdc}")

print()
print(f"A senha final foi {soma}")
