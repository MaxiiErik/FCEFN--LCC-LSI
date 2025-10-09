#include <stdio.h>
#define N 4

/*Algoritmo Carga*/
void carga (int numeros[N], float estaturas[N]){
    int i;
    for (i=0;i<N;i++){
        printf ("Ingrese el numero del deportista \n");
        scanf ("%d",&numeros[i]);
        printf ("Ingrese la estatura del deportista %d \n",numeros[i]);
        scanf ("%f",&estaturas[i]);
    }
}
/*Algoritmo Menor estatura*/
void menor_estatura (int numeros[N],float estaturas[N]){
    int i,numdep;
    float min;
    min=9999;
    for (i=0;i<N;i++){
        if (estaturas[i]<min){
            min=estaturas[i];
            numdep=numeros[i];
        }
    }
    printf ("El deportista %d tiene la menor estatura, siendo de %.2fmts \n",numdep,min);
}
/*Algoritmo Mayor estatura*/
void mayor_estatura(int numeros[N], float estaturas[N]){
    int i,numdep;
    float max;
    max=0;
    for (i=0;i<N;i++){
        if (estaturas[i]>max){
            max=estaturas[i];
            numdep=numeros[i];
        }
    }
    printf ("El deportista %d tiene la mayor estatura, siendo de %.2fmts \n",numdep,max);
}
/*Algoritmo Ingreso por teclado*/
void ingresoteclado(float estaturas[N]){
    int i,contador;
    float valor;
    contador=0;
    printf ("Ingrese una estatura \n");
    scanf("%f",&valor);
    for (i=0;i<N;i++){
        if(estaturas[i]==valor){
            contador++;
        }
    }
    if (contador!=0){
        printf ("La cantidad de deportistas que tienen %.2fmts son %d \n",valor,contador);
    }
    else {printf("No existen deportistas cargados que posean %.2fmts \n",valor);
    }
}

/*Algoritmo Principal*/
int main (){
    int numeros[N];
    float estaturas[N];
    carga (numeros,estaturas);
    menor_estatura(numeros,estaturas);
    mayor_estatura(numeros,estaturas);
    ingresoteclado(estaturas);
}