/*Ejercicio 3
El Instituto Provincial de la Vivienda ha implementado un sistema que consta de 5 planes de pago distintos, con el fin
de que los adjudicatarios de sus viviendas puedan cancelar sus deudas. Se ingresa la cantidad de adjudicatarios y por
cada uno de ellos el DNI, código de plan al que adhiere (1..5) y monto adeudado. 
Se pide: 
a) Cargar en una estructura de datos adecuada la información que se posee.
b) Para un adjudicatario cuyo DNI se ingresa por teclado, indicar el número de plan al cual se adhirió y el monto
adeudado.
c) Indicar para cada plan cuantos adjudicatarios adhirieron.
d) Mostrar el mapa de memoria, después de ejecutar la función que carga los datos.
*/
#include<stdlib.h>
#include<stdio.h>
#include<string.h>
#include<malloc.h>

struct datos
{
    int DNI;
    int CodPlan;
    float montoAdeudado;
};

void carga (datos *adj, int cAdj){
    static int i = 0;
    if (i != cAdj) 
    {
        printf("Se cargaran los datos del adjudicatario n %d: \n",i+1);
        printf("DNI: \n");
        scanf("%d",&adj[i].DNI);
        printf("Codigo de plan:\n");
        scanf("%d",&adj[i].CodPlan);
        printf("Monto adeudado:\n");
        scanf("%f",&adj[i].montoAdeudado);
        i++;
        carga(adj,cAdj);
    }
    else
    {
        printf("Se completo la carga de los adjudicatarios\n");
        i=0;
    }
}

void muestra (datos *adj, int cAdj){
    int i;
    printf("\n A continuacion se mostraran los datos de los adjudicatarios\n");
    printf("---------------------------------------\n");
    for ( i = 0; i < cAdj; i++)
    {
        printf("Los datos del adjudicatario %d son:\n",i+1);
        printf("DNI:%d \n",adj[i].DNI);
        printf("Cod.Plan:%d \n",adj[i].CodPlan);
        printf("Monto adeudado:%.2f \n",adj[i].montoAdeudado);
        printf("---------------------------------------\n");
    }
    
}

void busqueda (datos *adj, int cAdj, int DNIB){
    static int i=0;
    if (i<cAdj)
    {
        if (adj[i].DNI==DNIB)
        {
            printf("Los datos del adjudicatario cuyo DNI es %d son:\n",DNIB);
            printf("Codigo de plan: %d\n", adj[i].CodPlan);
            printf("Monto adeudado: %.2f\n", adj[i].montoAdeudado);
            printf("---------------------------------------\n");
        }
        else{
        i++;
        busqueda(adj,cAdj,DNIB);}
    }
    else
    {
        i=0;
    }
    
}

void cereo(int *planes, int tmno){
    int i;
    for ( i = 0; i < tmno; i++)
    {
        planes[i]=0;
    }
    
}

void adjPlanes(int *planes, datos *adj, int cAdj, int tmno) {
    for (int i = 0; i < cAdj; i++) {
        switch (adj[i].CodPlan) {
            case 1:
                planes[0]++;
                break;
            case 2:
                planes[1]++; 
                break;
            case 3:
                planes[2]++; 
                break;
            case 4:
                planes[3]++; 
                break;
            case 5:
                planes[4]++;
                break;
            default:
                break;
        }
    }
    printf("Numero de adjudicatarios por plan:\n");
    for (int i = 0; i < tmno; i++) {
        printf("Plan %d: %d adjudicatarios\n", i + 1, planes[i]);
    }
}

int main (){
    int cAdj,DNIB,*planes;
    datos *adj;
    printf("Ingrese la cantidad de adjuicatarios: \n");
    scanf("%d",&cAdj);
    adj=(datos *) malloc (sizeof(datos)*cAdj);
    carga(adj,cAdj);
    muestra(adj,cAdj);
    printf("Ingrese un DNI a buscar: \n");
    scanf("%d",&DNIB);
    busqueda(adj,cAdj,DNIB);
    planes=(int *)malloc(sizeof(int)*5);
    cereo(planes,5);
    adjPlanes(planes,adj,cAdj,5);
}
