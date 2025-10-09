#include<stdio.h>
#include<string.h>
#define N 2
struct empleados
{
    char nombre[50];
    int edad;
    float sueldo;
};

void carga(empleados datos[N]){
    int i;
    for ( i = 0; i < N; i++)
    {
        printf("Ingrese el nombre del empleado %d: \n",i+1);
        scanf("%s",&datos[i].nombre);
        printf("Ingrese la edad del empleado %d: \n",i+1);
        scanf("%d",&datos[i].edad);
        printf("Ingrese el sueldo del empleado %d: \n",i+1);
        scanf("%f",&datos[i].sueldo);
    }
    
}
void muestra(empleados datos[N]){
    int i;
    for ( i = 0; i < N; i++)
    {
        printf("El nombre del empleado %d es: %s\n",i+1,datos[i].nombre);
        printf("La edad del empleado %d es: %d\n",i+1,datos[i].edad);
        printf("El sueldo del empleado %d es: %.3f \n",i+1,datos[i].sueldo);
    }
    
}

void sueldomayor(empleados datos[N], float sueldo)
{
    static int cont=0;
    static int f=0;
    if (f<N)
    {
        if (datos[f].sueldo<sueldo)
        {
            cont++;
        }
        f++;
        sueldomayor(datos, sueldo);
    }
    else
    {
        printf("Los empleados con un sueldo menor a %.2f, son: %d\n",sueldo,cont);
    }
}


int edadmayor(empleados datos[N], int &edad45){
    int i;
    int edad3=0;
    for ( i = 0; i < N; i++)
    {
        if (datos[i].edad>45)   
        {
            edad45++;
        }
        else if (datos[i].edad==30)
        {
            edad3++;
        }
    }
    return(edad3);
    

}

int main(){
    float sueldo;
    int edad45=0, edad30;
    empleados datos[N];
    carga(datos);
    muestra(datos);
    printf("Ingrese el valor por teclado: \n");
    scanf("%f",&sueldo);
    sueldomayor(datos, sueldo);
    edad30=edadmayor(datos,edad45);
    printf("Los empleados con 30 años son: %d: \n",edad30);
    printf("Los empleados mayores a 45 años son: %d\n",edad45);
}