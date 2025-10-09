 // Incluimos la biblioteca estandar de C
#include <stdio.h>
// Incluimos para utilizar malloc y free
#include <stdlib.h>

// Declaramos la estructura de la lista
struct nodo
{
    int dato;               // El dato que contendra cada nodo
    struct nodo *siguiente; // Puntero al siguiente nodo en la lista
};

// Creamos una funcion que nos permita insertar nuevos nodos en la lista
void insertarNodo(struct nodo **inicio, int nuevo_dato)
{
    // Reservamos memoria para el nuevo nodo
    struct nodo *nuevo_nodo = (struct nodo *)malloc(sizeof(struct nodo));
    // Asignamos el dato al nuevo nodo
    nuevo_nodo->dato = nuevo_dato;
    // El siguiente nodo del nuevo nodo sera el que antes era el inicio
    nuevo_nodo->siguiente = (*inicio);
    // El inicio de la lista ahora es el nuevo nodo
    (*inicio) = nuevo_nodo;
}

// Creamos una funcion que nos permita imprimir la lista
void imprimirLista(struct nodo *node)
{
    while (node != NULL)
    {
        printf(" %d ", node->dato);
        node = node->siguiente;
    }
}

// Funcion main
int main()
{
    // Creamos el nodo inicio
    struct nodo *inicio = NULL;
    insertarNodo(&inicio, 5);
    insertarNodo(&inicio, 10);
    insertarNodo(&inicio, 15);
    printf("La lista es: ");
    imprimirLista(inicio);
    return 0;
}
/*Este código en C crea una lista enlazada simple. Procedemos con la explicación correspondiente:

Comenzamos por incluir las bibliotecas en C que necesitaremos a lo largo del código. Posteriormente, definimos una estructura para los nodos de nuestra lista enlazada, cada uno de ellos tiene un dato y un puntero al siguiente nodo en la lista.

Después, definimos la función "insertarNodo". En ella, reservamos memoria para el nuevo nodo con malloc, le asignamos el dato y hacemos que el siguiente nodo del nuevo sea el que antes era el primero de la lista. Finalmente, hacemos que el inicio de nuestra lista sea el nuevo nodo.

La función "imprimirLista" ejecuta un ciclo "while", en donde imprime el dato de cada nodo, mientras existan nodos en la lista.

En la función main, creamos un nodo para el inicio e insertamos los nodos en la lista llamando a la función "insertarNodo". Al final, imprimimos la lista con la función "imprimirLista".*/