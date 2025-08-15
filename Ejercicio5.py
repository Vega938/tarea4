#Alan Humberto Vega Millan 250169
#Supongamos que tenemos n grupos con m números, se necesita sumar e imprimir la suma por grupo, hasta que el usuario ingrese x 


print("Ingrese números y escriba 'x' para terminar un grupo.")
print("Si escribe 'x' inmediatamente, el programa se detiene.\n")

grupo = 1

while True:
    suma = 0
    print(f"--- Grupo {grupo}")

    while True: 
        dato = input ("\nIngrese un número o X para cerrar el grupo\n").lower() . capitalize()

        if dato == "X":
            break 
        try:
            numero = float(dato)
            suma+=1 
        except ValueError:
            print ("La entrada no es valida. Debe ser un número o X") 


        if suma == 0 and grupo == 1 : 
            print ("No hay datos, programa terminado")
            break 

        else:
            suma == 0 
            print ("Grupo vacío. Fin")


    print(f"Suma del Grupo {grupo}: {suma}\n")
    grupo += 1
        
