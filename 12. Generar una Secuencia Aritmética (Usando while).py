inicio = float(input("Ingresa el primer número de la secuencia: "))
diferencia = float(input("Ingresa la diferencia entre números: "))
maximo = float(input("Ingresa el número máximo hasta el cual continuar: "))

actual = inicio
while True:
    if actual <= maximo:
        print(actual)
        actual += diferencia
    else:
        break