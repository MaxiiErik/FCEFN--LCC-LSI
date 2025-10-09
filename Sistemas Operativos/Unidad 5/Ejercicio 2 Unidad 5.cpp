/*Maximiliano Alcalá*/
/*Ejercicio 2
Se cuenta con información de los socios de un club provincial: DNI, edad, tipo y estado: “Activo “o “Inactivo”. Los
tipos de socios están determinados por letras: ‘A’: Socio deportivo, …, ‘J’: Socio Jubilado. La cantidad de socios se
ingresa por teclado.  
Escribir un programa en C que permita: 
a) Cargar los datos en una estructura adecuada. (Validar el ingreso, suponiendo que el tipo de socio varía entre ‘A’
y ‘J‘) 
b) Para un tipo de socio determinado, mostrar los DNI de los socios que tienen edad mayor a 40. Generar una
estructura auxiliar. 
c) Realizar un listado que muestre, cuantas personas se encuentran activas, para cada tipo de socio. Generar una
estructura auxiliar. */
#include<stdlib.h>
#include<stdio.h>
#include<string.h>
#include<malloc.h>

struct datos
{
    int DNI;
    int edad;
    char tipo;
    char estado[10];
};

void carga (datos *socios, int Csocios){
    static int i=0;
    if (i<Csocios)
    {
        printf("Ingrese el DNI del socio %d:\n",i+1);
        scanf("%d",&socios[i].DNI);
        printf("Ingrese la edad del socio %d:\n",i+1);
        scanf("%d",&socios[i].edad);
        printf("Ingrese el tipo de socio (A-J) %d:\n",i+1);
        scanf(" %c",&socios[i].tipo);
        if (socios[i].tipo<'A'||socios[i].tipo>'J')
        {
            printf("El tipo de socio debe ser una letra entre 'A' y 'J'.\n");
            free(socios);
            carga(socios,Csocios);
        }
        printf("Ingrese el estado del socio %d:\n",i+1);
        printf("Recuerde usar mayusculas (ACTIVO-INACTIVO)\n");
        scanf("%s",&socios[i].estado);
        i++;
        carga(socios,Csocios);
    }
    else
    {
        i=0;
        printf("Finalizo la carga de socios\n");
    }
    
}

void muestra (datos *socios, int Csocios){
    int i;
    for ( i = 0; i < Csocios; i++)
    {
        printf("Los datos del socio %d son:\n",i+1);
        printf("DNI:%d \n",socios[i].DNI);
        printf("Edad:%d \n",socios[i].edad);
        printf("Tipo:%c \n",socios[i].tipo);
        printf("estado:%s \n",socios[i].estado);
    }
    
}

void analizarCuarentones(datos *socios, int Csocios, datos *&arre2){
    int i,j,h=0,y,cont=0;
    char tippo;
    printf("Ingrese el tipo del socio a buscar:\n");
    scanf(" %c",&tippo);
    printf("Los socios con tipo %c y de edad superior a 40 anios son:\n",tippo);
    for ( i = 0; i < Csocios; i++)
    {
        if (socios[i].tipo==tippo && socios[i].edad>40)
        {
            cont++;
        }
        
    }

    printf("%d\n",cont);
    arre2= (datos *)malloc(sizeof(datos)*cont);
    for ( j = 0; j < Csocios; j++)
    {
        if (socios[j].tipo==tippo & socios[j].edad>40)
        {
            arre2[h].DNI=socios[j].DNI;
            arre2[h].edad=socios[j].edad;
            arre2[h].tipo=socios[j].tipo;
            strcpy(arre2[h].estado,socios[j].estado);
            h++;
        }
        
    }
    for ( y = 0; y < cont; y++)
    {
        printf("Los datos del socio %d con tipo %c son:\n",y+1,tippo);
        printf("DNI: %d\n",arre2[y].DNI);
        printf("Edad: %d\n",arre2[y].edad);
        printf("Estado: %s\n",arre2[y].estado);
    }
    free(arre2);
}

void activosxtipo(int *&activos, int Csocios, datos *socios){
    int i,j;
    activos=(int *) malloc (sizeof(int)*10);
    for ( j = 0; j < 10; j++)
    {
        activos[j]=0;
    }
    for ( i = 0; i < Csocios; i++)
    {
       if (strcmp(socios[i].estado, "ACTIVO")==0)
       {
        activos[socios[i].tipo - 'A']++;
       }
       
    }
    printf("\nListado de socios activos por tipo:\n");
    for (char tipo = 'A'; tipo <= 'J'; tipo++) {
        printf("Tipo %c: %d socios activos\n", tipo, activos[tipo - 'A']);
    }
}


int main(){
    int Csocios, *activos;
    datos *socios, *arre2;
    printf("Ingrese la cantidad de socios: \n");
    scanf("%d",&Csocios);
    socios=(datos *) malloc (sizeof(datos)*Csocios);
    carga(socios,Csocios);
    muestra(socios, Csocios);
    analizarCuarentones (socios,Csocios, arre2);
    activosxtipo(activos, Csocios, socios);
    free(socios);

}