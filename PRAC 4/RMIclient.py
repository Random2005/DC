import Pyro5.api

uri=input("Enter Remote Object URI: ")

Calculater=Pyro5.api.Proxy(uri)

print("\nRemote Calculator")

a=float(input("Enter first number:  "))
b=float(input("Enter Second number:  "))

print("\nResults: ")
print("Addition = ",Calculater.add(a,b))
print("Subtraction = ",Calculater.subtract(a,b))
print("Multiplication = ",Calculater.multiply(a,b))
print("Division = ",Calculater.divide(a,b))

Calculater._pyroRelease()