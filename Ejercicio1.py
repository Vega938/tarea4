#Alan Humberto Vega Millan 250169




print("\niNGRESE NUMEROS HASTA QUE EL USUARIO INGRESE 0\n")
suma = 0 
contar = 0 

n =int (input("\nIngrese número, 0 para terminar\n"))

while n != 0:
    suma +=n
    contar+=1

    n = float (input("\nIngrese numero, 0 para terminar \n"))

print(f"La suma de los números es {suma} y la cantidad {contar}")
