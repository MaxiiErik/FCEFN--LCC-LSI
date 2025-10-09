#include <stdio.h>
#define N 6

void carga (long int empleados[N]){
    int i;
    for (i=0;i<N;i++){
        printf ("Ingrese el DNI del empleado: %d\n",i+1);
        scanf("%d", &empleados[i]);
    }
}

void busqueda (long int empleados[N], long int dni){
    int i;
    bool existe;
    i=0;
    existe=false;
    while ((i<N) & (existe==false)){
        if (empleados[i]==dni){
            existe=true;
        }
        else{
            i++;
        }
    }
    if (existe==true){
        printf ("El dni ingresado se encontro en la base de datos \n");
    }
    else {
        printf ("El dni ingresado no se encuentra en la base de datos \n");
    }
}

void dnisuperiores (long int empleados[N], long int empleados2[N], long int dni2){
    int i,j,cont=0;
    for (i=0;i<N;i++){
        if (empleados[i]>dni2){
            empleados2[cont]=empleados[i];
            cont++;
        }
    }
    if (cont>0){
        printf ("Se encontraron %d dni/s superiores al ingresado: \n",cont);
        for (j=0;j<cont;j++){
            printf ("En la posicion %d se encontro el dni %ld \n", j+1,empleados2[j]);

        }
    }
}

int main (){

    long int empleados[N],dni,dni2,empleados2[N];
    carga (empleados);
   printf ("Ingrese el DNI a buscar: \n");
    scanf ("%ld", &dni);
    busqueda(empleados,dni);
    printf ("Ingrese un DNI: \n");
    scanf ("%ld", &dni2);
    dnisuperiores (empleados,empleados2,dni2);
    
}
