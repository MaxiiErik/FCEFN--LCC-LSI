/*Ejercicio 9
Una consultora contable realiza la liquidación de haberes de los empleados de varias PYMES. Para ello posee un
archivo con información de empleados “EMPLEADOS.dat” de diferentes empresas: Nombre del Empleado, Nombre
de la Empresa, DNI, CUIT y sueldo neto. El archivo está ordenado por nombre de empresa.
Se pide realizar un programa que:
1. Emita un listado ordenado por empresa con la liquidación de haberes de cada empleado. Además, el listado
debe incluir el total a pagar en concepto de sueldo por cada empresa.
2.Generar el archivo “EMPRESAS.dat” que almacena para cada empresa la siguiente información: Nombre, total de
empleados, total pagado en concepto de liquidación.
*/

#include <stdio.h>
#include <string.h>
#include <malloc.h>
struct EMPLEADO
{
    char nombree[50];
    char nombreemp[50];
    int dni;
    long int cuit;
    float sueldo;
};
struct empresa
{
    char nombre[50];
    int total;
    float totalpagado;
};

void carga(FILE *a)
{
    EMPLEADO p;
    a = fopen("EMPLEADOS.DAT", "wb+");
    rewind(a);
    printf("Ingrese el nombre de la EMPRESA, (FIN para finalizar)\n");
    fflush(stdin);
    gets(p.nombreemp);
    while (strcmp((p.nombreemp), "FIN"))
    {
        printf("Ingrese el nombre del empleado:\n");
        fflush(stdin);
        gets(p.nombree);
        printf("Ingrese el DNI del empleado:\n");
        scanf("%d", &p.dni);
        printf("Ingrese el CUIT del empleado:\n");
        scanf("%d", &p.cuit);
        printf("Ingrese el sueldo del empleado:\n");
        scanf("%f", &p.sueldo);
        fwrite(&p, sizeof(p), 1, a);
        printf("Ingrese el nombre de la EMPRESA, (FIN para finalizar)\n");
        fflush(stdin);
        gets(p.nombreemp);
    }
    fclose(a);
}
void mostrar(FILE *archi)
{
    EMPLEADO c;
    archi = fopen("EMPLEADOS.DAT", "r+");

    printf("Informacion de cada empleado:\n");

    while (fread(&c, sizeof(c), 1, archi) != 0)
    {
        printf("Nombre empresa: %s\n", c.nombreemp);
        printf("Nombre empleado: %s\n", c.nombree);
        printf("DNI: %d\n", c.dni);
        printf("CUIT: %d\n", c.cuit);
        printf("Sueldo: %.2f\n", c.sueldo);
        printf("-------------------------------------\n");
    }
    fclose(archi);
}
void listado(FILE *a)
{
    // 1. Emita un listado ordenado por empresa con la liquidación de haberes de cada empleado. Además, el listado debe incluir el total a pagar en concepto de sueldo por cada empresa.
    a = fopen("EMPLEADOS.DAT", "r+");
    EMPLEADO p;
    rewind(a);
    char aux[50];
    float sueldoT = 0;
    int c = 0, i = 1;
    rewind(a);
    printf("*************LISTADO DE LIQUIDACION*********************\n");
    fread(&p, sizeof(p), 1, a);
    strcpy(aux, p.nombreemp);
    while (feof(a) == 0)
    {
        if (c == 0)
        {
            printf("Lista de empleados de %s\n", aux);
            printf("      DNI          Nombre             Sueldo\n");
        }
        if (strcmp(aux, p.nombreemp) == 0)
        {
            c = 1;
            printf("%d    %d         %s                  %.2f\n", i, p.dni, p.nombree, p.sueldo);
            i += 1;
            sueldoT += p.sueldo;
        }
        else
        {
            printf("Total pagado por %s es de: $%.2f\n", aux, sueldoT);
            strcpy(aux, p.nombreemp);
            printf("Lista de empleados de %s\n", aux);
            i = 1;
            printf("      DNI          Nombre             Sueldo\n");
            printf("%d    %d       %s                  %.2f\n", i, p.dni, p.nombree, p.sueldo);
            i += 1;
            sueldoT = 0;
            sueldoT += p.sueldo;
        }
        fread(&p, sizeof(p), 1, a);
    }
    printf("Total pagado por %s es de: $%.2f\n", aux, sueldoT);
    strcpy(aux, p.nombreemp);
    sueldoT = 0;
    c = 0;
    i = 1;
    fclose(a);
}
void generar(FILE *x, FILE *z)
{
    EMPLEADO y;
    empresa p;
    char aux[40];
    float acum = 0;
    int c = 0, i = 1;
    rewind(x);
    printf("******LISTADO DE LIQUIDACION******\n");
    fread(&y, sizeof(y), 1, x);
    strcpy(aux, y.nombreemp);
    while (feof(x) == 0)
    {

        if (c == 0)
        {
            printf("\nLISTA DE EMPLEADOS DE %s\n", aux);
        }

        if (strcmp(aux, y.nombreemp) == 0)
        {
            c = 1;
            printf("\n %d)- NOMBRE: %s   DNI: %d    SUELDO: %.2f", i, y.nombree, y.dni, y.sueldo);
            i = 1 + i;
            acum = acum + y.sueldo;
        }
        else
        {
            printf("\nTOTAL PAGADO POR %s ES DE : %.2f\n", aux, acum);
            p.total = i - 1; // empiezo a hacer la escritura del otro archivo
            p.totalpagado = acum;
            strcpy(p.nombre, aux);
            fwrite(&p, sizeof(p), 1, z);
            strcpy(aux, y.nombreemp);
            printf("\nLISTA DE EMPLEADOS DE %s\n", aux);
            i = 1;
            printf("\n %d)- NOMBRE: %s   DNI: %d    SUELDO: %.2f", i, y.nombreemp, y.dni, y.sueldo);
            i = i + 1;
            acum = 0;
            acum = acum + y.sueldo;
        }
        fread(&y, sizeof(y), 1, x);
    }
    printf("\nTOTAL PAGADO POR %s ES DE : %.2f\n", aux, acum);
    p.total = i - 1; // empiezo a hacer la escritura del otro archivo
    p.totalpagado = acum;
    strcpy(p.nombre, aux);
    fwrite(&p, sizeof(p), 1, z);
    fclose(x);
    fclose(z);

}

int main()
{
    FILE *archivo1, *archivo2;
    carga(archivo1);
    mostrar(archivo1);
    listado(archivo1);
    generar(archivo1, archivo2);
}
