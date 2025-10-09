/*Modificación de una componente de la lista
Para modificar el valor de algún dato de un nodo de la lista, se debe recorrer desde el comienzo hasta 
encontrar el componente correspondiente.*/
#include<stdio.h>
#include<malloc.h>

struct nodo
{
    int numero;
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

void modifica (puntero cabeza){
    int viejo,nuevo;
    printf("Ingrese el numero que quiere cambia: \n");
    scanf("%d",&viejo);
    printf("Ingrese el nuevo numero: \n");
    scanf("%d",&nuevo);
    while ((cabeza!=NULL)&&(cabeza->numero!=viejo))
    {
        cabeza=cabeza->sig;
    }
    if (cabeza!=NULL)
    {
        cabeza->numero=nuevo;
    }
    else
    {
        printf("El numero no esta en la lista");
    }    
}

int main(){
    puntero cabeza;
    crear (cabeza);
    insertar(cabeza);
    modifica(cabeza);
}