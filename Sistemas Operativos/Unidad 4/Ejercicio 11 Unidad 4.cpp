/*Ejercicio  11
Dadas dos matrices cuadradas A y B de componentes enteras positivas y de dimensión N, realizar un algoritmo en C
que utilizando funciones recursivas permita:
a) Cargar cada una de las matrices (función reusable).
b) Calcular el producto escalar de una fila de A por una fila de B. Ingresar por teclado el número de cada fila.
c) Calcular el producto escalar de una columna de A por una columna de B. Ingresar por teclado el número de las
columnas.
Nota: validar el ingreso de datos. Hacer mapa de memoria para un subprograma.

*/

#include<stdio.h>
#define N 2

void carga(int tablaX[N][N],int i, int j){
    if (i<N)
    {
        if (j<N)
        {
            printf("Ingrese el valor de la fila %d, columna %d: \n",i+1,j+1);
            scanf("%d",&tablaX[i][j]);
            j++;
            carga(tablaX,i,j);
        }
        else
        {
            i++;
            j=0;
            carga(tablaX,i,j);
        }
        
    }
    
}

void muestra (int tablaX[N][N]){
    int i,j;
    for ( i = 0; i < N; i++)
    {
        printf ("_______________ \n",i+1);
        for ( j = 0; j < N; j++)
        {
            
            printf("  %d  |", tablaX[i][j]);
            
        }
        printf("\n");
        
    }
    
}

void producto (int tabla1[],int tabla2[]){
    static int j=0;
    static int multi=0;
    if (j<N)
    {
        multi=tabla1[j]*tabla2[j];
        printf("  %d  |",multi);
        multi=0;
        j++;
        producto(tabla1,tabla2);
    }
    

}

void productoCol (int tabla1[N][N], int tabla2[N][N],int A,int B){
    static int i=0;
    static int multi=0;
    if(i<N){
        multi=tabla1[i][A]*tabla2[i][B];
        printf("  %d  |",multi);
        i++;
        multi=0;
        productoCol(tabla1,tabla2,A,B);
    }

}

int main(){
    int tabla1[N][N],tabla2[N][N],filaA,filaB,columnaA,columnaB;
    printf("Carga de tabla 1 \n");
    carga(tabla1,0,0);
    printf("Carga de tabla 2 \n");
    carga(tabla2,0,0);
    muestra(tabla1);
    printf("------------\n");
    muestra (tabla2);
    printf("Ingrese la fila de A a multiplicar con una fila de B: \n");
    printf("Fila de A: \n");
    scanf("%d",&filaA);
    printf("Fila de B: \n");
    scanf("%d",&filaB);
    producto(tabla1[filaA-1],tabla2[filaB-1]);
    printf("Ingrese la columna de A a multiplicar con una columna de B: \n");
    printf("Columna de A: \n");
    scanf("%d",&columnaA);
    printf("Columna de B: \n");
    scanf("%d",&columnaB);
    productoCol(tabla1,tabla2,columnaA-1,columnaB-1);
}