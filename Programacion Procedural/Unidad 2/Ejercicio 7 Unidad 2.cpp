/*Ejercicio 7
Cargar aleatoriamente una tabla de 5x4 con números enteros y:
a) Mostrar la suma de cada una de las filas.
b) Calcular el promedio de la tercera columna.
c) Decir cuántos números mayores a 100 se ingresaron.*/

#include <stdio.h>
#include <math.h>
#include <time.h>
#include <stdlib.h>
#define FILAS 5
#define COLUMNAS 4

void carga(int TABLA[FILAS][COLUMNAS])
{
    int i, j;
    for (i = 0; i < FILAS; i++)
    {
        for (j = 0; j < COLUMNAS; j++)
        {
            TABLA[i][j] = rand() % 1000;
        }
    }
    return;
}

void mostrar(int TABLA[FILAS][COLUMNAS])
{
    int i, j;
    for (i = 0; i < FILAS; i++)
    {
        for (j = 0; j < COLUMNAS; j++)
        {
            printf("%d ", TABLA[i][j]);
        }
        printf("\n");
    }
    return;
}

void suma(int TABLA[FILAS][COLUMNAS])
{
    printf("SUMADORRRRRRRRRRRRRRRRRRRRRRR \n");
    int i, j, sumador;
    for (i = 0; i < FILAS; i++)
    {
        sumador = 0;
        for (j = 0; j < COLUMNAS; j++)
        {
            sumador = sumador + TABLA[i][j];
        }
        printf("%d ", sumador);
        printf("\n");
    }
    return;
}

void prom(int TABLA[FILAS][COLUMNAS])
{
    printf ("PROMEDIOOOOOOOO \n");
    int i;
    float sumador = 0;
    for (i = 0; i < FILAS; i++)
    {
        sumador = sumador + TABLA[i][2];
    }
    printf("%.2f ", sumador/5);
    printf("\n");
    return;
}

void mayor(int TABLA[FILAS][COLUMNAS])
{
    int i, j,cont=0;
    for (i = 0; i < FILAS; i++)
    {
        for (j = 0; j < COLUMNAS; j++)
        {
            if (TABLA[i][j]>100)
            {
                cont++;
            }
        }

    }
    printf("La cantidad de numeros mayores a 100 son %d \n", cont);
    return;
}


int main()
{
    srand(time(NULL));
    int TABLA[FILAS][COLUMNAS];
    carga(TABLA);
    mostrar(TABLA);
    suma(TABLA);
    prom(TABLA);
    mayor(TABLA);
}
