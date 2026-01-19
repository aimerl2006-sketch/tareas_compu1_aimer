##################################################
# Nombre del Programa: Registrar Publicaciones   #
# de tesis de pregrado en un repositorio de      #
# Publicaciones y listarlas                      #
# Autor: Monica Tahan                            #
# Modificado por: Aimer Lopez.                   #
# Version: 1.1                                   #
# Descripcion: programa para registrar las       #
# publicaciones de Tesis de Pregrado de la Unexpo# 
##################################################

# INICIALIZANDO LAS VARIABLES NECESARIAS
# Agregamos una lista para poder guardar varias tesis
lista_publicaciones = [] 

autor = ''
tpublicacion = ''
year = 0
espec = ''
qpaginas = 0
idioma = ''
codigo = ''
categoria = ''
i = 0

# Variable para controlar que el programa no se cierre
continuar = True

print("=========================================================================================")
print("=Bienvenidos al programa de ingreso de Publicaciones de Tesis de Pregrado de la UNEXPO=")
print("=========================================================================================")

# Usamos un while para que el menu se repita
while continuar: 
    print("\nA continuación usted debe indicar la operación a realizar:")
    print("Escriba 1 para Ingresar Una Publicación.")
    print("Escriba 2 para Editar Una Publicación (Solo Autor).")
    print("Escriba 3 para Listar todas las publicaciones.")
    print("Escriba 4 para Buscar una publicación por título.")
    print("Escriba 5 para Salir.") # Agregue opcion de salir a mi gusto

    try:
        operacion = int(input("Su opción: "))
    except:
        operacion = 0 # Si ponen letras no falla

    if operacion == 1:
        print("--- INGRESAR DATOS ---")
        print("Indique el autor de la tesis: ")
        autor = input()
        print("Indique el Título de la publicación: ")
        tpublicacion = input()
        print("Indique el año de la publicación: ")
        year = int(input())
        print("Indique la especialidad de la tesis: ")
        espec = input()
        print("Indique la cantidad de páginas de la tesis: ")
        qpaginas = int(input())
        print("Indique el idioma de la tesis: ")
        idioma = input()
        
        codigo = str(i) + str(year) + espec
        i += 1 
        
        print("Indique la categoría de la tesis: ")
        categoria = input()

        tesis = {
              "Autor" : autor,
              "Titulo" : tpublicacion,
              "Year" : year,
              "Especialidad" : espec,
              "Paginas" : qpaginas,
              "Idioma" : idioma,
              "Codigo" : codigo,
              "Categoria" : categoria
            }
        
        # Guardamos la tesis en la lista general
        lista_publicaciones.append(tesis)

        print("=========================================================================================")
        print("Publicación registrada con éxito.")
        print("=========================================================================================")

    elif operacion == 2:
        print("--- EDITAR PUBLICACIÓN ---")
        buscar_titulo = input("Ingrese el Título exacto de la tesis a editar: ")
        encontrado = False
        
        for publicacion in lista_publicaciones:
            if publicacion["Titulo"] == buscar_titulo:
                print("Tesis encontrada. Autor actual:", publicacion["Autor"])
                nuevo_autor = input("Ingrese el nuevo nombre del Autor: ")
                publicacion["Autor"] = nuevo_autor
                print("¡Autor actualizado correctamente!")
                encontrado = True
        
        if encontrado == False:
            print("No se consiguió ninguna tesis con ese título.")

    elif operacion == 3:
        print("--- LISTADO DE PUBLICACIONES ---")
        if len(lista_publicaciones) == 0:
            print("No hay tesis registradas todavía.")
        else:
            print("Autor | Título | Año | Especialidad | Páginas | Idioma | Código | Categoría")
            print("---------------------------------------------------------------------------")
            for t in lista_publicaciones:
                print(t["Autor"]+" | "+t["Titulo"]+" | "+str(t["Year"])+" | "+t["Especialidad"]+" | "+str(t["Paginas"])+" | "+t["Idioma"]+" | "+t["Codigo"]+" | "+t["Categoria"])

    elif operacion == 4:
        print("--- BUSCAR POR TÍTULO ---")
        busqueda = input("Ingrese el título a buscar: ")
        encontrado = False

        for t in lista_publicaciones:
            if t["Titulo"] == busqueda:
                 print("=========================================================================================")
                 print("ENCONTRADO:")
                 print(t["Autor"]+" | "+t["Titulo"]+" | "+str(t["Year"])+" | "+t["Especialidad"])
                 print("=========================================================================================")
                 encontrado = True
        
        if encontrado == False:
            print("No se encontró ese título.")

    elif operacion == 5:
        print("Saliendo del programa...")
        continuar = False
        
    else:
        print("Opción no válida, intente de nuevo.")