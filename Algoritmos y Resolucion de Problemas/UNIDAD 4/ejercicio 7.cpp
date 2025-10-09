#include <stdio.h>
#define N 4
void carga (float temperatura[N]){
    int i,dia;
    for(i=0;i<N;i++){
        printf("Ingrese el dia del mes de abril (1-30): \n");
        scanf ("%d",&dia);
        printf("Ingrese la temperatura del dia ingresado \n");
        scanf ("%f",&temperatura[dia-1]);
    }
}

void diaspares(float temperatura[N]){
    int i;
    for(i=1;i<N;i+=2){
        printf("Para el dia %d la temperatura fue: %.2f c\n",i+1,temperatura[i]);
    }
    
}
void diasimpares(float temperatura[N]){
    int i;
    for(i=0;i<N;i+=2){
        printf("Para el dia %d la temperatura fue: %.2f c\n",i+1,temperatura[i]);
    }
    
}

void menortemp(float temperatura[N]){
    int i,dia;
    float min;
    min=999;
    for(i=0;i<N;i++){
        if (temperatura[i]<min){
            min=temperatura[i];
            dia=i+1;
        }
    }
    printf("En el dia %d se registro la menor temperatura: %.2f c\n",dia,min);
    for(i=0;i<N;i++){
        if (temperatura[i]==min){
            printf("OPCION2 En el dia %d se registro la menor temperatura: %.2f c\n",i+1,min);
        }
    }
}

void mayortemp (float temperatura[N]){
    int i,dia;
    float max;
    max=0;
    for(i=0;i<N;i++){
        if (temperatura[i]>max){
            max=temperatura[i];
            dia=i+1;
        }
    }
    printf("En el dia %d se registro la mayor temperatura: %.2f c\n",dia,max);
    for(i=0;i<N;i++){
        if (temperatura[i]==max){
            printf("OPCION2 En el dia %d se registro la mayor temperatura: %.2f c\n",i+1,max);
        }
    }
}

void intercambiar( float temperatura[N],int dia1,int dia2){
    float aux;
    aux=temperatura[dia1-1];
    temperatura[dia1-1]=temperatura[dia2-1];
    temperatura[dia2-1]=aux;
    printf("La temperatura del dia %d se intercambio por la temperatura del dia %d siendo ahora para el dia %d: %.2fc y para el dia %d: %.2fc\n",dia1,dia2,dia1,temperatura[dia1-1],dia2,temperatura[dia2-1]);

}





int main (){
    float temperatura[N];
    int dia1,dia2;
    carga (temperatura);
    diasimpares(temperatura);
    diaspares(temperatura);
    menortemp(temperatura);
    mayortemp (temperatura);
    printf ("Ingrese dos dias distintos (1-30)para intercambiar sus temperaturas \n");
    scanf ("%d",&dia1);
    scanf ("%d",&dia2);
    intercambiar(temperatura,dia1,dia2);
}