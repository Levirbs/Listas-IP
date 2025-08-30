P = int(input())  # Quantidade total de packs de ferro

V = P // 3  # Quantidade de packs para cada vila (divisão inteira)
F = P % 3   # Quantidade de packs a serem descartados (resto da divisão)

print(str(V))
print(str(F))