/*Ejercicio 5
Un local comercial de ventas de repuestos de automotores desea obtener cierta información sobre todas las ventas
registradas en un periodo de tiempo dado. Para ello el comercio cuenta con los siguientes datos, almacenados en
una estructura, referidos a los 250 artículos que están a la venta: Código, Nombre, Precio Unitario y Stock.
Los datos ingresados de cada una de las ventas efectuadas en ese periodo son: Nombre del artículo, Cantidad de
unidades vendidas. El ingreso de ventas termina con nombre “FIN”.
Se pide realizar un programa en C, que utilizando subprograma óptimos y estructuras adecuadas permita: 
a) Procesar las ventas registradas en ese periodo de tiempo
b) Mostrar los nombre de aquellos artículos que quedaron con stock nulo. 
c) Indicar el stock de un artículo cuyo código se ingresa por teclado.
d) Indicar el monto total obtenido por las ventas de los productos. */

#include <stdio.h>
#include <string.h>
#define N 250

struct articulos {
    int codigo;
    char nombre[50]; 
    float precioUnit;
    int stock;
};

struct artVenta {
    char nombreArt[50];
    int unidVendidas;
};

void cargaArticulos(articulos artcargado[N]) {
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

void ventaArticulos(artVenta artVendido[N],articulos artcargado[N]) {
    int bandera = 1, i = 0, j;
    float totalVentas = 0;
    printf("A continuacion se ingresaran los datos de las ventas (coloque FIN para terminar): \n");
    while (bandera == 1) {
        printf("Ingrese el nombre del articulo vendido: \n");
        scanf("%s", artVendido[i].nombreArt);
        if (stricmp(artVendido[i].nombreArt, "FIN") == 0) {
            bandera = 0;
        } else {
            printf("Ingrese la cantidad de unidades vendidas: \n");
            scanf("%d", &artVendido[i].unidVendidas);
        }
        for (j = 0; j < N; j++) {
            if (strcmp(artcargado[j].nombre, artVendido[i].nombreArt) == 0) {
                if (artVendido[i].unidVendidas <= artcargado[j].stock) {
                    totalVentas = totalVentas + (artVendido[i].unidVendidas * artcargado[j].precioUnit);
                    artcargado[j].stock = artcargado[j].stock - artVendido[i].unidVendidas;
                } else {
                    printf("No hay suficiente stock. \n");
                }
            }
        }
        printf("El monto total de las ventas es de: $%.2f\n", totalVentas);
        i++;
    }
}

void stocknulo(articulos artcargado[N]) {
    printf("Se mostraran los articulos con stock nulo: \n");
    for (int i = 0; i < N; i++) {
        if (artcargado[i].stock == 0) {
            printf("%s\n", artcargado[i].nombre);
        }
    }
}

void busqueda(int codigo, articulos artcargado[N]) {
    for (int i = 0; i < N; i++) {
        if (codigo == artcargado[i].codigo) {
            printf("El nombre del articulo es: %s\n", artcargado[i].nombre);
            printf("El codigo del articulo es: %d\n", artcargado[i].codigo);
            printf("El stock del articulo es: %d\n", artcargado[i].stock);
            printf("El precio del articulo es: $%.2f\n", artcargado[i].precioUnit);
        }
    }
}

int main() {
    int codigo;
    articulos artcargado[N];
    artVenta artVendido[N];
    cargaArticulos(artcargado);
    ventaArticulos(artVendido, artcargado);
    stocknulo(artcargado);
    printf("Ingrese el codigo del articulo para buscarlo en la base de datos: \n");
    scanf("%d", &codigo);
    busqueda(codigo, artcargado);
}
