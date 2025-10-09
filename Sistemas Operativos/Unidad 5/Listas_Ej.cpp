#include <stdio.h>
#include <malloc.h>
#include <stdlib.h>
#include <conio.h>

struct nodo
{
    int dato;
    struct nodo *siguiente;
};

void insertarnodo(struct nodo **ar)
{
    int p = 1;
    while (p != 0)
    {
        struct nodo *nuevo_nodo = (struct nodo *)malloc(sizeof(struct nodo)); // asigno espacio para el nuevo nodo
        printf("Ingrese dato a asignar: ");
        scanf("%d", &nuevo_nodo->dato); // pido dato a asignar al nuevo nodo
        nuevo_nodo->siguiente = (*ar);  // establezco el puntero al siguiente nodo
        (*ar) = nuevo_nodo;             // establezco que el siguiente puntero apunte al que acabamos de crear
        printf("Ingrese 1 para seguir 0 para salir: ");
        scanf("%d", &p); // pido dato para seguir
    }
}

void imprimirLista(struct nodo *ar)
{
    printf("La lista es: ");
    while (ar != NULL)
    {
        printf("[%d]", ar->dato);
        ar = ar->siguiente;
    }
}

int main()
{
    struct nodo *ar = NULL;
    insertarnodo(&ar);
    imprimirLista(ar);
}