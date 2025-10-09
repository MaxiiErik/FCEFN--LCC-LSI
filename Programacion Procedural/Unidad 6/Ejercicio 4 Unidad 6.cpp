/*Ejercicio 4
Una Empresa Constructora procesa el archivo ASPIRANTES.DAT. Este archivo almacena la información de los
aspirantes a un nuevo barrio a construirse: número aspirante, apellido y nombre, cantidad de Integrantes del grupo
familiar, cantidad de cuotas e importe de cuota.
El archivo no posee ningún orden en particular.
Se pide realizar un programa óptimo que a través del uso de funciones genere un menú de opciones que responda a
las siguientes solicitudes:
a) Listar los aspirantes que han pagado más de $77.500, indicando apellido y nombre, cantidad de cuotas e importe
total abonado a la empresa.
b) Dado un apellido y nombre que se ingresa por teclado, indicar la cantidad de cuotas y la cantidad de integrantes.
c) La empresa ha generado un método de selección, que consiste en otorgar una casa a los aspirantes que tienen
familia numerosa (cantidad de integrantes del grupo familiar mayor a cinco). Generar una nueva estructura que
almacene el apellido y nombre y cantidad de integrantes de los aspirantes que cumplen con la condición.
d) Utilizando la estructura generada, mostrar en forma ordenada alfabéticamente, nombre y apellido de cada uno de
los aspirantes seleccionados. */
#include <stdio.h>
#include <string.h>
#include <malloc.h>
typedef struct
{
    int nro;
    char nom[30];
    int cantintegrantes;
    int cantcuotas;
    float importe;
} barrio;
typedef struct
{
    char nom[30];
    int cantintegrantes;
} datos;
struct nodo
{
    datos opc;
    struct nodo *sig;
};
typedef struct nodo *puntero;
void carga(FILE *x)
{
    barrio y;
    printf("\nIngrese nombre (fin para terminar)\n");
    fflush(stdin);
    gets(y.nom);
    while (stricmp(y.nom, "FIN") != 0)
    {
        printf("Ingrese numero de aspirante\n");
        scanf("%d", &y.nro);
        printf("Ingrese cantidad de integrantes del grupo familiar\n");
        scanf("%d", &y.cantintegrantes);
        printf("Ingrese cantidad de cuotas \n");
        scanf("%d", &y.cantcuotas);
        printf("Ingrese importe de cuota\n");
        scanf("%f", &y.importe);
        fwrite(&y, sizeof(y), 1, x);
        printf("Ingrese nombre (fin para terminar)\n");
        fflush(stdin);
        gets(y.nom);
    }
}
void mostrar(FILE *x)
{
    barrio y;
    int i = 1;
    rewind(x);
    fread(&y, sizeof(y), 1, x);
    printf("------INFORMACION DE LOS ASPIRANTES------\n");
    while ((feof(x)) == 0)
    {
        printf("Informacion del aspirante %d\n", i);
        printf("Nombre: %s\n Numero: %d\n Cantidad de integrantes: %d\n Cantidad de cuotas: %d \n Importe: %.2f\n", y.nom, y.nro, y.cantintegrantes, y.cantcuotas, y.importe);
        i = 1 + 1;
        fread(&y, sizeof(y), 1, x);
    }
}
void listar(FILE *x)
{
    barrio y;
    float aux;
    int i = 1;
    rewind(x);
    fread(&y, sizeof(y), 1, x);
    printf("------INFORMACION DE LOS ASPIRANTES CON PAGOS MAYOR $77500------\n");
    while ((feof(x)) == 0)
    {
        aux = y.cantcuotas * y.importe;
        if (aux > 77500)
        {
            printf("Informacion del aspirante %d\n", i);
            printf("Nombre: %s\n Cantidad de cuotas: %d \n Importe de cada cuota: %.2f\n Importe total: %.2f\n", y.nom, y.cantcuotas, y.importe, aux);
        }

        i = 1 + 1;
        fread(&y, sizeof(y), 1, x);
    }
}
void buscar(FILE *x)
{
    char aux[30];
    barrio y;
    int b = 0;
    rewind(x);
    printf("Ingrese nombre a buscar: \n");
    fflush(stdin);
    gets(aux);
    fread(&y, sizeof(y), 1, x);
    while (((feof(x)) == 0) && (b == 0))
    {
        if ((stricmp(aux, y.nom)) == 0)
        {
            b = 1;
            printf("Cantidad de integrantes:%d \n Cantidad de cuotas: %d\n", y.cantintegrantes, y.cantcuotas);
        }
        fread(&y, sizeof(y), 1, x);
    }
    if (b == 0)
    {
        printf("No se encontro el nombre ingresado");
    }
}

