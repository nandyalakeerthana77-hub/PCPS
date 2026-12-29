def simple_interest(P,T,R):
    return P*T*R//100
P = int(input("enter P value:"))
T = int(input("enter T value:"))
R = int(input("enter R value:"))
print("simple interest:",simple_interest(P,T,R))