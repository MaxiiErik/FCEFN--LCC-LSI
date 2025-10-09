/*Ejercicio 9
En la Facultad se realiza un congreso para el cual se destinan 6 salas de conferencias y cada una representa un área 
temática. En cada sala se dictan 4 conferencias en distintos turnos. Por cada interesado se ingresa número del área 
temática (1-6), y turno al que quiere asistir (1-4). La Facultad desea llevar un registro de la cantidad de alumnos 
inscriptos en cada área y en cada turno, para ello realizar los siguientes items:
a) Carga de los datos. La carga es desordenada, cada alumno indica área y turno. No se sabe la cantidad de alumnos.
b) Indicar la cantidad de inscriptos en cada turno de cada área.
c) Dada un área temática, indicar el promedio de inscriptos.*/

#include <stdio.h>
#include <stdlib.h>
#define S 6
#define T 4

void carga (int arreglo [S][T]){
    int salas,turno;
    salas=0;
    printf("Ingrese la sala deseada (1-6): \n");
    scanf ("%d",&salas);
    while (salas!=0)
    {
        printf("Ingrese el turno deseado para la sala %d (1-4): \n",salas);
        scanf ("%d",&turno);
        arreglo[salas-1][turno-1]=arreglo[salas-1][turno-1]+1;
        printf("Su turno se cargo correctamente\n");

        printf("Ingrese la sala deseada(1-6) (ingrese 0 para salir): \n");
        scanf ("%d",&salas);
    }
    

}

void cereo (int arreglo [S][T]){
    int i,j;
    for ( i = 0; i < S; i++)
    {
        for (j = 0;j < T;j++)
        {
            arreglo[i][j]=0;
        }
        
    }
}

void mostrar (int arreglo [S][T]){
    int i,j;
    for ( i = 0; i < S; i++)
    {
        printf ("----SALON %d---- \n",i+1);
        for ( j = 0; j < T; j++)
        {
            
            printf("%d|", arreglo[i][j]);
            
        }
        printf("\n");
        
    }
    
}

void mostrarIns (int arreglo [S][T]){
    int i,j;
    for ( i = 0; i < S; i++)
    {
        for ( j = 0; j < T; j++)
        {
            if (arreglo[i][j]!=0)
            {
                printf("La cantidad de alumnos inscriptos en el area %d y el turno %d son: %d\n",i+1,j+1, arreglo[i][j]);
            }
            
        }
        printf("\n");
        
    }
}

void area (int arreglo [S][T]){
    int area,j;
    float sumador=0;
    printf("Ingrese el numero de area (1-6) para calcular promedio: \n");
    scanf ("%d", &area);
    for ( j = 0; j <T ; j++){
            sumador=sumador+arreglo[area-1][j];
    }
    printf ("El promedio de inscriptos es de %.2f:",sumador/4);
}

int main (){
    int arreglo [S][T];
    cereo (arreglo);
    carga (arreglo);
    mostrar(arreglo);
    mostrarIns(arreglo);
    area(arreglo);
}