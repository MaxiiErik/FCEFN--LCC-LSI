#include <stdio.h>
#include <string.h>
#define N 5
void cargaymuestra (int arreglo[N]){
    int i,j;
    for (i=0;i<N;i++){
        printf ("Ingrese el numero: ");
        scanf("%d",&arreglo[i]);
    }
    for(j=0;j<N;j++){
        printf("El valor cargado en %d es: %d\n",j+1,arreglo[j]);
    }
}
/*METODO DE INSERCION*/
void ordenamiento (int arreglo[N]){
    int i,j,valor;
    for(i=0;i<N;i++){
        valor=arreglo[i];
        j=i-1;
        while ((j>=0)&&(valor<arreglo[j])){
            arreglo[j+1]=arreglo[j];
            j=j-1;
        }
        arreglo[j+1]=valor;
    }
}

void muestra(int arreglo[N]){
    int i;
    for (i=0;i<N;i++){
        printf("El valor cargadao y arreglado en %d es: %d\n",i+1,arreglo[i]);
    }
}

int buscar(int arreglo[N], int buscado){
    int inf,sup,medio;
    inf=0;
    sup=N-1;
    medio=((inf+sup)/2);
    while ((inf<=sup)&&(buscar!=arreglo[medio])){
        if (buscar<arreglo[medio]){
            sup=medio-1;
        }
        else{
            inf=medio+1;
        }
        medio=((inf+sup)/2);
    }
    if (inf<=sup){
        return(medio);
    }
    else{
        return(-1);
    }
}

int main (){
    int arreglo[N],resultado,buscado;
    cargaymuestra(arreglo);
    ordenamiento(arreglo);
    muestra (arreglo);
    printf("Ingrese el numero a buscar: ");
    scanf("%d",&buscar);
    resultado=buscar(arreglo,buscado);
    if (resultado!=-1){
        printf("El elemento se encontro en el indice %d ",resultado);
    }
    else{
        printf("El elemento no se encontro en el arreglo");
    }
}