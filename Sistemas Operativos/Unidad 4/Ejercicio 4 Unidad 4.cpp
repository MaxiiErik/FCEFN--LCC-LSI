/*
Ejercicio 4
Se conoce la edad y el sexo (codificado F: femenino, M: masculino) de 32 personas que trabajan en una empresa.
Realizar un programa que a través de funciones recursivas permita:
a) Cargar la información en una estructura optima.
b) Indicar en el programa principal cantidad de personas mayores de 30 años.
c) Calcular y mostrar en el programa principal la edad promedio de las mujeres.

*/
#include <stdio.h>
#include <string.h>
#define N 3

struct datos
{
    int edad;
    char sexo;
};

void carga (datos pers[N]){
    static int i=0;
    if (i<N)
    {
        printf("Ingrese la edad de la persona %d: \n", i+1);
        scanf("%d", &pers[i].edad);
        printf("Ingrese el sexo de la persona (F/M) %d: \n", i+1);
        getchar();
        pers[i].sexo=getchar();
        i++;
        carga(pers);
    }
    
}

void muestra (datos pers[N]){
    static int j=0;
    if (j<N)
    {
        printf("\nLa edad de la persona %d es: %d\n", j+1,pers[j].edad);
        printf("El sexo de la persona %d es: %c\n", j+1,pers[j].sexo);
        printf("-------------------\n");
        j++;
        muestra(pers);
    }
    
}

void may30 (datos pers[N], int &cont1){
    static int h=0;
    if (h<N){
        if (pers[h].edad>30)
        {
            cont1++;
        }
        h++;
        may30(pers,cont1);
    }
}

void promedio (datos pers[N], float &prom){
    static int u=0;
    static int sum=0;
    static int contMuje=0;
    if (u<N)
    {
        if (pers[u].sexo=='F')
        {
            sum+=pers[u].edad;
            contMuje++;
        }
        u++;
        promedio(pers,prom);
    }
    else
    {
        prom=sum/contMuje;
    }
    
    
}


int main(){
    int cont1=0;
    float prom=0;
    datos pers[N];
    carga(pers);
    muestra (pers);
    may30 (pers,cont1);
    printf("La cantidad de personas mayores a 30 es: %d \n",cont1);
    promedio(pers,prom);
    printf("El promedio de edad de las mujeres es: %.2f \n",prom);

}

