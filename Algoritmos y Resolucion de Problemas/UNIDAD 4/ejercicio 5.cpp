#include <stdio.h>
#define N 10
/*Algoritmo carga*/
void carga (int edad[N]){
    int i;
    for (i=0;i<N;i++){
        printf("Ingrese la edad de la persona numero %d\n",i+1);
        scanf ("%d",&edad[i]);
    }
}

/*Algoritmo muestra-promedio*/
void promedio(int edad[N]){
    int i,cont, cont2,prom2;
    float prom;
    prom=0, prom2=0;
    cont=0;
    cont2=0;
    for (i=0;i<N;i++){
        prom=(prom+edad[i]);
    }
    prom2=prom/N;
    for (i=0;i<N;i++){
        if(edad[i]<prom2){
            cont++;
        }
        if (edad[i]==prom2){
            cont2++;
        }
    }

    printf ("La edad promedio es: %d\n",prom2);
    printf ("La cantidad de edades que no superan la edad promedio son: %d\n",cont);
    printf("La cantidad de edades que coinciden con la edad promedio son: %d\n",cont2);
}


/*Algoritmo Principal*/
int main(){
    int edad[N];
    carga(edad);
    promedio(edad);
}