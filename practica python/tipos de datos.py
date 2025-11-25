#tipos de numeros
#numeros enteros aquellos que no tiene decimal, la palabra suele ser int
#(1-999999)
#numeros coma flotante en los flotantes es float
#(1.5 - 0.250)
#
#print(10) imprime en la pantalla lo que le digamos
#print(type("10"))
#
#caracter o cadena de caracteres (letras palabras o texto) strig se representa por str
#ej creo una variable y le doy un nombre

#nombre = "juan" o 'juan'
#esta cadena de caracteres se pueden definir entre doble comilla o simple
#otro ej
#frase = "me gusta usar el 'celular'" si quiero usar comillas dentro de la variable no pueden ser las mismas
#print(frase)

#tipo boolean solo pueden guardar datos de True O False se representa por bool
#juan = False
#print(type(juan))
#operadores logicos de bool operador "and" AND que hace referencia a la conjunción lógica Y. Para que este operador devuelva               A B and
#  verdadero los dos valores que comparamos tienen que ser verdaderos. Si imaginamos que estamos comparando dos valores
# A y B, este operador nos dice si A y B son verdaderas. En cualquier otro caso puede volver a falso.                                      v v v
#  El segundo operador es el operador OR que hace referencia a la disyunción lógica O. Este operador nos devolverá verdadero cuando        v f f
#  alguno de los valores que comparamos sea verdadero y en cualquier otro caso, es decir, si los dos valores son falsos,                   f v f
#  devolverá a falso. Esto es como responder a la pregunta de si A o B son verdaderos.                                                     f f f


#                                                                                                                                          A B or
#El segundo operador es el operador OR que hace referencia a la disyunción lógica O. Este operador nos devolverá verdadero cuando          v v v
#  alguno de los valores que comparamos sea verdadero y en cualquier otro caso, es decir, si los dos valores son falsos,                   v f v
#  devolverá a falso. Esto es como responder a la pregunta de si A o B son verdaderos.                                                     f v v
#                                                                                                                                          f f f
# 
# El último operador lógico es NOT que básicamente corresponde a la negación lógica y se aplica sobre un dato booleano devolviéndonos el opuesto
# Por ejemplo NOT TRUE es FALSE y NOT FALSE es TRUE, not v = f ---- not f = v
#ejemplo bool
"""
print("operador and")
print("Verdadero y Verdadero:", True and True)
print("Verdadero y Falso", True and False)
print("Falso y verdadero", False and True)
print("Falso y Falso", False and False )


print("operador or")
print("Verdadero y Verdadero:", True or True)
print("Verdadero y Falso", True or False)
print("Falso y verdadero", False or True)
print("Falso y Falso", False or False )

print("operador not")
print("not True", not True)
print("not False", not False)
"""