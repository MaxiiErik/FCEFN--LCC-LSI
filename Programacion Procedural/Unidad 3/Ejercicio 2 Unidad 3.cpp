/*Ejercicio 2 
Un local comercial de ventas de repuestos de automotores desea obtener cierta información sobre todas las ventas 
registradas en un periodo de tiempo dado. El comercio cuenta con 250 artículos, almacenados en una estructura y 
de los cuales se conocen los siguientes datos: Código, Nombre, Precio Unitario y Stock. 
Se procesan las ventas y los datos ingresados de cada una son: Nombre del artículo, Cantidad de unidades vendidas
(con esta información actualizar el stock de cada artículo). El ingreso de ventas termina con nombre igual “FIN”.
Se pide realizar un programa en C, que utilizando subprogramas óptimos y estructuras adecuadas permita:
1. Procesar las ventas registradas en ese periodo de tiempo.
2. Mostrar en el main la cantidad de artículos que quedaron con stock nulo y cuantos tienen un precio mayor a 
$7000.
3. Imprimir los nombres de los 20 artículos que quedaron con mayor stock.
4. Indicar para cada artículo el monto total obtenido por ventas*/

#include <stdio.h>
#include <string.h>
#define N 250
#define C 20 //variable para el inciso 3

struct info{
    int codigo;
    char nombre[60];
    float precioUnit;
    int stock;
};

struct venta{
    char nombre[60];
    int unidadVend;
};


void cargaArticulos(info artcargado[N]) {
    int i;
    for (i = 0; i < N; i++) {
        printf("Ingrese el codigo del articulo a cargar en la base de datos: \n");
        scanf("%d", &artcargado[i].codigo);
        printf("Ingrese el nombre del articulo a cargar en la base de datos: \n");
        fflush(stdin);
        scanf("%s", artcargado[i].nombre);
        printf("Ingrese el precio del articulo a cargar en la base de datos: \n");
        scanf("%f", &artcargado[i].precioUnit);
        printf("Ingrese el stock del articulo a cargar en la base de datos: \n");
        scanf("%d", &artcargado[i].stock);
    }
}

void ventaArticulos(venta artVendido[N],info artcargado[N]) {
    int bandera = 1, i = 0, j;
    float totalVentas = 0;
    printf("A continuacion se ingresaran los datos de las ventas (coloque FIN para terminar): \n");
    while (bandera == 1) {
        printf("Ingrese el nombre del articulo vendido: \n");
        scanf("%s", artVendido[i].nombre);
        if (stricmp(artVendido[i].nombre, "FIN") == 0) {
            bandera = 0;
        } else {
            printf("Ingrese la cantidad de unidades vendidas: \n");
            scanf("%d", &artVendido[i].unidadVend);
        }
        for (j = 0; j < N; j++) {
            if (strcmp(artcargado[j].nombre, artVendido[i].nombre) == 0) {
                if (artVendido[i].unidadVend <= artcargado[j].stock) {
                    totalVentas = totalVentas + (artVendido[i].unidadVend * artcargado[j].precioUnit);
                    artcargado[j].stock = artcargado[j].stock - artVendido[i].unidadVend;
                } else {
                    printf("No hay suficiente stock. \n");
                }
            }
        }
        printf("El monto total de las ventas es de: $%.2f\n", totalVentas);
        i++;
    }
}

int stocknulo(info artcargado[N], int & mayor7) {
    int cont=0, i,j,cont2=0;
    for (i = 0; i < N; i++) {
        if (artcargado[i].stock == 0) {
            cont++;
        }
    }
    for (j = 0; j < N; j++) {
        if (artcargado[j].precioUnit >7000) {
            cont2++;
        }
    }
    mayor7=cont2;
    return (cont);
}

void ordenar (info artcargado[N]){
    int k,i,cota;
    info aux;
    cota=N-1;
    k=1;
    while (k!=-1){
        k=-1;
        for ( i = 0; i < cota-1; i++)
        {
            if (artcargado[i].stock < artcargado[i+1].stock)
            {
                aux=artcargado[i];
                artcargado[i]=artcargado[i+1];
                artcargado[i+1]=aux;
                k=i;
            }
            
        }
        cota=k;
    }
}
void mayorStock (info artcargado[N]){
    int i;
    printf ("Se mostraran los %d articulos con mayor stock: \n",C);
    for ( i = 0; i < C; i++)
    {
        printf ("%s \n", artcargado[i].nombre);
    }
    
}

void montoTotal (info artCargado[N], venta artVendido[N]){
    float montoTotall=0;
    int i,j;
    for (i = 0; i < N; i++)
    {
        for (j = 0; j < N; j++)
        {
            if (strcmp(artCargado[j].nombre, artVendido[i].nombre)==0)
            {
                montoTotall=montoTotall+artVendido[i].unidadVend*artCargado[j].precioUnit;
            }
        }
    printf("Articulo: %s, Monto Total: $%.2f\n", artVendido[i].nombre, montoTotall);
    }
}

int main (){
    int stockNulo, mayor7;
    info artcargado [N];
    venta artVendido[N];
    cargaArticulos(artcargado);
    ventaArticulos(artVendido, artcargado);
    stockNulo=stocknulo(artcargado, mayor7);
    printf ("Los articulos con stock nulo son: %d \n",stockNulo);
    printf("Los articulos con precio mayores a $7000 son: %d \n",mayor7);
    ordenar (artcargado);
    mayorStock (artcargado);
    montoTotal (artcargado, artVendido);

}