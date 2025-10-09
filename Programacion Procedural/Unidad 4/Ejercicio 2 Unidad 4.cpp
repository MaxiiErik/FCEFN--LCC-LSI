/*Ejercicio 2
Dado un arreglo de N componentes enteras hacer en forma recursiva:
a) Cargar el arreglo.
b) Mostrar el arreglo en forma invertida.
c) Decir cuántas componentes son positivas y cuantas negativas. (hacer una función que devuelva ambos
resultados).
Nota: Hacer mapa de memoria para un subprograma*/

#include <stdio.h>
#define N 3
int i=0;
int n=N;
int j=0;
void carga (int arreglo[N]){ 
    if (i<N)
    {
        printf("Ingrese contenido componente %d \n",i+1);
        scanf("%d",& arreglo[i]);
        i++;
        carga(arreglo);
    }
}
void mostrar (int arreglo[N]){
   if (n)
   {
    printf("%d \n",arreglo[n-1]);
    n--;
    mostrar(arreglo);
   }
   
}

void posyneg(int arreglo[N], int &pos, int &neg){
    if (j<N){
        if (arreglo[j]>0)
        {
            pos++;
        }
        else if (arreglo[j]<0)
        {
            neg++;
        }
        j++;
        posyneg(arreglo,pos,neg);
    }
    
}

int main (){
    int arreglo[N];
    int pos=0,neg=0;
    carga(arreglo);
    mostrar (arreglo);
    posyneg(arreglo,pos,neg);
    printf("Los numero positivos son:%d \n",pos);
    printf("Los numero negativos son: %d\n",neg);
}