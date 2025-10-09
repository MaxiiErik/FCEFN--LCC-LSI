/*Búsqueda de una componente de una lista
Para buscar una componente específica en la lista, se la debe recorrer desde el principio hasta encontrar 
la componente o hasta llegar al final de la lista si es que la componente buscada no pertenece a la misma.*/

#include<stdio.h>
#include<malloc.h>

struct nodo
{
    int nro;
    struct nodo *sig;
};
typedef struct nodo *puntero;

void crear (puntero *cabeza){
    cabeza=NULL;
}
void insertar (puntero *cabeza){
    int dato;
    puntero nuevo;
    printf("Ingrese el nuevo valor (0 para terminar)\n");
    scanf("%d",&dato);
    while (dato!=0)
    {
        nuevo=(puntero)malloc(sizeof(puntero));
        nuevo->nro=dato;
        nuevo->sig=cabeza;
        cabeza=nuevo;
        printf("Ingrese el nuevo valor");
        scanf("%d",&dato);
    }
    
}

void busca( puntero cabeza, int numero){
    while (cabeza!=NULL && cabeza->nro!=numero){}
    {
        cabeza=cabeza->sig;
    }
    if (cabeza==NULL)   
    {
        printf("El numero no esta en la lista");
    }
    else
    {
        printf("Se encntro el nunero en la lista");
    }
    
    
    
}

int main(){
    puntero cabeza;
    int numero;
    crear (cabeza);
    insertar (cabeza);
    printf("Ingrese el nunero a buscar: \n");
    scanf("%d",&numero);
    busca (cabeza,numero);
}
