/*En el siguiente programa se utiliza la función insertarAlFinal para agregar un nodo al final de la lista 
generada.
*/

#include<stdio.h>
#include<malloc.h>
struct nodo
{
    int nro;
    struct nodo *sig;
};
typedef struct nodo *puntero;

void insertarAlFinal (puntero cabeza){
    puntero p,nuevo,anterior;
    nuevo=(puntero)malloc(sizeof(puntero));
    printf("Ingrese el nuevo valor:\n");
    scanf("%d",&nuevo->nro);
    nuevo->sig=NULL;
    if (cabeza==NULL)//controla si la lista esta vacia.
    {
        cabeza=nuevo;
    }
    else
    {
        p=cabeza; //resguarda a cabeza de las modificaciones siguientes
        while (p!=NULL)
        {
            anterior=p;
            p=p->sig;
        }
        anterior->sig=nuevo;
        printf("El nuevo elemento ha sido insertado al final de la lista");
    }
    
    
}

void main(void)
{
    puntero cabeza;
    crear(cabeza); // ídem a anterior
    insertar (cabeza); // ídem a anterior
    insertarAlFinal (cabeza);
}
