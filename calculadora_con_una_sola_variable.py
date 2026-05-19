print("Calculadora con una sola variable!\n")

print("********************")
print("* Menu de opciones *")
print("********************")
print("1. Suma")
print("2. Resta")
print("3. Multiplicacion")
print("4. Division")
print("5. Division entera")
print("6. Exponente")
print("7. Modulo resto\n")

simbolo = input("Escribe la opcion deseada: ")

#SUMA
if(simbolo=="1"):
    print("Elegiste Suma\n")
    x = int(input("Introduce el primer numero: "))
    x += int(input("Introduce el segundo numero: "))
    print("El resultado de la suma es: ", x)


#RESTA
elif(simbolo=="2"):
    print("Elegiste Resta\n")
    x = int(input("Introduce el primer numero: "))
    x -= int(input("Introduce el segundo numero: "))
    print("El resultado de la resta es: ", x)



elif(simbolo=="3"):
    print("Elegiste Multiplicacion\n")
    x = int(input("Introduce el primer numero: "))
    x *= int(input("Introduce el segundo numero: "))
    print("El resultado de la multiplicacion es: ", x)




elif(simbolo=="4"):
    print("Elegiste Division\n")
    x = int(input("Introduce el primer numero: "))
    x /= int(input("Introduce el segundo numero: "))
    print("El resultado de la division es: ", x)



elif(simbolo=="5"):
    print("Elegiste division entera\n")
    x = int(input("Introduce el primer numero: "))
    x //= int(input("Introduce el segundo numero: "))
    print("El resultado de la division entera es: ", x)
    



elif(simbolo=="6"):
    print("Elegiste exponente\n")
    x = int(input("Introduce el primer numero: "))
    x **= int(input("Introduce el segundo numero: "))
    print("El resultado del exponencial es: ", x)



elif(simbolo=="7"):
    print("Elegiste modulo o resto\n")
    x = int(input("Introduce el primer numero: "))
    x %= int(input("Introduce el segundo numero: "))
    print("El resultado del modulo o resto es: ", x)
else:
    print("No has elegido ninguna opcion!")










