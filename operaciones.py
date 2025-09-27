# Procedimientos y funciones
#a y b son parametros
def suma(a,b):
    r= a+b
    return r

def resta (a,b):
    r= a-b
    return r

def multiplicacion(a,b):
    return a*b

def division(a,b):
    if(b==0):
        return "Error:Division entre 0"
    return a/b