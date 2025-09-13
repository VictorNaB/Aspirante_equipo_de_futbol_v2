from Claseaspirante import aspirante
from Mixfuncionalidades import *


Unaspirante=None
opcion1=None
opcion2=None
opcion3=None
print("-----------------------------")
print("Bienvenido a el club de promesas bananeras")
print("---------------------------------------------")
mostrarmenu=True
while mostrarmenu:
    print("-------------------")
    print("Menu de opciones")
    print("1.registrar un aspirante")
    print("2.Salir del programa")
    
    if Unaspirante is not None:
        print("3. Registrar pinolas")
        print("4.Menu de operaciones")
        print("--------------------------")
    opcionseleccionada=input("Por favor seleccione una opcion:")

    if opcionseleccionada in("1","2","3","4"):
        if opcionseleccionada=="1":
                print("-----------------------")
                print("Registro de un paciente")
                print("-----------------------")
                print("Digite los siguientes datos del paciente:")

                pedirNombre = True
                Nombre = None
                while pedirNombre:
                    nombreDigitado =  input("Digite su nombre: ")
                    if len(nombreDigitado) != 0:
                        Nombre = nombreDigitado
                        pedirNombre = False
                    else:
                        print("El nombre no puede estar vacio")
                        print("Por favor, ingrese un nombre que no esté vacio")

                añoNacimiento = None
                pedirAñoNacimiento = True
                while pedirAñoNacimiento:
                    añoNacimientoDigitado = input("Año de nacimiento: ")
                    if EsEntero(añoNacimientoDigitado):
                        añoNacimientoDigitado = int(añoNacimientoDigitado)
                        pedirAñoNacimiento=False
                    else:
                         print("ERROR: No digitó un número entero")
                añoNacimiento=añoNacimientoDigitado
       
                mesNacimiento = None
                pedirMesNacimiento = True
                while pedirMesNacimiento:
                    mesNacimientoDigitado = input("Mes de nacimiento: ")
                    if EsEntero(mesNacimientoDigitado):
                        mesNacimientoDigitado = int(mesNacimientoDigitado)
                        pedirMesNacimiento=False
                    
                    else:
                        print("ERROR: No digitó un número entero")
                mesNacimiento=mesNacimientoDigitado

                díaNacimiento = None
                dianacimientodigitado=None
                pedirDíaNacimiento = True
                while pedirDíaNacimiento:
                    dianacimientodigitado = input("Día de nacimiento: ")
                    if EsEntero(dianacimientodigitado):
                        dianacimientodigitado = int(dianacimientodigitado)
                        pedirDíaNacimiento=False
                    else:
                        print("Por favor ingrese un valor valido")
                diaNacimiento=dianacimientodigitado

        
    
                perdirdisparos=True
                Disparos=None
                disparosdigitados=None
                while perdirdisparos:
                    disparosdigitados=input("Ingrese los disparos realizados por el jugador:")
                    if EsEntero(disparosdigitados):
                        disparosdigitados=int(disparosdigitados)
                        perdirdisparos=False
                    else:
                        print("Por favor ingrese un valor valido")
        
                Disparos=disparosdigitados
                

    
                pedirdisparosapuerta=True
                disparosApuerta=None
                Apuertadigitados=None
                while pedirdisparosapuerta:
                    Apuertadigitados=input("Por favor ingrese los disparos a puerta:")
                    if EsEntero(Apuertadigitados):
                        Apuertadigitados=int(Apuertadigitados)
                        pedirdisparosapuerta=False
                    else:
                        print("Digite un valor valido")

                disparosApuerta=Apuertadigitados
                

    
                pedirgoles=True
                goles=None
                golesdigitados=None
                while pedirgoles:
                    golesdigitados=input("Por favor ingrese los goles realizados:")
                    if EsEntero(golesdigitados):
                        golesdigitados=int(golesdigitados)
                        pedirgoles=False
                    else:
                        print("digite un valor valido ")

                goles=golesdigitados
               
                Unaspirante= aspirante (Nombre,añoNacimiento,mesNacimiento,diaNacimiento,Disparos,disparosApuerta,goles)
                opcion1 = 1
                opcion2=0
                opcion3=0
                print("*************************************************")
                print("¡¡¡¡FELICITACIONES: aspirante regristrado de manera exitosa!!!!")
                print("Ahora puede realizar operaciones sobre este")
                print("*************************************************")

        elif opcionseleccionada == "3" :
            print("-------------------------------")
            print("A continuacion se registraran los resultados de intentos de pinolas de ",Unaspirante.Nombre)
            intentos = 9
            for indiceIntentos in range (0, intentos):
                pedirPinolas = True
                while pedirPinolas:
                    print("Ingrese las del intento ", indiceIntentos + 1, ":") 
                    cantidadPinolas = input("ingrese la cantidad de pinolas")
                    if EsEntero(cantidadPinolas):
                        Unaspirante.RegistrarPinolas(indiceIntentos,cantidadPinolas)
                        pedirPinolas = False
                    else:
                        print("ERROR: No digitó un número entero")   
            

                
        elif Unaspirante is not None:
            if opcionseleccionada=="4":
                print("*************************************************")
                print("1. Calcular la edad actual")
                print("2. Determinar Categoria")
                print("3. Calcular efectividad")
                print("4. Calcular punteria")
                print("5. Determinar nivel de efectividad")
                print("6. Determinar nivel de punteria")
                print("7. Calcular proyeccion de goles")
                print("8. Calcular total pinolas")
                print("9. Calcular promedio pinolas")
                print("10. Identificar peor intento")
                print("11. Identificar mejor intento")
                print("12. Determinar resultado prueba pinolas")
                print("13. Determinar resultado prueba efectivdad y punteria")
                print("*************************************************") 
                opciónIngresada = input("Ingrese un número de acuerdo a la acción que desea realizar: ")
                if opciónIngresada in ("1", "2", "3", "4", "5", "6","7","8","9","10","11","12","13"):
                    if opcionseleccionada=="1":
                        print("La edad de",Unaspirante.Nombre,"es",Unaspirante.Calcular_Edad())
                    elif opcionseleccionada == "2":
                        print ("Su categoria es",Unaspirante.DeterminarCategoría()) 
                    elif opcionseleccionada=="3":
                        print("Su efectividad es",Unaspirante.efectividad())
                    elif opcionseleccionada == "4":
                        print (Unaspirante.Nombre,"es",Unaspirante.Punteria())
                    elif opcionseleccionada== "5":
                        print (Unaspirante.Nombre,"es",Unaspirante.niveldeefectividad())
                    elif opcionseleccionada== "6":
                        print (Unaspirante.Nombre,"es",Unaspirante.nivelpunteria())
                    elif opcionseleccionada == "7":
                        print (Unaspirante.Nombre,"es",Unaspirante.proyecciongoles())
                    elif opcionseleccionada=="8":
                        print("Realizo un total de:",Unaspirante.CalcularTotalPinolas())
                    elif opcionseleccionada=="9":
                        print("El promedio de pinalas fue de:",Unaspirante.CalcularPromedioPinolas())
                    elif opcionseleccionada=="10":
                        print("El peor intento fue :",Unaspirante.IdentificarPeorIntento())
                    elif opcionseleccionada=="11":
                        print("El mejor intento fue :",Unaspirante.IdentificarMejorIntento())
                    elif opcionseleccionada=="12":
                        print("El aspirante", Unaspirante.DeterminarResultado())
                    elif opcionseleccionada=="13":
                        print("El aspirante",Unaspirante.Esaceptado(),"de punteria y efectividad")

        elif opcionseleccionada == "2":
            mostrarmenu = False
            print("---------------------------------")
            print("Gracias por preferir nuestro programa")
            print("------------------------------------------")
                    


                    



 
