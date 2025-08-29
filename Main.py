# crea una funcion que valide un nombre en la base de datos

bdName = "Masturba Sombras"
password= "ms-wilver"

def validarSession(n,p):
    if n == bdName and p == password:
        return "sesion inicia con exito"
    else:
        return "error de sesion"
    
validarSession("Masturba Sombras","ms-wilver")


# hagame una funcion que sume dos numeroa 
def sumar(a,b):
    return a + b

sumar(10,5)

# hagame una funcion que imprima 20 veces un numero
def imprimir():
    for i in range(1,20)+1:
        print(i)
imprimir()

