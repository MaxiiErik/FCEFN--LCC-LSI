/*Ejercicio 5
En la Facultad se realiza un congreso para el cual se destinan 6 salas de conferencias y cada una representa un área 
temática. En cada sala se dictarán 4 conferencias en distintos turnos. Para procesar la información, en un primer 
momento y por única vez se ingresa el nombre de cada una de las 6 áreas temáticas que se tratarán en el congreso y 
el cupo de personas para la sala donde se dictará la misma. Por cada interesado se ingresa su nombre, nombre del 
área temática, y número correspondiente a la conferencia a la que quiere asistir. La inscripción se realiza previa 
verificación del cupo de la sala. A partir de la información ingresada generar una tabla que permita responder los 
siguientes ítems:
1. Decir para cada área temática qué conferencia tuvo menos asistentes y cuál la mayor cantidad (Suponer el mayor y el menor como valores únicos).
3. Indicar el nombre del área temática con menos inscriptos.
4. Dado un nombre de área temática decir cuál fue el promedio de inscriptos.
5. Indicar la/s áreas temáticas que en algún turno tuvieron la sala completa, si las hubiera*/
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define S 2
#define T 2

struct y
{
    char nom[20];
};

struct x{
    int cupos;
int cupos2;
    int cont;
};
int busca (y nombre[S], char xd[20]){
int i;
i=0;
while((i<S)&&(strcmp(nombre[i].nom, xd) != 0)){
i=i+1;
}
return (i);
}

void carga (x arreglo[S][T], y nombre[S]){
    int i,j;
    for (i = 0; i < S; i++)
    {
           printf("ingrese nombre de la sala %d: \n", i+1);
    fflush(stdin);
    gets(nombre[i].nom); 
        for ( j = 0; j < T; j++)
        {
            printf("ingrese cupos disponibles para el turno:  %d\n", j+1);
            scanf("%d", &arreglo[i][j].cupos);
            arreglo[i][j].cupos2=arreglo[i][j].cupos;
arreglo[i][j].cont=0;
        }   
    }
}
void interesado (x arreglo [S][T], y nombre[S]){
int p,cod;
char xd[20];
    printf("ingrese nombre de la sala a la que se desea incribir, ingrese FIN para finalizar: \n");
    fflush(stdin);
    gets(xd);
while ((strcmp(xd, "FIN")!=0)){ 

    p=busca(nombre, xd);
    if (p<S)
    {
        printf("ingrese turno \n ");
        scanf("%d", &cod);
        arreglo[p][cod-1].cont=arreglo[p][cod-1].cont+1;
        arreglo[p][cod-1].cupos2=arreglo[p][cod-1].cupos2-1;
    }
    
        printf("ingrese nombre de la sala a la que se desea incribir, ingrese FIN para finalizar: \n");
    fflush(stdin);
    gets(xd);
}  }
void menormayor(x arreglo[S][T]){
int i, men,j, may, aux, aux1;
for (i = 0; i < S; i++)
{ men=900;
may=0;
  for (j = 0; j < T; j++){ 
  
     if (arreglo[i][j].cont<men)
 {
    men=arreglo[i][j].cont;
    aux=j;
 }
if (arreglo[i][j].cont>may)
{
    may=arreglo[i][j].cont;
    aux1=j;
}
printf("el turno con mayor asistencias en la sala %d es %d y menor %d \n",i+1, aux1+1, aux+1 );
 }
}
   }
   void menos (x arreglo[S][T], y nombre[S]){
int i,j, con, min, aux;
for (i = 0; i <S; i++)
{ 
    con=0;
    for (j= 0; j < T; j++)
    {
        con=con+arreglo[i][j].cont;

        
    }
            if (con<min)
        {
            min=con;
            fflush(stdin);
            aux=i;

        }
}
printf("la sala con menos inscriptos es: \n ");
puts(nombre[aux].nom);
   }
   void promedio (x arreglo[S][T], y nombre [S]){
    int p, sum=0,sum1=0, i;
    float prom;
    char xd[20];
    printf("ingrese nombre de la sala \n ");
    fflush(stdin);
    gets(xd); 
    p=busca(nombre, xd);
    if (p<S)
    {
        for (i = 0; i < T; i++)
        {
            sum=sum+arreglo[p][i].cont;
            sum1=sum1+arreglo[p][i].cupos;
        }
        
prom=(sum1/sum)*100;
    printf("el promedio de inscriptos de esa sala es %f \n", prom);
    }
   }
   void completo(x arreglo[S][T]){
int i, j;
for ( i = 0; i < S; i++)
{
    for (j = 0; j < T; j++)
    {
        if (arreglo[i][j].cupos2==0)
        {
            printf("\n la sala tiene %d un cupo completo en el turno: %d\n", i+1, j+1);
        }
        
    }
    
}

   }
int main(){
y nombre[S]; //como hago para hacer un arreglo de caracteres
x arreglo[S][T];
carga(arreglo, nombre); 
interesado(arreglo, nombre);
menormayor(arreglo);
menos(arreglo, nombre);
promedio(arreglo, nombre);
completo(arreglo);
}