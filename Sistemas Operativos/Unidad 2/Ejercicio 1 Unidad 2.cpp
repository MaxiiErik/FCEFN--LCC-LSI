/*Ejercicio 1
Generar un arreglo con 20 números enteros y codificar un programa en C que permita:
a) Indicar si alguno de los números generados es cero.
b) Escribir el contenido de las componentes que se encuentren en las posiciones pares.
c) Indicar cantidad de números pares que contiene.*/

#include <stdio.h>
#include <stdlib.h>
#include <time.h>
#define N 20

void cargaRandom (int arreglo[N]){
    for (int i=0;i<N;i++){
        arreglo[i]=rand()%10;
    }
}

void mostrarNumeros (int arreglo[N]){
    printf ("Numeros aleatorios generados: \n");
    for (int i=0;i<N;i++){
        printf("%d \n", arreglo[i]);
    }
}

void esCero(int arreglo[N]){
    int j, i;
    i=0;
    j=0;
    arreglo[N+1]=0;
    while ((arreglo[i]!=j) && (i<N+1)){
        i++;
    }
    if (i==N+1){
        printf("No se encontro un cero en el arrelo \n");
    }
    else{
        printf ("Se encontro el cero en la posicion %d \n",i);
    }
}

posicionPar(int arreglo [N]){
    int cont, i;
    cont=0;
    for (i=0;i<N;i++){
        if ((i%2)==0){
            printf("%d \n",arreglo[i]);
        }
        if ((arreglo[i]%2)==0){
            cont++;
        }
    }
    printf("contiene %d numeros pares \n",cont);
}

int main (){
    int arreglo [N];
    srand(time(NULL));
    cargaRandom (arreglo);
    mostrarNumeros(arreglo);
    esCero(arreglo);
    posicionPar(arreglo);
}