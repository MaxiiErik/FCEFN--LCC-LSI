#include <stdio.h>
#define N 4
void carga (int alumnos[N], float notas[N]){
    int i;
    for (i=0;i<N;i++){
        printf ("Ingrese el numero de alumno: \n");
        scanf ("%d",&alumnos[i]);
        printf ("Ingrese la nota del alumno %d:\n",alumnos[i]);
        scanf("%f",&notas[i]);
    }
}

void muestra (int alumnos[N], float notas[N]){
    int i;
    for (i=0;i<N;i++){
        printf("La nota del alumno %d es %2.f \n",alumnos[i],notas[i]);
    }
}

void muestra_pares (int alumnos[N], float notas[N]){
    int i;
    printf("Las notas de los alumnos cuyo numero es par son: \n");
    for (i=0;i<N;i++){
        if (alumnos[i]%2==0){
            printf("Alumno %d, tiene una nota de %2.f \n",alumnos[i],notas[i]);
        }
    }
}

int main(){
    float notas[N];
    int alumnos[N];
    carga (alumnos,notas);
    muestra(alumnos,notas);
    muestra_pares(alumnos,notas);


}