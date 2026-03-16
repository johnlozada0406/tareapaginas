# Problema: Estás diseñando un navegador web sencillo. Cada vez que el usuario visita una página, esta se guarda.
# El usuario quiere una función que le permita "retroceder" N pasos en su historial, pero con una condición: 
# si en el camino encuentra una página de "Error 404", el proceso de retroceso debe detenerse inmediatamente por seguridad.
# El Reto: Escribir una función recursiva retroceder(historial, pasos) que elimine las páginas visitadas una a una 
# hasta cumplir con el número de pasos o encontrar el error.

# eliminar paginas visitadas
# detenerse cuando sale error 404


paginas = ["animeflv","error 404","google","facebook","friv.com","juegoskizi","casino"]
pasos = int(input("Escribe el numero de paginas que quiere retroceder "))

def borrarpag(historial):
    borra = []
    for i in range (len(historial)-1):
        borra.append(historial[i])
    return borra

def retroceder(page, pasos): 
    if pasos == 0:
        print(page[len(page)-1])
        print(page)
        return page[pasos]
    elif page[len(page)-2] == "error 404":
        print("se ha generado un error")
        return 

    else:
        print(page[len(page)-1])
        page = borrarpag(page)
        return retroceder(page,pasos-1)

(retroceder(paginas,pasos))

