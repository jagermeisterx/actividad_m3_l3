#Solicita al usuario ingresar un número. Si es mayor o igual a 18, imprime "Eres mayor de edad". Si no,  imprime "Eres menor de edad". 
x=input("Ingrese su edad: ")
edad=int(x)
if (edad>=18):
    print("Eres mayor de edad.")
else:
    print("Eres menor de edad.")

#2. Decisión múltiple con elif 
x=int(input("Ingrese un número del 1 al 7: "))
if(x==7):
    print("Excelente.")
elif(x==6):
    print("Muy bien")
elif(x==5):
    print("Bien.")
elif(x==4):
    print("Suficiente.")
elif(x<4):
    print("Insuficiente.")

#3. Condiciones anidadas 
x=int(input("Ingrese un número entero: "))
if(x>0):
    print("Número positivo.")
else:
    if(x<0):
        print("Número negativo.")
    else:
        print("Es cero.")

#4. condición de borde
x=int(input("Ingrese un número del 1 al 100: "))
if(x==1 or x==100):
    print("Estás en el límite permitido")
elif(x<100 and x>1):
    print("Dentro del rango.")
else:
    print("Fuera del rango.")
