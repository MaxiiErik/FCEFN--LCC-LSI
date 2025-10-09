/*Ejercicio 3 
Una consultora procesa los datos de 600 empresas. De cada empresa conoce: código de localidad (número entre 1 y 19), 
cantidad de empleados.
Construya un algoritmo que usando subprogramas permita:
1. Decir para cada localidad la cantidad de empresas.
2. Informar para cada localidad la cantidad promedio de empleados.*/
#include <stdio.h> /* Declaración librerías*/
#include <stdlib.h>
#include <string.h>
#include <time.h>
#define N 3
#define M 19

struct datos{
    int cant,acum;
};

void cerearloc (datos localidad[M]){
    int i;
    for (i=0;i<3;i++){
        localidad[i].cant=0;
        localidad[i].acum=0;
    }
}

void carga_empresas (datos localidad [M]){
    int i,loc,empleados;
    for (i=0;i<N;i++){
        printf ("Ingrese la localidad de la empresa (1-19): \n");
        scanf("%d",&loc);
        printf ("Ingrese la cantidad de empleados: \n");
        scanf("%d",&empleados);
        localidad[loc-1].cant=localidad[loc-1].cant+1;
        localidad[loc-1].acum=localidad[loc-1].acum+empleados;

    }
}

void mostarempleados(datos localidad [M]){
    int i,j,prom,totalempleados;
    
    for (j=0;j<N;i++){
        totalempleados=totalempleados+localidad[j].acum;
    }
    for (i=0;i<M;i++){
        prom=localidad[M-1].acum/totalempleados;
        printf("La cantidad de empresas en la localidad %d: %d \n",i+1,localidad[i].cant);
        printf("El promedio de empleados respecto al total de empresas es: %d \n",prom);
    }
}


int main (){
    datos localidad[M];
    cerearloc (localidad);
    carga_empresas (localidad);
    mostarempleados (localidad);

}











/*



void carga (datos empresas[N]){
    int i;
    for (i=0;i<N;i++){
        printf("Ingrese el codigo de localidad de la empresa (1-19) %d: \n",i+1);
        scanf("%d",&empresas[i].cod_loc);
        printf("Ingrese la cantidad de empleados: \n");
        scanf("%d",&empresas[i].cant_emple);
    }
}

void acumulador (datos empresas[N],int localidad[M]){
    int i,j;
    for (i=0;i<N;i++){
        if (empresas[i].cod_loc>0){
            localidad[]
        }
    }

}

int main (){
    datos empresas[N];
    int localidad[M];
    cerearloc(localidad);
    carga (empresas);
    acumulador (empresas,localidad);

}*/