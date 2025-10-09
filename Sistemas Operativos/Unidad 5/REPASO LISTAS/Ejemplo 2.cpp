//insertar, crear y mostrar

/*Supongamos creada una lista de números enteros (vacía), insertar varias componentes. El ingreso de 
componentes finaliza con cero.*/
#include <stdio.h>
#include<malloc.h>

struct nodo
{
    int numero;
    struct nodo *sig;
};
typedef struct nodo *puntero;

void crear (puntero **cabeza){
    cabeza=NULL;
}

void insertar (puntero **cabeza){
    int dato;
    puntero nuevo;
    printf("Ingrese el nuevo valor (0 para terminar): \n");
    scanf("%d",&dato);
    while (dato!=0)
    {
        nuevo=(puntero)malloc(sizeof(puntero));
        nuevo->numero=dato;
        nuevo->sig=cabeza;
        cabeza=nuevo;
        printf("Ingrese el nuevo valor (0 para terminar)");
        scanf("%d",&dato);
    }
}

void recorre (puntero cabeza){
    printf("Listado de datos:\n");
    while (cabeza!=NULL)
    {
        printf("%d",cabeza->numero);
        cabeza=cabeza->sig;
    }
    
}


int main (){
    puntero cabeza;
    crear (cabeza);
    insertar (cabeza);
    recorre (cabeza);//muestra
}

