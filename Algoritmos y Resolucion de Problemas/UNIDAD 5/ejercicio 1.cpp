/*Un local de comidas para llevar, premia a los primeros 15 clientes del día con 15% de descuento. Los datos que se
registran de cada cliente son Nombre y apellido, DNI, Edad, Domicilio, Importe pagado.
Realizar un algoritmo que usando subprogramas permita:
1. Cargar la información en un arreglo de registros.
2. Mostrar los datos de los clientes que pagaron más y de los clientes que pagaron menos.
3. Escribir la edad promedio de los clientes.
*/
#include <stdio.h> /* Declaración librerías*/
#include <stdlib.h>
#include <string.h>
#include <time.h> 
const int N=3;
struct cliente
{ int dni;
 char nom[50];
 int edad;
 char dom[50];
 float imp;
};

void inicio (cliente a[N]){
int i;
for(i=0;i<N;i++){
    printf("Ingrese Dni \n");
    scanf("%d", &a[i].dni);
    printf("Ingrese Nombre \n");
    getchar();
    gets(a[i].nom);
    printf("Ingrese edad \n");
    scanf("%d", &a[i].edad);
    printf("Ingrese domicilio \n");
    getchar();
    gets(a[i].dom);
    printf("Ingrese importe \n");
    scanf("%f", &a[i].imp);
}

}
void mostrar (cliente a[N]){
float x, y;
int i, menor, mayor;
x=1000000;
y=0;
for(i=0;i<N;i++){
if(a[i].imp<x){
x=a[i].imp;
menor=i;
}
if(a[i].imp>y){
    y=a[i].imp;
    mayor=i;
}
}
printf("La informacion del menor importe es la siguiente\n");
    printf("%d\n",a[menor].dni);
        puts(a[menor].nom);
            printf("%d \n",a[menor].edad);
                puts(a[menor].dom);
                    printf("%f \n",a[menor].imp);
                    printf("La informacion del mayor importe es la siguiente\n");
    printf("%d \n",a[mayor].dni);
        puts(a[mayor].nom);
            printf("%d \n",a[mayor].edad);
                puts(a[mayor].dom);
                    printf("%f \n",a[mayor].imp);
}
void descuento (cliente a[N]){
    int i;
    float desc;
    for (i=0;i<N;i++){
        desc=a[i].imp/15;
        a[i].imp=a[i].imp-desc;
    }
     for (i=0;i<N;i++){
        printf("La informacion del cliente %d luego de un descuento del 15 por ciento: \n", (i+1));
        printf("%d\n",a[i].dni);
        puts(a[i].nom);
            printf("%d \n",a[i].edad);
                puts(a[i].dom);
                    printf("%f \n",a[i].imp);
     }
}
float promedio (cliente a[N]){
    int acum, p, i;
    for(i=0;i<N;i++){
        acum=acum+a[i].edad;
    }
    p=acum/N;
    return p;
}


int main (){
cliente a[N];
float p;
inicio(a);
mostrar(a);
descuento(a);
p=promedio(a);
printf("La edad promedio es de: %f\n",p);
}