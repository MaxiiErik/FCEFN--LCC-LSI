/*Dadas dos matrices cuadradas A y B de componentes enteras positivas y de dimensión N, realizar un algoritmo en C
que utilizando funciones recursivas permita:
a) Cargar cada una de las matrices (función reusable).
b) Calcular el producto escalar de una fila de A por una fila de B. Ingresar por teclado el número de cada fila.
c) Calcular el producto escalar de una columna de A por una columna de B. Ingresar por teclado el número de las
columnas.
Nota: validar el ingreso de datos. Hacer mapa de memoria para un subprograma*/
#include<stdio.h>
#include<string.h>
#include<math.h>
#define N 3
void carga (int xy[N][N], int i, int j){ /*a) Cargar cada una de las matrices (función reusable).*/
    if (i<N)
    {
        if (j<N)
        {
            printf("ingrese el componente de la fila %d y la columna %d :\n", i+1, j+1);
            scanf("%d", &xy[i][j]);
            j=j+1;
            carga(xy,i,j);
        }
        else{
            i=i+1;
            j=0;
            carga(xy,i,j);
        }
    }
    
} 
void muestra (int x[N][N]){
    int i,j;
    for ( i = 0; i < N; i++)
    {
        for ( j = 0; j < N; j++)
        {
        printf("%d |", x[i][j]);     
        }
        printf("\n");
    }
    
}
void productoescalar (int x[], int y[]){ /*b) Calcular el producto escalar de una fila de A por una fila de B. Ingresar por teclado el número de cada fila.*/
static int calculo=0;
static int i=0;
    if (i<N)
    {
        calculo=calculo+(x[i]*y[i]);
        printf("  %d  |", calculo);
        calculo=0;
        i=i+1;
        productoescalar(x,y);
    }
}
void productocolumnas(int x[N][N], int y[N][N], int c, int d, int i){
    static int calculo=0;
    if (i<N)
{
    calculo=calculo+(x[i][c]*y[i][d]);
    printf("  %d  |", calculo);
        calculo=0;
        i=i+1;
        productocolumnas(x,y,c,d,i);
}

}
int main()
{
int x[N][N], y[N][N], a, b,c,d;
printf("CARGA DE MATRIZ A\n");
carga(x,0,0);
printf("CARGA DE MATRIZ B\n");
carga(y,0,0);
printf("COMO QUEDA LA MATRIZ A\n");
muestra(x);
printf("COMO QUEDA LA MATRIZ B\n");
muestra(y);
printf("INGRESE UNA FILA PARA A Y UNA FILA PARA B \n");
scanf("%d", &a);
scanf("%d", &b);
productoescalar(x[a-1],y[b-1]);
printf("\n INGRESE UNA COLUMNA PARA A Y UNA COLUMNA PARA B \n");
scanf("%d", &c);
scanf("%d", &d);
productocolumnas(x,y,c-1,d-1, 0);
}