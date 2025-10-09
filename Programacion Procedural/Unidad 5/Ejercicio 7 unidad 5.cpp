/*Ejercicio 7 
La Federación Internacional de Futbol FIFA tiene el objetivo de recopilar información de los futbolistas de los últimos
4 mundiales (años 2022,2018,2014 y 2010). Para ello se está generando una nueva base de datos con información
acotada de dichos acontecimientos. De cada mundial se conoce: Nombre del país de realización y cantidad de
estadios, de cada futbolista: Nombre y apellido, país de residencia y cantidad de goles registrados.
Realizar un programa en C que a través de funciones óptimas permita:
//a) Generar un arreglo de lista a través de punteros con los datos de los jugadores para los distintos mundiales. El
ingreso de información se encuentra ordenada por año de mundial. Para cada mundial el ingreso de información
finaliza con el nombre de país igual a FIN. 
b) Para un mundial ingresado por teclado, realizar una función que devuelva al programa principal la cantidad de
jugadores de Argentina y cantidad de jugadores con más de 5 goles realizados. Realizar una función recursiva
que devuelva un dato por parámetro y el otro que lo calcule la función.
c) Eliminar un jugador cuyo nombre y apellido es ingresado por teclado.
d) Generar una nueva estructura con todos aquellos jugadores que por mundial hayan convertido 3 o más goles. 


*/
#include <stdio.h>
#include<string.h>
#include<malloc.h>
#include <stdlib.h>
#define N 1

struct jugadores
{
    char nya[30];
    char pais[20];
    int goles;
};

struct puntero
{
    jugadores dato;
    struct puntero *sig;
};


struct mundial
{
    char pais[30];
    int cantE;
    puntero *cab;
};


void carga(mundial arreglo[N]){
    int x=0;
    static int i=0;
    if(i<N)
    {
        printf("Ingrese el nombre del PAIS del mundial %d: (FIN para finalizar la carga) \n",i+1);
        scanf("%s",&arreglo[i].pais);
        if (strcmp(arreglo[i].pais,"FIN")==0)
        {
            i=i+10;
        }
        else{
            printf("Ingrese cantidad de estadios del mundial %d: \n",i+1);
            scanf("%d",&arreglo[i].cantE);
            arreglo[i].cab=NULL;
            jugadores jugador;
            printf("Ingrese los datos de los jugadores para el mudial %d: \n",i+1);
            while (x==0)
            {
                printf("Nombre y apellido: \n");
                fflush(stdin);
                gets(jugador.nya);
                fflush(stdin);
                printf("Pais de residencia: \n");
                scanf("%s",&jugador.pais);
                printf("Cantidad de goles: \n");
                scanf("%d",&jugador.goles);
                struct puntero *nuevoNodo=(puntero *)malloc(sizeof(struct puntero));
                nuevoNodo->dato=jugador;
                nuevoNodo->sig=NULL;
                if (arreglo[i].cab== NULL)
                {
                    arreglo[i].cab=nuevoNodo;
                }
                else
                {
                    struct puntero *actual=arreglo[i].cab;
                    while (actual->sig!=NULL)
                    {
                        actual=actual->sig;
                    }
                    actual->sig=nuevoNodo;
                    
                }
                printf("Ingrese 0 para continual la carga de jugadores, o 1 para finalizar\n");
                scanf("%d",&x);
            }
            x=0;
            i++;
        }
        carga(arreglo);
    }
    else{
        printf("Finalizo la carga.\n");
        i=0;
    }
    
}

void muestra (mundial arreglo[N]){
    printf("Los datos de los mundiales y jugadores son: \n");
    for (int i = 0; i < N; i++)
    {
        printf("MUNDIAL %d \nPais: %s\nCantidad de estadios: %d\n",i+1,arreglo[i].pais,arreglo[i].cantE);
        printf("Jugadores: \n");
        struct puntero *actual=arreglo[i].cab;
        while (actual!=NULL)
        {
            printf("Nombre y apellido: %s\nPais de residencia: %s\nGoles: %d\n",actual->dato.nya,actual->dato.pais,actual->dato.goles);
            actual=actual->sig;
        }
        
    }
    
}

void busquedArgenta(mundial arreglo[N], int mund,int &jugAR){
    static int masde5=0;
    if (mund>=1 && mund<=N)
    {
        struct puntero *actual=arreglo[mund-1].cab;
        while (actual!=NULL)
        {
            if (strcmp(actual->dato.pais, "argentina")==0)
            {
                jugAR++;
            }
            if (actual->dato.goles>5)
            {
                masde5++;
            }
            actual=actual->sig;
            
        }
    }
    else
    {
        printf("Numero de mundial no valido.\n");
    }
    printf("La cantidad de jugadores argentinos con mas de 5 goles son: %d\n",masde5);
}

void eliminarjugador(mundial arreglo[N], char eliminar[20]){
    static int i=0;
    if (i<N)
    {
        puntero *p=arreglo[i].cab;
        while (p!=NULL)
        {
            if (stricmp(p->dato.nya,eliminar)==0)
            {
                p=p->sig;
            }
            if (p->sig!=NULL && strcmp(p->sig->dato.nya,eliminar)==0)
            {
                p->sig=p->sig->sig;
                return
            }
            p=p->sig; 
            i++;
        }
        eliminarjugador(arreglo,eliminar);
        
    }
    
}

void generarlista(mundial arreglo[N], puntero *&cabeza){
    static puntero *p=arreglo.cab;
    if (p!=NULL)
    {
        if (p->dato.goles>=3)   
        {
            puntero *nuevo;
            nuevo=(puntero) malloc(sizeof(struct puntero));
            strcpy(nuevo->dato.nya,p->dato.nya);
            strcpy(nuevo->dato.pais,p->dato.pais);
            nuevo->dato.goles=p->dato.goles;
            nuevo->sig=NULL;
            if (cabeza==NULL)
            {
                cabeza=nuevo;
            }
            else
            {
                cabeza->sig=nuevo;
                p=p->sig;
            }
            generarlista(arreglo, cabeza);
            
            
        }
        else
        {
            /* code *///////////////////////////////////////////////////////
        }
        
        
    }
    
}



int main(){
    int mund,jugAR=0;
    char eliminar[20];
    mundial arreglo[N];
    puntero *cabeza=NULL;
    carga(arreglo);
    muestra(arreglo);
    printf("Ingrese el numero del mundial 1:2022; 2:2018; 3:2014; 4:2010\n");
    scanf("%d",&mund);
    printf("Para el mundial %d\n",mund);
    busquedArgenta(arreglo,mund,jugAR);
    printf("Cantidad de jugadores de argentina son: %d\n",jugAR);
    printf("Ingrese el nombre y apellido del jugador a eliminar: \n");
    gets(eliminar);
    eliminarjugador(arreglo,eliminar);
    muestra(arreglo);
    generarlista(arreglo,&cabeza);

}


