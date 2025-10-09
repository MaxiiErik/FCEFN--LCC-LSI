/*Ejercicio 8
La Facultad de Ciencias Exactas organizó el Congreso de Informática, y necesita administrar la información relativa a 
los 10 tutoriales que se proponen en dicho evento. 
Realizar un programa, que a través de un menú de opciones permita:
a) Ingresar los datos correspondientes a cada tutorial: número de tutorial (1-10) y título.
b) Registrar las inscripciones, ingresando el DNI del inscripto y el número de tutorial al que desea asistir. 
c) Eliminar alguna inscripción, en cuyo caso se ingresarán los mismos datos que en el ítem anterior.
d) Dado el número de un tutorial, mostrar su título y la cantidad de inscriptos en él.
e) Dado el DNI de una persona, informar el/los tutoriales (número y título) en los que se inscribió.
Nota: Para cada ítem emplear al menos una función recursiva.*/
#include <stdio.h>
#include<string.h>
#include<malloc.h>
#include <stdlib.h>

struct nodo
{
    int DNI;
    struct nodo *sig;
};

struct datosTUTO
{
    char titulo[20];
    nodo *inscriptos;
};

//a) Ingresar los datos correspondientes a cada tutorial: número de tutorial (1-10) y título.
void cargaTitulos(datosTUTO tutorial[10] ){
    static int i=0;
    if (i<10)
    {
        printf("Ingrese el titulo del tutorial %d\n",i+1);
        gets(tutorial[i].titulo);
        i++;
        cargaTitulos(tutorial);
    }
    else
    {
        printf("Se completo la carga de titulos \n");
    }
    
    
}

//b) Registrar las inscripciones, ingresando el DNI del inscripto y el número de tutorial al que desea asistir. 
void inscripciones (nodo xp, int dni){
    static int i=0;
    int dni;
    if (i==1)
    {
        if (numTuto>=1)
        {
            nodo *nuevo=(struct nodo*)malloc(sizeof(struct nodo));
            nuevo->DNI=dni;
            nuevo->sig=NULL;
            if (tutorial[numTuto-1].inscriptos==NULL)
            {
                tutorial[numTuto-1].inscriptos=nuevo;
            }
            else
            {
                nodo *actual=tutorial[numTuto-1].inscriptos;
                while (actual->sig!=NULL)
                {
                    actual=actual->sig;
                }
                actual->sig=nuevo;
                
            }
            
            
        }
        
    }
    
    
}

int main (){
    datosTUTO tutorial[10];
    cargaTitulos(tutorial);
    int opcion;
    printf("***************Menu de opciones:*****************\n1.Registrar Inscripcion.\n2.Salir\nIngrese una opcion: \n");
    scanf("%d",&opcion);
    switch (opcion)
    {
    case 1:
        int numTuto, dni;
        printf("Ingrese numero de tutorial (1-10)\n");
        scanf("%d",&numTuto);
        printf("Ingrese DNI del inscripto\n");
        scanf("%d",&dni);
        inscripciones(tutorial[numTuto-1],dni);
        break;

    
    default:
        break;
    }
    

}

