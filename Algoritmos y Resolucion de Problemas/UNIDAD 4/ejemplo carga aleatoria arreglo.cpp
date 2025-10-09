#include <stdio.h>
#define N 6
/*Algortimo Carga facturas*/
void carga_facuras (float facturas[N]){
    int i;
    for (i=0;i<N-1;i++){
        printf ("Ingrese el importe de la factura %d \n",i+1);
        scanf ("%f",&facturas[i]);
    }
}

/*Algoritmo muestra*/
void muestra (float facturas[N]){
    int i;
    for (i=0;i<N-1;i++){
        printf("EL importe de la factura %d, es de $:%2.f \n",i+1,facturas[i]);
    }
}

/*Algoritmo Principal*/
int main(){
    float facturas[N];
    carga_facuras(facturas);
    muestra(facturas);
}