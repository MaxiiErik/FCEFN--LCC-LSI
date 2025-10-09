/*Ejercicio 1
Se tiene un archivo "DATOS .DAT" con la información del caudal de agua de 5 rios. De cada rio se tiene
registrado: caudal de agua, código de rio (1.,5), número de mes en que se hizo medición (1..12)}
Se pide que usando funciones para cada ítem, resuelva lo siguiente:
1) Ingresar un código de mes y mostrar los códigos de rio que se midieron en esa fecha
2) Generar un arreglo dinámico con el código de rio Y caudal para aquellos ríos medidos entre los meses 6 y 12.
3) Usando el arreglo generado, indicar cuantos rios tuvieron un caudal menos a 3 m3. Hacer una función recursiva que devuelva este resultado.
4) Eliminar el arreglo generado.*/
#include <stdio.h>
#include <string.h>
#include <malloc.h>

struct datos
{
    float caudal;
    int codigo_rio;
    int codigo_mes;
};
void carga(FILE *a)
{
    datos rio;
    int aux;
    a = fopen("DATOS.DAT", "w+");
    rewind(a);
    printf("Ingrese el codigo de rio (1-5), o ingrese 0 para finalizar la carga\n");
    scanf("%d", &aux);
    while (aux != 0)
    {
        rio.codigo_rio = aux;
        printf("\nIngrese el codigo de mes (1-12): ");
        scanf("%d", &rio.codigo_mes);
        printf("\nIngrese el caudal de agua: ");
        scanf("%f", &rio.caudal);
        fwrite(&rio, sizeof(rio), 1, a);
        printf("Ingrese el codigo de rio (1-5), o ingrese 0 para finalizar la carga\n");
        scanf("%d", &aux);
    }
    fclose(a);
}

void muestra(FILE *a)
{
    datos r;
    a = fopen("DATOS.DAT", "r");
    rewind(a);
    printf("Se mostraran los datos de los rios\n");
    fread(&r, sizeof(r), 1, a);
    while (feof(a) == 0)
    {
        printf("Codigo de rio: %d\n", r.codigo_rio);
        printf("Codigo de mes: %d\n", r.codigo_mes);
        printf("Caudal del rio: %.2f litros\n", r.caudal);
        printf("=========================================\n");
        fread(&r, sizeof(r), 1, a);
    }
    fclose(a);
}
void busqueda(FILE *a)
{
    datos r;
    int mes;
    printf("Ingrese el mes a buscar:\n");
    scanf("%d", &mes);
    a = fopen("DATOS.DAT", "r");
    rewind(a);
    fread(&r, sizeof(r), 1, a);
    while (feof(a) == 0)
    {
        if (r.codigo_mes == mes)
        {
            printf("_______________________________________\n");
            printf("El codigo del rio es: %d\n", r.codigo_rio);
            printf("El caudal del rio es: %.2f\n", r.caudal);
            fread(&r, sizeof(r), 1, a);
        }
    }
    fclose(a);
}
int contador(FILE *ar)
{
    datos r;
    ar = fopen("DATOS.DAT", "r");
    rewind(ar);
    fread(&r, sizeof(r), 1, ar);
    int c=0;
    while (feof(ar)==0){
        if ((r.codigo_mes >= 7) && (r.codigo_mes <= 11))
        {
            c++;
            fread(&r, sizeof(r), 1, ar);
        }
        
    }
    fclose(ar);
    return(c);
}
void aaaaa (FILE *a, datos *arre, int cont){
    datos r;
    int i=0;
    a=fopen("DATOS.DAT","r");
    rewind(a);
    fread(&r, sizeof(r), 1, a);
    while ((feof(a)==0)&&(i<cont)){
        if((r.codigo_mes>6)&&(r.codigo_mes<12)){
            arre[i].caudal=r.caudal;
            arre[i].codigo_rio=r.codigo_rio;
            i++;
        }
        fread(&r, sizeof(r), 1, a);
    }
    fclose(a);
}
void muestra2(datos *arreglo, int cont){
    int i=0;
    for (i = 0; i < cont; i++)
    {
        printf("................................................ \n");
        printf("El caudal es: %.2f\n",arreglo[i].caudal);
        printf("El codigo de rios es: %d\n",arreglo[i].codigo_rio);

    }
}
int caudalmenor(datos *arreglo,int cont){
    static int cont1=0,i=0;
    if ((arreglo[i].caudal<3)&&(i<cont))
    {
        i++;
        cont1++;
        caudalmenor(arreglo,cont);
    }
    else
    {
        printf("Se dejo de contar\n");
        return(cont1);
    }
    
    
}


int main()
{
    int cont,cont1;
    datos *arreglo;
    FILE *archivo;
    carga(archivo);
    muestra(archivo);
    busqueda(archivo);
    cont=contador(archivo);
    arreglo=(datos *)malloc(sizeof(int)*cont);
    aaaaa(archivo,arreglo,cont);
    muestra2(arreglo,cont);
    cont1=caudalmenor(arreglo,cont);
    printf("Rios con caudal menor a 3 es: %d\n",cont1);
    free(arreglo);
}
