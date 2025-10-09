/*Ejercicio 8
Realizar un programa en lenguaje C, que usando funciones óptimas realice lo siguiente:
a) Generar y cargar un arreglo bidimensional de enteros de 3x4.
b) Mostrar en el main la suma de los elementos con valor impar.
c). Ingresar un número de fila y mostrar en el main la cantidad de elementos mayores a 10 (realice una función que 
devuelva la cantidad al main). */

#include <stdio.h>
//#include <math.h>
#include <time.h>
#include <stdlib.h>
#define A 3
#define B 4

void carga (int arreglo [A][B]){
    int i,j;
    for ( i = 0; i < A; i++)
    {
        for (j = 0;j < B;j++)
        {
            arreglo[i][j]=rand()%20;
        }
        
    }
    
}

void mostrar (int arreglo [A][B]){
    int i,j;
    for ( i = 0; i < A; i++)
    {
        for ( j = 0; j < B; j++)
        {
            printf("%d|", arreglo[i][j]);
        }
        printf("\n");
        
    }
    
}

int sumaImpar (int arreglo[A][B]){
    int i,j,sum=0;
    for ( i = 0; i < A; i++)
    {
        for ( j = 0; j < B; j++)
        {
            if (arreglo[i][j]%2 !=0){
                sum=sum+arreglo[i][j];
            }
        }
        printf("\n");   
    }
    return(sum);
    
}

int mostrarfila (int arreglo [A][B]){
    int fila,j,cont=0;
    printf("Ingrese el numero de Fila (1-3): \n");
    scanf ("%d", &fila);
    for ( j = 0; j <B ; j++){
        if (arreglo[fila-1][j]>10){
            cont++;
        }
    }
    return(cont);
}


int main ()
{
    srand(time(NULL));
    int arreglo[A][B], menor10,sum;
    carga (arreglo);
    mostrar (arreglo);
    sum=sumaImpar (arreglo);
    printf ("Sumador impares: %d \n", sum);
    menor10=mostrarfila (arreglo);
    printf ("La cantidad de numeros menores a 10 en la fila ingresada son: %d\n",menor10);
}