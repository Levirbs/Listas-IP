#input
X=int(input())
Z=int(input())

#calculando distancias
H = ((34 - X)**2 + (220 - Z)**2)**(1/2)

K = ((0 - X)**2 + (0 - Z)**2)**(1/2)

S = ((140 - X)**2 + (456 - Z)**2)**(1/2)

#output
print("Distancia para Hogsmeade: {:.2f}".format(H))
print("Distancia para Kakariko: {:.2f}".format(K))
print("Distancia para Solitude: {:.2f}".format(S))