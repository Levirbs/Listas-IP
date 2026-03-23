#input
A=int(input())
L=int(input())
P=int(input())
H=int(input())

X=int((A+L+(abs(A-L)))/2)
Y=int((X+P+(abs(X-P)))/2)
M=Y*H
print(M)