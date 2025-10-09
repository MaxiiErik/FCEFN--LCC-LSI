/*Ejercicio 10
Una empresa constructora posee la cantidad de litros de combustible que utilizó cada una de las 20 máquinas
motoniveladoras en los últimos 12 meses. 
Generar una tabla y guardar dicha información, donde las filas representen los meses.
Realizar un programa en C, que usando funciones recursivas muestre:
a) La cantidad total de combustible que la empresa utilizó en el mes 5. (La función recursiva solo debe recibir como
parámetro la fila del mes indicado).
b) El gasto promedio de combustible de cada una de las máquinas.
c) El mes con mayor gasto de combustible de cada una de las máquinas.
Nota: Hacer mapa de memoria para un subprograma

*/

#include <stdio.h>
#define meses 3
#define maqui 3

void carga(float combustible[meses][maqui]) {
    static int i = 0, j = 0;
    if (i != meses) {
        if (j != maqui) {
            printf("Ingrese los litros utilizados en el mes %d con la maquina %d: \n", i + 1, j + 1);
            scanf("%f", &combustible[i][j]);
            j++;
            carga(combustible);
        } else {
            j = 0;
            i++;
            carga(combustible);
        }
    }
}

void muestra(float combustible[meses][maqui]) {
    int i, j;
    for (i = 0; i < meses; i++) {
        printf("-------- \n");
        for (j = 0; j < maqui; j++) {
            printf("%.2f|", combustible[i][j]);
        }
        printf("\n");
    }
}


float mes5 (float combustible[]){
    static int j=0;
    static float suma=0;
    if (j!=maqui)
    {
        suma=suma+combustible[j];
        j++;
        mes5(combustible);
    }
    else
    {
        
        printf("La suma del combustible consumido en el mes 5 es: %.2f \n", suma);
    }
    
}

void promedio(float combustible[meses][maqui]){
    static int j=0;
    static int i=0;
    static float suma=0;
    if (j<maqui)
    {
        if (i<meses)
        {
            suma+=combustible[i][j];
            i++;
            promedio(combustible);
        }
        else
        {
        printf("El gasto promedio de la maquina %d es: %.2f\n",j+1, suma / meses);
        j++;
        suma=0;
        i=0;
        promedio(combustible);
        }
    }
}

void mayorgasto(float combustible [meses][maqui]) {
    static int j=0;
    static int i=0;
    static float max=0;
    static int aux=0;
    if (j<maqui)
    {
        if (i< meses)
        {
            if (combustible[i][j]>max)
            {
                max=combustible[i][j];
                aux=i;
            }
            i++;
            mayorgasto(combustible);
        }
        else
        {
        printf("El mes con mayor gasto de combustibe (%.2f litros) de la maquina %d es: %d\n",max,j+1,aux+1);
        i=0;
        j++;
        max=0;
        aux=0;
        mayorgasto(combustible);
        }
    }
}

int main() {
    float combustible[meses][maqui];
    carga(combustible);
    muestra(combustible);
    mes5(combustible[1]);
    promedio(combustible);
    mayorgasto(combustible);
}
