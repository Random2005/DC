import Pyro5.api

@Pyro5.api.expose
class Calculater:
    def add(Self,a,b):
        return a+b

    def subtract(Self,a,b):
        return a-b

    def multiply(Self,a,b):
        return a*b

    def divide(Self,a,b):
        if b==0:
            return "cannot divisible"
        return a/b

daemon=Pyro5.api.Daemon()
uri= daemon.register(Calculater)

print("Remote Object URI: " , uri)
print("server is ready......")

daemon.requestLoop()