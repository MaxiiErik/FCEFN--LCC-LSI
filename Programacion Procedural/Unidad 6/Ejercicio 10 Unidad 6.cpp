/*Ejercicio 10
La empresa Más Ventas necesita tener la posibilidad de actualizar el precio de sus productos considerando las
alternativas detalladas:
1. Actualizar por código de producto, ingresando para ello Código del producto y el  porcentaje de actualización.
2. Actualizar por rubro del artículo, detallando para lograrlo el rubro y el porcentaje de actualización.
El archivo que tiene la empresa está ordenado por código  de producto y contiene la siguiente información: Código
de producto, Nombre del producto, Rubro, Precio, Stock
Se pide realizar un programa óptimo que a través del uso de funciones genere un menú de opciones que responda a
las siguientes solicitudes:

3. Obtener un listado de los productos antes de la actualización.
4. Obtener un listado luego de la actualización de 4 productos, dos por actualizado por código y dos por rubro.
*/
#include <stdio.h>
#include <string.h>
#include <malloc.h>

struct empresa
{
    int codP;
    char nomP[50];
    char rubro[50];
    float precioP;
    int stock;
};
void carga(FILE *a)
{
    empresa p;
    a = fopen("PATAS.DAT", "wb+");
    rewind(a);
    printf("Ingrese el nombre del Producto, (FIN para finalizar)\n");
    fflush(stdin);
    gets(p.nomP);
    while (strcmp((p.nomP), "FIN"))
    {
        printf("Ingrese el codigo de pruducto\n");
        scanf("%d", &p.codP);
        printf("Ingrese el rubro del producto:\n");
        fflush(stdin);
        gets(p.rubro);
        printf("Ingrese el precio del Producto\n");
        scanf("%f", &p.precioP);
        printf("Ingrese el stock del producto:\n");
        scanf("%f", &p.stock);
        fwrite(&p, sizeof(p), 1, a);
        printf("Ingrese el nombre del Producto, (FIN para finalizar)\n");
        fflush(stdin);
        gets(p.nomP);
    }
    fclose(a);
}
void actcod(FILE *arc)
{
    int cod, i;
    char nombreN[50], rubro[50];
    empresa p;
    arc = fopen("PATAS.DAT", "w+");
    printf("Ingrese el codigo de producto a actualizar:\n");
    scanf("%d", &cod);
    while (cod != 0)
    {
        fread(&p, sizeof(p), 1, arc);
        if (cod == p.codP)
        {
            printf("Que datos desea cabiar para el producto con codigo: %d\n1-Nombre de producto\n2-Codigo de producto\n3-Rubro de producto\4-Precio de producto\n5-Stock\n", cod);
            scanf("%d", &i);
            switch (i)
            {
            case 1:
                printf("El nombre del producto actual es: %s");
                puts(p.nomP);
                printf("\nIngrese el nombre a cambiar:\n");
                gets(nombreN);
                if (strcpy(p.nomP, nombreN) == 0)
                {
                    printf("Nombre cambiado con exito!\n");
                }
                else
                {
                    printf("Error al cambiar el nombre :(\n");
                }
                break;
            case 2:
                printf("El codigo del producto actual es: %d", p.codP);
                printf("Ingrese el codigo de producto nuevo\n");
                scanf("%d", &p.codP);
                break;
            case 3:
                printf("El rubro del produto actual es: %s\n");
                puts(p.rubro);
                printf("\nIngrese el rubro nuevo\n");
                gets(rubro);
                if (strcpy(p.rubro, rubro) == 0)
                {
                    printf("Rubro actualizado con exito\n");
                }
                else
                {
                    printf("Error en el cambio de rubro\n");
                }
                break;
            case 4:
                printf("El precio actual del producto es: %.2f", p.precioP);
                printf("Ingrese el nuevo precio:\n");
                scanf("%d", &p.precioP);
                break;
            case 5:
                printf("El stock del producto es: %d", p.stock);
                printf("Ingrese el nuevo stock:\n");
                scanf("%d", &p.stock);
                break;
            default:
                break;
            }
            fwrite(&p, sizeof(p), 1, arc);
        }
        printf("Ingrese el codigo de producto a actualizar:\n");
        scanf("%d", &cod);
    }
}

int main()
{
    int op;
    FILE *archivo;
    printf("Elija una opcion\n1-Carga\n2-Actualizar(por codigo de producto)\n3-Actualizar(por rubro del producto)\n3-Mostrar Listado\n");
    scanf("%d", &op);
    switch (op)
    {
    case 1:
        carga(archivo);
        break;
    case 2:
        actcod(archivo);
    default:
        break;
    }
}