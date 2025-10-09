/*Ejercicio 9
Una empresa de seguros procesa la información de las ventas que han realizado sus 10 promotores. De cada uno de
los 10 promotores se conoce el código de sector donde trabaja (número entre 30 y 37) codificado: 30: Moto - 31:
Auto - 32: Camioneta - 33: Camión - 34: Ómnibus de Corta distancia - 35: Ómnibus de larga distancia - 36: Combis de
pasajeros - 37: taxis.
De cada seguro (son 3 tipos de seguros distintos) se conoce el tipo (una letra entre “A” y
“C”), el nombre y su precio. Los tipos de seguro se codifican: “A”: Seguro contra terceros, “B”: Seguro de Incendio y
“C”: Seguro Total.
Nota: Leer la información que se pide, y de acuerdo a eso, ¿Qué estructura es la más adecuada para el
almacenamiento de los datos?
Se pide realizar un programa que permita (utilizando Menú de opciones):
1. Ingresar las ventas de seguros realizadas. Por cada venta se ingresa número de promotor (de 1...10) y tipo de
seguro(“A”…“C”). Las ventas no traen ningún orden específico y termina el ingreso con número de promotor
igual a 0.
2. Ingresar un tipo de seguro e indicar en qué sector se lo vende más y cuantos promotores tiene ese sector.
4. Dado un número de sector, indicar cuál es el seguro que más se consume.
5. Indicar para cada tipo de seguro, el nombre y el importe total de venta.
*/

#include <stdio.h>
#define sector 8
#define seguro 3
#define N 10

typedef struct 
{
    char nombre[30];
    float precio;
    char tipo;
}seguroo;

void ingresarVenta (int vendedores [N]){
   int codVend;
   
    
}


int main(){
    int opcion,vendedores[N];
    int segurosxsector[sector][seguro];
    //carga(vendedores);
    printf ("1.Ingrear Venta\n");
    printf ("2.Ingresar tipo de seguro\n");
    printf ("4.Buscar por sector\n");
    printf ("5.Detalle de todos los seguros\n");
    printf("Elija una opcion: \n");
    scanf("%d",&opcion);
    do{
        switch (opcion)
        {
           case 1: ingresarVenta(); break;
            //case 2://subprograma break;
            //case 3://subprograma break;
            //case 4://subprograma break;
            //case 5://subprograma break;
        }
    } while (opcion!=0);
    
}