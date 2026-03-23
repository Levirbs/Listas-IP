#input
D=int(input())
C=int(input())

tempo=D*3*36000 #tempo por dia em ticks

T=tempo/C

print(int(T))