/*Ejercicio 4
Una agencia de empleo registra los datos de 50 postulantes a un puesto de trabajo. De cada uno registra nombre,
sexo, dni, edad y codigo de localidad donde vive (1…19).
Se pide que usando funciones para cada ítem, resuelva lo siguiente:
a) Indicar cuantas postulantes mujeres tienen menos de 30 años.
b) Indicar la edad promedio de los postulantes varones. 
b) Mostrar los nombres de los postulantes y el dni de quienes viven en la localidad 14.*/

#include <stdio.h>
#include <string.h>
#define N 2

struct datos{
    char Nombre[50];
    char Sexo;
    int DNI;
    int edad;
    int cod;
};

void carga (datos postulantes[N]){
    int i;
    for (i=0;i<N;i++){
        printf ("Ingrese Nombre del postulante %d: \n",i+1);
        fflush(stdin);
        gets (postulantes[i].Nombre);
        printf ("Ingrese sexo del postulante %d (ingrese H para Hombre y M para Mujer): \n",i+1);
        fflush(stdin);
        scanf ("%c",&postulantes[i].Sexo);
        printf ("Ingrese DNI del postulante %d: \n",i+1);
        fflush(stdin);
        scanf("%d",&postulantes[i].DNI);
        printf ("Ingrese edad del postulante %d: \n",i+1);
        fflush(stdin);
        scanf("%d",&postulantes[i].edad);
        printf ("Ingrese codigo de localidad (1-19) del postulante %d: \n",i+1);
        fflush(stdin);
        scanf("%d",&postulantes[i].cod);

    }
}

void mujermenos(datos postulantes[N]){
    int i,cont;
    cont=0;
    for (i=0;i<N;i++){
        if (postulantes[i].Sexo=='F' && postulantes[i].edad<30){
            cont++;
        }
    }
    printf ("La cantidad de mujeres menores a 30 anios son: %d\n",cont);
}

void prom (datos postulantes[N]){
    int sum=0,cont=0,i;
    for (i=0;i<N;i++){
        if (postulantes[i].Sexo=='M'){
            sum +=postulantes[i].edad;
            cont++;
        }
    }
    int p=0;
    if (cont>0){
        p=sum/cont;
    }
    printf("La edad promedio de los varones es: %d \n",p);
}

void localidad14 (datos postulantes[N]){
    int i;
    for (i=0;i<N;i++){
        if (postulantes[i].cod == 14){
            printf ("Nombre del postulante: \n");
            puts(postulantes[i].Nombre);
            printf ("DNI del postulante: %d \n",postulantes[i].DNI);
        }
    }
}

int main(){
    datos postulantes[N];
    carga (postulantes);
    mujermenos(postulantes);
    prom(postulantes);
    localidad14(postulantes);
}