/*Ejercicio 11
Un supermercado ingresa las ventas de los últimos 6 meses, realizadas en los 8 departamentos de venta que posee. 
Por cada venta se ingresa mes (1 ... 12), número de departamento (1 ... 8) e importe. Las ventas no traen ningún 
orden particular. Realizar un programa en C, que a través de funciones permita:
a) Almacenar la información en una tabla que posea por cada mes, el importe total de ventas de cada departamento. 
La carga finaliza con mes igual a cero.
b) Dado un mes, mostrar en el programa principal el departamento que menos vendió (suponer único).
c) Mostrar el importe promedio de venta del supermercado.
d) Dado un mes y un departamento, indicar si supera el importe promedio del ítem anterior.*/

#include <stdio.h>
#include <stdlib.h>
#define mes 12
#define dto 8

void cargaventas (int ventas[mes][dto]){
    int mess=0,dtoo=0;
    float AUX1;
    printf("Ingrese el numero de mes (1-12): \n");
    scanf ("%d", &mess);
    while (mess!=0){
        printf ("Ingrese el numero de departamento (1-8): \n");
        scanf("%d", &dtoo);
        printf ("Ingrese el importe vendido: \n");
        scanf ("%f", &AUX1);
        ventas[mess-1][dtoo-1]=AUX1+ventas[mess-1][dtoo-1];
        printf("Ingrese el numero de mes (1-12) (0 PARA SALIR): \n");
        scanf ("%d", &mess);
    }
}

void muestra (int ventas[mes][dto]){
    int i,j;
    for ( i = 0; i < mes; i++)
    {
        printf ("______MES %d____________ \n",i+1);
        for ( j = 0; j < dto; j++)
        {
            
            printf("%d|", ventas[i][j]);
            
        }
        printf("\n");
        
    }
    
}

void cereo (int ventas [mes][dto]){
    int i,j;
    for ( i = 0; i < mes; i++)
    {
        for (j = 0;j < dto;j++)
        {
            ventas[i][j]=0;
        }
        
    }
}

int menosVenta(int ventas[mes][dto]){
    int min=999999, mess=0,min2;
    int j;
    printf("Ingrese el mes a consultar: \n");
    scanf("%d", &mess);
    for ( j = 0; j < dto; j++)
    {
        if (ventas[mess-1][j]<min && ventas[mess-1][j]!=0)
        {
            min=ventas[mess-1][j];
            min2=j;
        }
    }
    return(min2);
}



float promedio (int ventas[mes][dto]){
    int i,j;
    float sumador=0;
    for ( i = 0; i < mes; i++)
    {
        for (j = 0;j < dto;j++)
        {
            sumador=sumador+ventas[i][j];
        }
        
    }
    return(sumador/(mes*dto));
}

void comparacion (int ventas[mes][dto], float promedio){
    int depto=0,messs=0;
    printf("Ingrese el depaartamento a consultar: \n");
    scanf("%d",&depto);
    printf ("Ingrese el mes a consultar: \n");
    scanf("%d",&messs);
    if (ventas[messs-1][depto-1]>promedio)
    {
        printf("El departamento en el mes ingresado supera el importe promedio \n");
    }
    else
    {
        printf("El departamento en el mes ingresado no supera el importe promedio \n");
    }
    
}



int main (){
    int ventas [mes][dto],vent;
    float prom;
    cereo(ventas);
    cargaventas (ventas); 
    muestra (ventas);
    vent=menosVenta(ventas);
    printf("El departamento que menos vendio fue el: %d\n",vent+1);
    prom=promedio(ventas);
    printf("El promedio de ventas es de: %.2f \n",prom);
    comparacion(ventas,prom);
}


