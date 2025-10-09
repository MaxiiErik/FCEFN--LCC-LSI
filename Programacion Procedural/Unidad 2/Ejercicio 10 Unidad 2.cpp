/*Ejercicio 10
Un laboratorio abastece a 30 farmacias de la provincia (las farmacias están codificadas con números entre 1 y 30). 
Dicho laboratorio comercializa 80 medicamentos (con código desde 100 hasta 179).
En forma ordenada por las farmacias se ingresan las ventas realizadas. Por cada venta se ingresa: código de 
medicamento y cantidad de unidades, finalizando con código de medicamento igual a 0 (cero), como lo muestra el 
siguiente ejemplo:
            Código Medicamento      Cantidad Unidades
Farmacia 1          23                  12
                    32                  20
                    41                  6
                    0

Farmacia 2          43                  10
                    25                  24
                    0

Codificar un programa en C, que utilizando funciones permita:
a) Realizar la carga de la tabla.
b) Calcular y mostrar el total de unidades vendidas de cada uno de los medicamentos.
c) Dado el código de una farmacia, indicar el código del medicamento más vendido.
*/
#include <stdio.h>
#include <stdlib.h>
#define FAR 10
#define MED 10

void carga (int arreglo[FAR][MED]){
    int nroFar=0, nroMed=0,AUX1;
    printf("Ingrese el numero de farmacia (1-30): \n");
    scanf ("%d", &nroFar);
    while (nroFar!=0){
        printf ("Ingrese el codigo de medicamento: \n");
        scanf("%d", &nroMed);
        printf ("Ingrese la cantidad de medicamentos: \n");
        scanf ("%d", &AUX1);
        arreglo[nroFar-1][nroMed-100]=AUX1+arreglo[nroFar-1][nroMed-100];
        printf("Ingrese el numero de farmacia (1-30) (0 PARA SALIR): \n");
        scanf ("%d", &nroFar);
    }

}

void muestra (int arreglo [FAR][MED]){
    int i,j;
    for ( i = 0; i < FAR; i++)
    {
        printf ("----FAMMACIA %d---- \n",i+1);
        for ( j = 0; j < MED; j++)
        {
            
            printf("%d|", arreglo[i][j]);
            
        }
        printf("\n");
        
    }
    
}

void cereo (int arreglo [FAR][MED]){
    int i,j;
    for ( i = 0; i < FAR; i++)
    {
        for (j = 0;j < MED;j++)
        {
            arreglo[i][j]=0;
        }
        
    }
}

void suma(int arreglo[FAR][MED])
{
    printf("Total de unidades vendidas de cada medicamento \n");
    int i, j, sumador;
    for (i = 0; i < MED; i++)
    {
        sumador = 0;
        for (j = 0; j < FAR; j++)
        {
            sumador = sumador + arreglo[j][i];
        }
        if (sumador!=0)
        {
            printf("Medicamento %d:  %d ",i+100,sumador);
            printf("\n");
        }
        
        
    }
}

void masVendido (int arreglo[FAR][MED]){
    int max=0,j,far=0,indice=0;
    printf("Ingrese el numero de Farmacia para calcular el medicamento mas vendido: \n");
    scanf ("%d", &far);
    for ( j = 0; j <MED ; j++){
        if (arreglo[far-1][j]>max)
        {
            max=arreglo[far-1][j];
            indice=j;
        }
        
    }
    printf ("El medicamento mas vendido en la farmacia %d es el %d ",far,indice+100);
}





int main (){
    int arreglo[FAR][MED];
    cereo (arreglo);
    carga(arreglo);
    muestra (arreglo);
    suma (arreglo);
    masVendido (arreglo);
}