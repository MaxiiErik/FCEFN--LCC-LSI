/*ENUNCIADO
Se procesa los datos de los empleados de una tienda. De cada uno se conoce: nombre, DNI, sueldo.
Realizar un programa en lenguaje C, que usando funciones óptimas realice lo siguiente:
Generar una lista enlazada con punteros para cargar los datos de los empleados.
Mostrar los datos de los empleados sueldo mayor a $ 400.000. (Hacer una función recursiva)
Ingresar el DNI de un empleado y decir su nombre.
Eliminar los datos de los empleados con sueldo menor a $250.000 y mostrar la lista actualizada.
*/
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <malloc.h>
struct datos
{
    int dni;
    char nya[20];
    float sueldo;
};
struct nodo
{
    datos info;
    struct nodo *sig;
};
typedef nodo *puntero;

void crear(puntero &lista)
{
    lista = NULL;
}

void ingresar(puntero &lista)
{
    int i = 0;
    puntero nuevo;
    while (i == 0)
    {
        nuevo = (puntero)malloc(sizeof(struct nodo));
        printf("Ingrese el nombre y apellido del empleado:\n");
        fflush(stdin);
        gets(nuevo->info.nya);
        fflush(stdin);
        printf("DNI:\n");
        scanf("%d", &nuevo->info.dni);
        printf("SUELDO:\n");
        scanf("%f", &nuevo->info.sueldo);
        nuevo->sig = lista;
        lista = nuevo;
        printf("Ingrese 0 para continuar la carga, 1 para finalizar\n");
        scanf("%d", &i);
    }
}

void mostrarEmpleados(puntero lista)
{
    printf("Se mostrara la lista de empleados: \n");
    while (lista != NULL)
    {
        printf("Nombre: %s\nDNI: %d\nSueldo: %.2f\n", lista->info.nya, lista->info.dni, lista->info.sueldo);
        printf("======================================\n");
        lista = lista->sig;
    }
}

void mostrarSueldoMayor(puntero lista)
{
    puntero actual = lista;
    if (actual == NULL)
    {
        return;
    }
    else
    {
        if (actual->info.sueldo > 400000)
        {
            printf("Este empleado tiene un sueldo mayor a $400000\nNombre: %s\nDNI: %d\nSueldo: %.2f\n", actual->info.nya, actual->info.dni, actual->info.sueldo);
            printf("=======================================\n");        
        }
        mostrarSueldoMayor(actual->sig);
    }
}

void busqueda(puntero lista)
{
    int i;
    printf("Ingrese DNI del empleado: ");
    scanf("%d", &i);
    while (lista != NULL)
    {
        if (i == lista->info.dni)
        {
            printf("El nombre es: \n");
            puts(lista->info.nya);
            printf("======================================\n");
        }
        lista = lista->sig;
    }
}
void eliminar(puntero &lista)
{
    puntero borrar=NULL;
    puntero aux;
    aux=lista;
    while (aux!=NULL)
    {
        if (aux->info.sueldo<250000)
        {
            if (borrar==NULL)
            {
                lista=aux->sig;
                free(aux);
                aux=lista;
            }
            else
            {
                borrar->sig=aux->sig;
                free(aux);
                aux=borrar->sig;
            }    
        }
        else
        {
            borrar=aux;
            aux=aux->sig;
        }

    }
    
}

int main()
{
    puntero lista;
    crear(lista);
    ingresar(lista);
    mostrarSueldoMayor(lista);
    busqueda(lista);
    eliminar(lista);
    mostrarEmpleados(lista);
}
