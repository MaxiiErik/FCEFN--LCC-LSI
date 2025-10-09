/*Ejercicio 3
Generar un arreglo de registros que posea la siguiente información de 10 alumnos de procedural: Nombre, Apellido
y DNI.
a) Cargar los datos de los alumnos.
b) Listar los alumnos cargados.
c) Indicar cuántos alumnos tiene DNI mayor a 40 millones.*/
#include <stdio.h>
#define N 10

struct alumnos{
    int DNI;
    char nom[50];
    char apel[50];
};

void carga (alumnos datos[N]){
    int i;
    for (i=0;i<N;i++){
        printf ("Ingrese DNI del almumno %d: \n",i+1);
        scanf ("%d",& datos[i].DNI);
        printf ("Ingrese nombre del alumno %d: \n", i+1);
        getchar();
        gets (datos[i].nom);
        printf ("Ingrese apellido del alumno %d: \n", i+1);
        gets (datos[i].apel);
    }
}

void muestra (alumnos datos [N]){
    int i;
    for (i=0;i<N;i++){
        printf ("Los datos del alumno %d son: ",i+1);
        printf ("DNI: %d \n", datos[i].DNI);
        printf ("Nombre: ");
        puts (datos[i].nom);
        printf ("Apellido: ");
        puts (datos[i].apel);
    }
}

void mayor(alumnos datos[N]){
    int i,cont;
    cont=0;
    for (i=0;i<N;i++){
        if (datos[i].DNI>40000000){
            cont++;
        }
    }
    printf ("Los DNI mayor a 40.000.000 son: %d \n",cont);
    
}


int main (){
    alumnos datos[N];
    carga (datos);
    muestra (datos);
    mayor (datos);
}