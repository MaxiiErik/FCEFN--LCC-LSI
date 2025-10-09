#include <stdio.h>
#include<string>
#define N 2
#define M 2

void carga (float sueldos[M][N]){
    int i,j;
    for ( i = 0; i < M; i++)
    {
        for ( j = 0; j < N; j++)
        {
            printf ("Ingrese el sueldo del empleado %d para el mes %d: \n",j+1,i+1);
            scanf("%f",&sueldos[i][j]);
        }
        
    }
    
}
void muestra (float sueldos[M][N]){
    int i,j;
    for ( i = 0; i < M; i++)
    {
        for ( j = 0; j < N; j++)
        {
            printf ("el sueldo del empleado %d para el mes %d es: %.2f \n",j+1,i+1,sueldos[i][j]);
        }
        
    }
    
}

void mes7(float sueldos[]){
    static int i=0;
    if (i<N)
    {
        printf("El sueldo del empleado %d, en el mes 2 es: %.2f \n",i+1,sueldos[i]);
        i++;
        mes7(sueldos);
    }
    
}

void promedio (float sueldos [M][N]){
    int i,j;
    float sum=0;
    for ( i = 0; i < N; i++)
    {
        for ( j = 0; j < M; j++)
        {
            sum+=sueldos[j][i];
        }
        printf("El sueldo pormedio para el empleado %d es: %.2f \n",i+1, sum/M);
        sum=0;
        
    }
    
}

int main(){
    float sueldos[M][N];
    carga (sueldos);
    muestra(sueldos);
    mes7(sueldos[1]);
    promedio(sueldos);
}