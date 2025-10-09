/*Ejercicio 1
Escribir un programa en lenguaje C que usando funciones permita:
a) Crear y cargar 2 arreglos dinámicos de componentes enteras M(mismo tamaño) ingresada por teclado.
b) Calcular el producto escalar.
El producto escalar es una operación donde al multiplicar dos arreglos se obtiene un único valor.
A * B = A[0] * B[0] + A[1] * B[1] +…+ A[N-1] * B[N-1]
c) Generar una nueva estructura con los valores pares contenidos en uno de los arreglos (realizar un subprograma 
que solicite memoria para la nueva estructura y la devuelva cargada).
d) Realizar el mapa de memoria con el siguiente lote de prueba, específicamente al momento de la carga de un 
vector, creación y carga de la nueva estructura.
Arreglo A={1, 2, 3} 
Arreglo B={4, 5, 6}*/
#include<stdio.h>
#include<malloc.h>


void carga(int *arreX, int tamano ){
    static int i = 0;
    if (i != tamano) 
    {
        printf("Ingrese el componente %d: \n",i);
        scanf("%d",&arreX[i]);
        i++;
        carga(arreX,tamano);
    }
    else
    {
        i=0;
    }
    
}

void muestra(int *arre, int tamano){
    int i;
    for ( i = 0; i < tamano; i++)
    {
        printf("Los valores son: %d \n",arre[i]);
    }
    
}

void productoESC(int *arre1, int *arre2, int tamano){
    int i;
    int suma=0;
    for ( i = 0; i < tamano; i++)
    {
        suma=suma+(arre1[i]*arre2[i]);
    }
    printf("El producto escalar es: %d \n",suma);

    
}
void generarArregloPares(int *arre1, int tamano, int *&nuevoarre) {
    int nuevotam=0,aaa=0;
    for (int i = 0; i < tamano; i++) {
        if (arre1[i] % 2 == 0) {
            nuevotam++;
        }
    }
    nuevoarre = (int *)malloc(sizeof(int)*nuevotam);
    for (int j = 0; j < tamano; j++)
    {
        if (arre1[j]%2==0)
        {
            nuevoarre[aaa]=arre1[j];
            aaa++;
        }
    }
    for (int k = 0; k < nuevotam; k++)
    {
        printf("Valores del nuevo arreglo: %d \n",nuevoarre[k]);
    }
    
    
}

int main (){
    int tamano,*arre1,*arre2,*nuevoarre;
    printf ("Ingrese el tamaño del arreglo: \n");
    scanf("%d",&tamano);
    arre1=(int *) malloc (sizeof(int)*tamano);
    arre2=(int *) malloc(sizeof (int)*tamano);
    carga(arre1,tamano);
    muestra(arre1,tamano);
    carga(arre2,tamano);
    muestra(arre2,tamano);
    productoESC(arre1,arre2,tamano);
    generarArregloPares(arre1,tamano, nuevoarre);
}