void inciso3(FILE *x, puntero &cab)
{
    barrio y;
    puntero nuevo;
    rewind(x);
    fread(&y, sizeof(y), 1, x);
    while ((feof(x) == 0))
    {
        if (y.cantintegrantes > 5)
        {
            nuevo = (puntero)malloc(sizeof(struct nodo));
            nuevo->opc.cantintegrantes = y.cantintegrantes;
            strcpy(nuevo->opc.nom, y.nom);
            nuevo->sig = cab; // la direccion que apunta nuevo sera null
            cab = nuevo;
        }
        fread(&y, sizeof(y), 1, x);
    }
}
void mostrarlista(puntero cab)
{
    int i = 1;
    while (cab != NULL)
    {
        printf("Datos de la persona %d:\n Cantidad de integrantes: %d\n Nombre:", i, cab->opc.cantintegrantes);
        puts(cab->opc.nom);
        cab = cab->sig; // me mueve a la posicion siguiente para poder salir del while
        i = i + 1;
    }
}
void inciso4(puntero &cab)
{
    /*d) Utilizando la estructura generada, mostrar en forma ordenada alfabéticamente, nombre y apellido de cada uno de
los aspirantes seleccionados. */
    puntero k, cota, p;
    char aux[30];
    cota = NULL;
    k = NULL;
    while (k != cab) // es lo mismo que decir que cabeza sea distito de NULL
    {
        k = cab;
        p = cab;
        while (p->sig != cota)
        {
            if (strcmp(p->opc.nom, p->sig->opc.nom) > 0)
            {
                strcpy(aux, p->sig->opc.nom);
                strcpy(p->sig->opc.nom, p->opc.nom);
                strcpy(p->opc.nom, aux);
                k = p;
            }
            p = p->sig;
        }
        cota = k->sig;
    }
}
int main()
{
    FILE *x;
    puntero cab = NULL;
    int cod;
    x = fopen("ASPIRANTES.DAT", "wb");
    carga(x);
    fclose(x);
    x = fopen("ASPIRANTES.DAT", "rb");
    mostrar(x);
    fclose(x);

    if ((x = fopen("ASPIRANTES.DAT", "r+")) != NULL)
    {

        do
        {
            printf("---MENU DE OPCIONES---\n");
            printf("1: LISTAR ASPIRANTES QUE HAN PAGADO MAS DE $77.500\n");
            printf("2: BUSCAR DATOS POR NOMBRE Y APELLIDO\n");
            printf("3: DATOS DE FAMILIAS DE MAS DE 5 INTEGRANTES \n");
            printf("4: NOMBRE Y APELLIDO DE LOS SELCCIONADOS ORDENADOS\n");
            printf("-----> INGRESE OPCION, SE INGRESA 0 PARA FINALIZAR: ");
            scanf("%d", &cod);
            switch (cod)
            {
            case 1:
                printf("1: LISTAR ASPIRANTES QUE HAN PAGADO MAS DE $77.500\n");
                listar(x);
                break;
            case 2:
                printf("2: BUSCAR DATOS POR NOMBRE Y APELLIDO\n");
                buscar(x);
                break;
            case 3:
                printf("3: DATOS DE FAMILIAS DE MAS DE 5 INTEGRANTES \n");
                inciso3(x, cab);
                mostrarlista(cab);
                break;
            case 4:
                printf("4: NOMBRE Y APELLIDO DE LOS SELCCIONADOS ORDENADOS\n");
                inciso4(cab);
                mostrarlista(cab);
                break;
            case 0:
                printf("FINALIZO, HASTA LUEGO \n");
                break;
            default:
                printf("INGRESO MAL LA OPCION, INTENTE NUEVAMENTE\n");
                break;
            }
        } while (cod != 0);
    }
}