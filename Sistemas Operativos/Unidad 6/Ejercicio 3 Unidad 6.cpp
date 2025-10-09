/*Ejercicio 3
Se registra la información de las operaciones realizadas por un cajero durante un fin de semana. De cada operación
se conoce: número de operación, importe y tipo de operación (1: cobro; 2: pago).
Utilizando funciones óptimas realice lo siguiente:
a) Genere una lista con la información de las operaciones.
b) Indique cuál es el/los número/s de mayor importe cobrado. (usar una función recursiva)
c) Con la información de la lista genere un archivo con los datos de los pagos realizados.
d) Eliminar la lista generada.
e) Indicar en el principal el importe promedio de los pagos realizados.
f) Eliminar del archivo los pagos menores a $500.
*/
#include <stdio.h>
#include <string.h>
#include <malloc.h>
struct operacion
{
    int nOp;
    float impOp;
    char tOp;
};

struct nodo
{
    operacion dato;
    struct nodo *sig;
};
typedef nodo *puntero;

void crear(puntero &lista)
{
    lista = NULL;
}

void carga(puntero &op)
{
    int i = 0;
    while (i == 0)
    {
        puntero aux = (puntero)malloc(sizeof(struct nodo));
        printf("Ingrese numero de operacion:\n");
        scanf("%d",&aux->dato.nOp);
        printf("Ingrese el importe de la operacion:\n");
        scanf("%f",&aux->dato.impOp);
        printf("Ingrese tipo de operacion (1-Cobro, 2-Pago)\n");
        fflush(stdin);
        aux->dato.tOp=getchar();
        fflush(stdin);
        aux->sig = op;
        op = aux;
        printf("Ingrese 0 para continuar la carga, 1 para finalizar\n");
        scanf("%d", &i);
    }
}

void mayorcobrado(puntero op)
{
    static float max = 0;
    if (op == NULL)
    {
        printf("El importe mayor es de: %.2f\n", max);
        return;
    }
    else
    {
        if (op->dato.impOp > max) 
        {
            max = op->dato.impOp;
        }
        op = op->sig;
        mayorcobrado(op);
    }
}
void archi(puntero op, FILE *archivo)
{
    archivo=fopen("lista.dat","w");
    operacion c;
    while (op!=NULL)
    {
        if (op->dato.tOp=='2')
        {
            c.impOp=op->dato.impOp;
            c.nOp=op->dato.nOp;
            fwrite(&c,sizeof(c),1,archivo);
        }
        op=op->sig;
    }
    fclose(archivo);
    
}
void mostrar(FILE *archivo)
{
    archivo=fopen("lista.dat","r");
    operacion c;
    rewind(archivo);
    fread(&c, sizeof(c), 1, archivo); // Se debe hacer una lectura anticipada
    printf("El archivo de pagos se visualiza de la siguiente manera:\n");
    while ((feof(archivo)) == 0)
    {   
        printf("==================\n");
        printf("Numero de operacion:%d\n",c.nOp);
        printf("Importe: %.2f\n",c.impOp);
        fread(&c,sizeof(c),1,archivo);
    }
    fclose(archivo);
}

void eliminar (puntero &op){
    puntero p;
    while (op!=NULL)
    {
        p=op;
        op=op->sig;
        free(p);
    }
    
}
float prom(FILE *archivo)
{
    archivo = fopen("lista.dat", "r");
    float x = 0, j;
    int y = 0;
    operacion c;
    rewind(archivo);
    fread(&c, sizeof(c), 1, archivo); // Se debe hacer una lectura anticipada
    while ((feof(archivo)) == 0)
    {
        x = x + c.impOp;
        y++;
        fread(&c, sizeof(c), 1, archivo);
    }
    j = x / y;
    fclose(archivo);
    return (j);
}
void elimarchi(FILE *archivo){
    FILE *archiaux;
    operacion c;
    archivo=fopen("lista.dat","r");
    archiaux=fopen("aux.dat","w");
  
    while ((fread(&c,sizeof(c),1,archivo)==1))
    {
        if (c.tOp == '2' && c.impOp >= 500.0) // Solo escribir pagos mayores o iguales a $500
        {
            fwrite(&c, sizeof(c), 1, archiaux);
        }
    }
    fclose(archivo);
    fclose(archiaux);

    remove("lista.dat");      // Eliminar el archivo original
    rename("aux.dat", "lista.dat"); // Renombrar el archivo temporal
}


int main()
{
    float a;
    puntero op;
    FILE *archivo;
    crear(op);
    carga(op);
    mayorcobrado(op);
    archi(op, archivo);
    mostrar(archivo);
    eliminar(op);
    a=prom(archivo);
    printf("El promedio de pagos es de %.2f\n",a);
    elimarchi(archivo);

}
