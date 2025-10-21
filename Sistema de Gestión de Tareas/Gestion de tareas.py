def agregar_tarea(tareas):
    tarea = input("Agregue una tarea: ").capitalize()
    #Comprobar una tarea que no sea vacia
    if tarea.strip():
        indice = input("Coloque el indice de dicha tarea: ").strip()
        #comprobar que introduzca un indice correctamente
        if indice.isdecimal():
            tareas[indice] = {"descripcion": tarea , "completada": False} 
            print("Tarea añadida correctamente")
        else:
            print("Por favor tiene que introducir un numero")
    else:
        print("Tarea no valida")

def marcar_completada(tareas):
    completada = input("Marque el indice: ")
    #Comprobacion si el indice esta en el diccionario
    if completada in tareas:
        #Marcarlo como completada en caso de estarlo
        tareas[completada]["completada"] = True     
        print("Tarea marcada correctamente") 
    else:
        print("Indice no encontrado")

def mostrar_tareas(tareas):
    print("------TAREAS-----")
    for indice in tareas:

        #Recorrer el indice y segun el caso del estado booleano de la tarea mostrar una opcion o la otra
        if tareas[indice]["completada"] == True:
            print(f'{indice}. {tareas[indice]["descripcion"]} [✓]')
        else:
            print(f'{indice}. {tareas[indice]["descripcion"]} [✗]')
      
def eliminar_tarea(tareas):
    eliminar = input("Maque el indice: ")
    #Comprobacion si el indice esta dentro del diccionario
    if eliminar in tareas:
        #En caso de estarlo eliminar la tarea
        del tareas[eliminar]
        print("Tarea eliminada correctamente")
    else:
        print("Indice no encontrado")

def guardar_tareas(tareas):
    #Guardar las tareas con opcion w
    with open("tareas.txt",'w',encoding='UTF-8') as fichero_subir:
                        for indices in tareas:
                            #Recorrer el diccionario y segun el caso booleano de la tarea marcar con [✓] o [✗] si no esta completada
                            if tareas[indices]['completada'] == True:
                                fichero_subir.write(f'{indices}. {tareas[indices]['descripcion']} [✓]\n')
                            else:
                                fichero_subir.write(f'{indices}. {tareas[indices]['descripcion']} [✗]\n')

def cargar_tareas(tareas):
    #Cargamos el fichero
    try:
        with open("tareas.txt",'r',encoding='UTF-8') as fichero_cargar:
                #Cada linea dentro de una lista
                lista = fichero_cargar.readlines()
                #Recorrer los valores del diccionario
                for valores in lista: 
                    #Para obtener los indices 
                    indices = valores.strip()[0]
                    #Tuve que dividir dos veces para poder asi sacar solo los datos
                    datos = valores.strip().split(".")[1].split("[")[0].strip()
                    #Dividi por espacios y se que el ultimo elemento es [✓] o [✗]
                    estado = valores.strip().split()[-1]

                    #Segun el estado que sea fui añadiendolo al diccionario
                    if estado == "[✗]":
                        tareas[indices] = {'descripcion': datos, 'completada':False}
                    else:
                         tareas[indices] = {'descripcion': datos, 'completada':True}
    #En caso de no estar que no se pare el programa 
    except FileNotFoundError:
        #En este caso mostrando un saludo amigable
        print("Bienvenido")

def menu():
    #Creacion del diccionario
    tareas = {}
    cargar_tareas(tareas)        
    while True:
        #Mostrar el menu constantemente mediante un bucle while y condicionales
        print("\n----- MENÚ PRINCIPAL -----")
        print("1. Agregar tarea")
        print("2. Marcar tarea como completada")
        print("3. Mostrar todas las tareas")
        print("4. Eliminar tarea")
        print("5. Salir")
        opcion = input("Seleccione una opción (1-4): ")
        
        #Segun la opcion que escoga el usuario realizar una tarea
        if opcion == "1":
            agregar_tarea(tareas)

        elif opcion == "2":
            marcar_completada(tareas)

        elif opcion == "3":
            mostrar_tareas(tareas)

        elif opcion == "4":
            eliminar_tarea(tareas)
        
        elif opcion == "5":
            while True:
                eleccion = input("¿Desea guardar los cambios?(S/N): ").upper()
                #Solicita al usuario si desea guardar o no
                if eleccion == "S":
                    print("Cambios guardados correctamente")
                    guardar_tareas(tareas)
                    break    
                elif eleccion == "N":
                    break
                else:
                    print("Por favor presione S o N")
            #Sea que eliga si o no mostrara este mensaje
            print("Cerrando programa....\n")
            #Y saldra del bucle principal mediante este break
            break
        else:
            print("Por favor selecciona una de las opciones dadas")   
#LLamada a la funcion menu() que contiene el menu y que a su vez llama a las demas funciones
menu()



