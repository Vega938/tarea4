#Alan Humberto Vega Millan 250169

suma = 0 

while True: 

    entrada = (input ("\nIngrese el número para sumar (o presione q para salir)\n"))
    if entrada.lower( ) == "q":
        break 
    try: 
        numero = float (entrada)
        suma+= numero 
        print(f"Número agregado, suma actual {suma}")

    except ValueError:
        print ("Entrada invalida: por favor ingrese un número o q para salir")

print (f"\n La suma total de los números ingresados es {suma}")

