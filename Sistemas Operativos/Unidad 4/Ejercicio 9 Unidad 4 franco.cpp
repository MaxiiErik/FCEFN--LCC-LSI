/*El Ministerio de Producción ha lanzado un Plan de Promoción de Capacitación de Empleados (PPCE) para las PYMES
(Pequeñas y Medianas Empresas). La siguiente tabla detalla los montos financiados para el año actual (expresados
en millones de pesos) según las distintas categorías/sectores, lo que permite clasificar cada una de las empresas.
a) Indicar el monto total financiado para una categoría ingresada por teclado.
b) Indicar el monto total financiado para el sector de servicios, sin importar la categoría de la empresa.
c) Emitir un listado con el total financiado, sin importar la categoría/ sector.
d) Emitir un listado con los montos superiores a uno ingresado por teclado, y a continuación los inferiores e iguales,
indicando sector y categoría. */
#include <stdio.h>
#include <string.h>
#define filas 3 //categorias 
#define columnas 5 // sectores 
typedef struct {
    char nombre[50], categoria[20];
    float monto;
}sectores;
typedef sectores tabla [filas][columnas];
void carga_sectores (tabla s, int i, int pos) {
    if (i<columnas) {
        printf ("Ingrese un sector de la categoria ingresada: ");
        fflush (stdin);
        gets (s[pos][columnas].nombre);
        printf ("Ingrese el monto financiado: "); 
        scanf ("%f", &s[pos][columnas].monto);
        carga_sectores(s, i+1, pos);
    }
}
void posicion_categoria (char nombre[20], int &pos) {
    if (strcmp (nombre, "micro") == 0) {
        pos=0;
    } else if (strcmp(nombre, "pequeña") == 0) {
        pos=1;
        } else if (strcmp(nombre, "mediana")) {
            pos=2;
        }
} 
void carga (tabla s) {
    char nomb[20]; int pos, i=0;
    printf ("Ingrese una categroria (micro-pequeña-mediana), coloque FIN para terminar: ");
    fflush (stdin);
    gets (nomb);
    if (strcmp(nomb, "FIN") != 0) {
        posicion_categoria(nomb, pos);
        carga_sectores(s, i, pos);
        carga(s);
    }
}
int main () {
    tabla s;
    carga (s);
}