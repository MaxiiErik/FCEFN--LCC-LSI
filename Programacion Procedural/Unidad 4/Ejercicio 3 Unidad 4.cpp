/*Ejercicio 3
Dada una tabla de N x M números enteros hacer en forma recursiva:
a) Cargar la información ordenada por columnas.
b) Mostrar el contenido de la tabla con formato de reales.
*/
#include <stdio.h>
#define N 3
#define M 3
int i=0, j=0;

void carga (int tabla[N][M]){
    if (i<N)
    {
        if (j<M)
        {
            printf("Ingrese el elemento %d %d: ",i+1, j+1);
            scanf("%d", &tabla[i][j]);
            j++;
            carga(tabla);
        }
        else
        {
            j=0;
            i++;
            carga(tabla);
        }
        
    }
    
}

void mostrar (int tabla [N][M]){
    static int h=0,o=0;
    if(h<N){
        if (o<M)        
        {
            printf("%.2f|", (float)tabla[h][o]);
            o++;
            mostrar(tabla);
        }
        else
        {
            printf("\n");
            o=0;
            h++;
            mostrar(tabla);
        }
        
        
    }
}


int main(){
    int tabla[N][M];
    carga(tabla);
    mostrar(tabla);
}
