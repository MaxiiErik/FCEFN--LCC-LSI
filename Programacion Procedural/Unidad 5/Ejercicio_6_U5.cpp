#include <stdio.h>
#include <conio.h>
#include <stdlib.h>
#include <time.h>
#include <string.h>

struct nodo
{
    int dato;
    struct nodo *siguiente;
};

void carga(struct nodo **lista, int i, int p)
{
    int x;
    if (p == 0)
    {
        return;
    }
    else
    {
        struct nodo *nuevoNodo = (struct nodo *)malloc(sizeof(struct nodo));
        printf("Ingrese el dato a asignar: ");
        scanf("%d", &x);
        while (x < 0)
        {
            printf("Ingrese otro dato (positivo): ");
            scanf("%d", &x);
        }
        nuevoNodo->dato = x;
        nuevoNodo->siguiente = (*lista);
        (*lista) = nuevoNodo;
        printf("Ingrese 1 para seguir, 0 para salir: ");
        scanf("%d", &p);
        carga(lista, i + 1, p);
    }
}

int mostrarLista(struct nodo *lista)
{
    int var = 0;
    printf("\nLa lista es: ");
    while (lista != NULL)
    {
        printf("[%d]", lista->dato);
        lista = lista->siguiente;
        var++;
    }
    return (var);
}

void orden(struct nodo *lista, int var)
{
    struct nodo *puntero;
    puntero = lista;
    int aux, k = -1;
    int cota = var - 1;
    while (k != 1)
    {
        k = 1;
        for (int i = 0; i < cota; i++, lista = lista->siguiente)
        {
            if (lista->dato > lista->siguiente->dato)
            {
                aux = lista->dato;
                lista->dato = lista->siguiente->dato;
                lista->siguiente->dato = aux;
                k = i;
            }
        }
        lista = puntero;
        cota = k;
    }
}

void busquedaU(struct nodo *lista, int p)
{
    for (int i = 0; i < p; i++, lista = lista->siguiente)
    {
        if (lista->siguiente == NULL)
        {
            if (lista->dato % 2 == 0)
            {
                printf("\nEl ultimo elemento (%d), es par", lista->dato);
            }
            else
            {
                printf("\nEl ultimo elemento (%d), no es par", lista->dato);
            }
        }
    }
}

void inversa(struct nodo **lista, int p)
{
    if (*lista == NULL || p < 2)
    {
        return;
    }
    struct nodo *prev = NULL;
    struct nodo *current = *lista;
    struct nodo *next;

    while (current != NULL)
    {
        next = current->siguiente;
        current->siguiente = prev;
        prev = current;
        current = next;
    }

    *lista = prev;
}

int buscarN(struct nodo *lista, int p)
{
    int val, var = 0;
    printf("\nIngrese valor a buscar en la lista: ");
    scanf("%d", &val);
    while ((val != lista->dato) && (var < p))
    {
        lista = lista->siguiente;
        var++;
    }
    if (var > p)
    {
        return (-1);
    }
    else
    {
        return (var);
    }
}

int main()
{
    int x, p, j;
    struct nodo *lista = NULL;
    carga(&lista, 0, 1);
    p = mostrarLista(lista);
    orden(lista, p);
    mostrarLista(lista);
    busquedaU(lista, p);
    inversa(&lista, p);
    mostrarLista(lista);
    j = buscarN(lista, p);
    if (j == -1)
    {
        printf("El elemento no se encontro en la lista");
    }
    else
    {
        printf("El elemento se encontro en la posicion %d de la lista", j + 1);
    }
}