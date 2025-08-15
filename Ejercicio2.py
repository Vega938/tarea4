#Alan Humberto Vega Millan 250169
edadmenorH = None
edadmayorH = None 
edadmayorM = None
edadmenorM = None 
hombres = 0 
mujeres = 0 
usuarios_validos = 0 
usuarios_invalidos = 0 
promediohom = 0 
promediomuje = 0
promediogen = 0
sumahombre = 0
sumamujer = 0 
min = None 
max = None 

print ("\nINgrese el genero de 5 usuarios (H para hombre, M para mujer)\n")
print ("\n_________________________________________________________________________________________________________________________\n")

while usuarios_validos <5:
    genero = input(f"\nIngrese el género del usuario {usuarios_validos + 1 }\n").upper()
    
    if genero not in ["M", "H"]:
        print ("El dato es invalido, por favor ingresa H o M")
        usuarios_invalidos+=1 
        continue
    
    try: 
        edad = int(input("\nIngrese su edad: \n"))
    except ValueError:
        print ("Edad invalida debe ser un número entero")
        usuarios_invalidos+=1
        continue

    if genero == "H":
        edad = int (input("\nIngrese su edad\n")) 
        hombres +=1 
        usuarios_validos +=1
        sumahombre +=edad
        if edadmayorH is None or edad > edadmayorH:     

                edadmayorH = edad
        if edadmenorH is None or edad < edadmenorH:
                edadmenorH = edad

    elif genero == "M":
        edad =  int (input("\nIngrese su edad\n"))
        mujeres +=1 
        usuarios_validos +=1 
        sumamujer +=edad
        if edadmayorM is None or edad > edadmayorM:
                edadmayorM = edad
        if edadmenorM is None or edad < edadmenorM:
                edadmenorM = edad

        
    else:
        print("Entrada invalida. Por favor ingrese H para hombre, M para mujer")
        usuarios_invalidos+=1


promediohom = sumahombre / hombres if hombres > 0 else 0
promediomujer = sumamujer / mujeres if mujeres > 0 else 0
promediogen = (sumamujer + sumahombre) / usuarios_validos


print ("\n_________________________________________________________________________________________________________________________\n")
print("Resultados")
print (f"Hombres {hombres}")
print (f"Mujeres {mujeres}")
print (f"El número de datos invalidos es {usuarios_invalidos}")
print (f"El promedio de edad de hombres es {promediohom}")
print (f"EL promedio de edad de las mujeres es {promediomujer}")
print (f"El promedio general de edad entre hombres y muejeres es {promediogen}")
print (f"La edad menor en hombres es {edadmenorH}")
print (f"La edad mayor en hombres es {edadmayorH}")
print (f"La edad menor en mujeres es {edadmenorM}")
print (f"La edad mayor en mujeres es {edadmayorM}")

