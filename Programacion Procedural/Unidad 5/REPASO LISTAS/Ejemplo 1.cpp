#include <stdio.h>
#include<malloc.h>
struct nodo //se crea la estructura de la lista. Siempre tiene el mismo formato
{
    int nro;
    struct nodo *sig;
};

void crear (nodo &cabeza){//se envia por direccion
    cabeza=NULL;//siempre es necesario NULL la cabeza
    
}

void insertar (nodo &cabeza){
    nodo *nuevo; //se crea un nuevo NODO, el cual se enlazara con la cabeza
    nuevo=(nodo)malloc(sizeof(nodo)); //pide espacio en memoria del mismo tamaño del NODO. Se hace siempre para elementos nuevos
    printf("Ingrese el nuevo valor de la lista: \n");
    scanf("%d",&nuevo->nro);// se guarda en la lista
    nuevo->sig=cabeza;//se le asigna al nodo siguiente el valor de la cabeza, NULL.
    cabeza=nuevo;// se le asigna a la cabeza el valor de NUEVO.
}

int main(){
    nodo cabeza;//se declara el nombre de la lista.
    crear(cabeza); //se crea la cabeza de la lista.
    insertar(cabeza); //se insertan elementos a la lista, se enlazan con la cabeza
}


