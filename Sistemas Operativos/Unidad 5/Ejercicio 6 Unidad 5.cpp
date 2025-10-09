#include <stdio.h>
#include <malloc.h>
#include <stdlib.h>
/*

Ejercicio 6
Realizar un programa que mediante funciones recursivas permita:
a) Generar una lista enlazada de números enteros positivos, ordenada en forma ascendente. Validar la entrada.
b) Escribir un mensaje indicando si el número del último nodo de la lista es par.
c) Mostrar la lista generada en forma inversa.
d) Ingresar un número y decir en qué lugar se encuentra.

*/

struct nodo
{
    int dato;
    struct nodo *siguiente;
};
typedef struct nodo *puntero;

void crear (puntero &lista){
    lista=NULL;
}

void insertar (puntero &lista){
    int num;
    int i=0;
    puntero nuevo;
    nuevo=(puntero)malloc(sizeof(nodo));
    while (i==0)    
    {
        printf("Ingrese el numero nuevo: \n");
        scanf("%d",&num);
        if (num>0)
        {
            nuevo->dato=num;
            nuevo->siguiente=lista;
            lista=nuevo;
        }
        else
        {
            printf("El numero debe ser positivo :< \n");
        }
        printf("Ingrese 0 para coninuar la carga de numeros, 1 para salir\n");
        scanf("%d",&i);
    }
}

void ordenar (puntero lista){
    puntero k,cota,p;
    int aux;
    cota=NULL;
    k=NULL;
    while (k!=lista)
    {
        k=lista;
        p=lista;
        while (p->siguiente!=cota)
        {
            if (p->dato>p->siguiente->dato)
            {
                aux=p->siguiente->dato;
                p->siguiente->dato=p->dato;
                p->dato=aux;
                k=p;
            }
            p=p->siguiente;
        }
    cota=k->siguiente;
    }   
}
void mostrar (puntero xp){
		
   if (xp!=NULL){
  	
  	printf("\n %d", xp->dato);
  	
  	xp=xp->siguiente;
  	
    mostrar (xp);
  	
  }else if (xp==NULL){
   return;	 	
  }
				
}

int indicar(puntero lista, int &esta){
    if (lista!=NULL)
    {
        if ((lista->siguiente==NULL)&&((lista->dato%2)==0))
        {
            esta=1;
        }
        else
        {
            esta=-1;
        }
        lista=lista->siguiente;
        indicar(lista,esta);
    }
    else
    {
        return esta;
    }
    
    
}


int main (){
    int p,esta;
    puntero lista;
    crear (lista);
    insertar(lista);
    ordenar(lista);
    mostrar(lista);
    p=indicar(lista,esta);
    if (p==1)
    {
        printf("El ultimo numero de la lista es par\n");
    }
    else
    {
        printf("El ultimo numero de la lista es impar\n");
    }
    
    
    
}












































/*void carga(nodo **lista){
    int i;
    while (i!=0)
    {
        struct nodo *nuevoNodo=(struct nodo *)malloc(sizeof(struct nodo));
        printf("Ingrese dato a asignar: ");
        scanf("%d",&i);
        while (i<0)
        {
            printf("El numero debe ser positivo :(, ingrse otro :< ");
            scanf("%d",&i);
        }
        nuevoNodo->dato=i;
        nuevoNodo->siguiente=(*lista);
        (*lista)=nuevoNodo;
        printf("Ingrese 1 para seguir o 0 para salir ");
        scanf("%d",&i);
    }
}

int mostrarlista(nodo *lista){
    int var=0;
    printf("La lista es: \n");
    while (lista!=NULL)
    {
        printf("%d\n",lista->dato);
        lista=lista->siguiente;
        var++;
    }
    return(var);
    
}

/*void ordenar(nodo *lista, int var){
    struct nodo *puntero;
    puntero=lista;
    int aux,k=-1;
    int cota=var-1;
    while (k!=-1)
    {
       k=1;
       for (int i = 0; i < cota; i++){
        lista=lista->siguiente;
        if (lista->dato > lista->siguiente->dato)   
        {
            aux=lista->dato;
            lista->dato=lista->siguiente->dato;
            lista->siguiente->dato=aux;
            k=i;
        }
        lista=puntero;
        cota=k;
       }
       
    }
    

}

int main (){
    int var;
    struct nodo *lista=NULL;
    carga(&lista);
    var=mostrarlista(lista);
    //ordenar(&lista,var);
    mostrarlista(lista);


}*/