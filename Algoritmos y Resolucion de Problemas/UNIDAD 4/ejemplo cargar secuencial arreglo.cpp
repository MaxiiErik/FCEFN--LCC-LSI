#include <stdio.h>
#define N 6
/*Algortimo Carga facturas*/
void carga_facturas (float facturas[N]){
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

/*Algoritmo Bonificacion*/
void bonificacion (float facturas[N]){
    int i;
    for (i=0;i<N-1;i++){
        facturas[i]=(facturas[i]-(facturas[i]*0.1));      
    }
}

int contador (float facturas[N], float importe){
    int i,cant;
    cant=0;
    for (i=0;i<N-1;i++){
        if (facturas[i]>importe){
            cant++;
        }
    }
    return(cant);
}

float acumulador (float facturas[N]){
    int i;
    float axum;
    axum=0;
    for (i=0;i<N-1;i++){
        axum=(axum+facturas[i]);
    }
    return(axum);
}

/*Algoritmo Principal*/
int main(){
    float facturas[N], importe;
    printf ("A continuacion se ingresaran los %d importes\n",N);
    carga_facturas(facturas);
    printf ("A continuacion se mostraran los numero de facturas y sus importes\n");
    muestra(facturas);
    bonificacion(facturas);
    printf ("Ingrese el importe a tener en cuenta contar\n");
    scanf ("%f",&importe);
    printf("la cantidad de facturas con importe superior a $%2.f es %d \n",importe,contador(facturas,importe));
    printf ("el listado de los importes luego de aplicar la bonificacion: \n");
    muestra(facturas);
    printf ("El importe total de las %d facturas es de $%2.f",N,acumulador(facturas));
}