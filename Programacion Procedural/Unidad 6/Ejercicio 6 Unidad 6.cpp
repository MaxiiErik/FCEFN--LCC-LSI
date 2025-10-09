/*Ejercicio 6
La UNSJ tiene almacenada en el archivo “CarreUni.Dat” información de todas las carreras y de los alumnos que se
inscribieron en los últimos 10 ciclos lectivos. Por cada carrera se ingresa: código de carrera , nombre de la carrera,
cantidad de años de cursado (3 ... 6) y un arreglo con los 4 totales de inscriptos correspondientes a los ciclos lectivos
2018 a 2021. El archivo está ordenado en forma secuencial por código de carrera a partir de 1.
Construir un programa que a través del uso adecuado de funciones y un manejo eficiente de archivos permita:
a) Ingresar un código de carrera e indicar: nombre de la carrera y ciclo lectivo con mayor cantidad de inscriptos.
b) Modificar la cantidad de algún/os de los 4 totales de inscriptos correspondientes a los ciclos lectivos 2018 a 2021
para un código de carrera ingresado por teclado.
c) Para el ciclo lectivo 2020 indicar en qué carrera/s se registró la mayor cantidad de inscriptos.
d) Por cada facultad, mostrar un listado con el nombre de cada carrera, cantidad de años de cursado y total de
inscriptos (suma de todos los ciclos lectivos). El listado debe estar ordenado ascendentemente por el total de
inscriptos.*/

#include <stdio.h>
#include <string.h>
#include <malloc.h>

struct carrera
{
    int cod;
    char nombrecar[50];
    int cantAnio;
    int inscriptosxano[4];
};

void carga(FILE *xarchi)
{
    carrera p;
    fpos_t x;
    int cod;
    printf("Ingrese nombre de la carrera (finaliza con FIN)\n");
    fflush(stdin);
    gets(p.nombrecar);
    while (strcmp((p.nombrecar), "FIN"))
    {
        fseek(xarchi, 0, SEEK_END);
        fgetpos(xarchi, &x);
        cod = (int)(x / sizeof(carrera)) + 1;
        printf("El codigo de la carrera es: %d\n", cod);
        p.cod = cod;
        printf("Ingrese la cantidad de anios de la carrera: \n");
        scanf("%d", &p.cantAnio);
        for (int i = 0; i < 4; i++)
        {
            printf("Ingrese la cantidad de inscriptos en el anio: %d \n", i + 2018);
            scanf("%d", &p.inscriptosxano[i]);
        }
        fwrite(&p, sizeof(p), 1, xarchi);
        printf("Ingrese el nombre de la carrera (termina con FIN): \n");
        fflush(stdin);
        gets(p.nombrecar);
    }
}

void incisoa(FILE *xarchi)
{ // a) Ingresar un código de carrera e indicar: nombre de la carrera y ciclo lectivo con mayor cantidad de inscriptos.
    int cod;
    int max = 0;
    int i;
    int ciclo = 2018;
    printf("Ingrese el codigo de la carrera\n");
    scanf("%d", &cod);
    carrera p;
    rewind(xarchi);
    fseek(xarchi, (cod - 1) * sizeof(p), SEEK_SET);
    fread(&p, sizeof(p), 1, xarchi);
    printf("Codigo de la carrera: %d\n", p.cod);
    printf("Nombre de la carrera: ");
    puts(p.nombrecar);
    for (i = 0; i < 4; i++)
    {
        if (p.inscriptosxano[i] > max)
        {
            max = p.inscriptosxano[i];
            ciclo = 2018 + i;
        }
    }
    printf("El ciclo lectivo con mayor cantidad de inscriptos fue %d con: %d inscriptos.\n", ciclo, max);
}

void incisob(FILE *xarchi)
{ // b) Modificar la cantidad de algún/os de los 4 totales de inscriptos correspondientes a los ciclos lectivos 2018 a 2021 para un código de carrera ingresado por teclado.
    carrera p;
    int a, num, cod;
    printf("Ingrese el codigo de la carrera:\n");
    scanf("%d", &cod);
    fseek(xarchi, (cod - 1) * sizeof(carrera), SEEK_SET);
    fread(&p, sizeof(p), 1, xarchi);
    printf("Ingrese anio a modificar sus inscriptos\n");
    scanf("%d", &a);
    while (a != 0)
    {
        switch (a)
        {
        case 2018:
            printf("Ingrese la cantidad de alumnos a cambiar:\n");
            scanf("%d", &num);
            p.inscriptosxano[0] = num;
            break;

        case 2019:
            printf("Ingrese la cantidad de alumnos a cambiar:\n");
            scanf("%d", &num);
            p.inscriptosxano[1] = num;
            break;

        case 2020:
            printf("Ingrese la cantidad de alumnos a cambiar:\n");
            scanf("%d", &num);
            p.inscriptosxano[2] = num;
            break;

        case 2021:
            printf("Ingrese la cantidad de alumnos a cambiar:\n");
            scanf("%d", &num);
            p.inscriptosxano[3] = num;
            break;
        default:
            printf("INGRESO MAL EL ANIO INTENTE NUEVAMENTE\n");
            break;
        }

        fseek(xarchi, (cod - 1) * sizeof(carrera), SEEK_SET);
        fwrite(&p, sizeof(p), 1, xarchi);
        printf("Ingrese anio a modificar sus inscriptos, (0 para finalizar):\n");
        scanf("%d", &a);
    }
}
void incisoc(FILE *xarchi)
{
    // c) Para el ciclo lectivo 2020 indicar en qué carrera/s se registró la mayor cantidad de inscriptos.
    carrera p;
    int max = 0;
    char nombre[50];

    rewind(xarchi);

    while (fread(&p, sizeof(p), 1, xarchi) == 1) // Leer datos de todas las carreras
    {
        if (p.inscriptosxano[2] > max) // Comparar con el ciclo lectivo 2020
        {
            max = p.inscriptosxano[2];
            strcpy(nombre, p.nombrecar);
        }
    }

    printf("En el ciclo lectivo 2020, la carrera con mas inscriptos es: %s con %d inscriptos.\n", nombre, max);
}
void incisod(FILE *X){
    //d) Por cada facultad, mostrar un listado con el nombre de cada carrera, cantidad de años de cursado y total de inscriptos (suma de todos los ciclos lectivos). El listado debe estar ordenado ascendentemente por el total deinscriptos.*/

}
int main()
{
    FILE *archivo;
    archivo = fopen("CarreUni.dat", "wb+");
    carga(archivo);
    fclose(archivo);
    archivo = fopen("CarreUni.dat", "r");
    incisoa(archivo);
    fclose(archivo);
    archivo = fopen("CarreUni.dat", "w");
    incisob(archivo);
    fclose(archivo);
    archivo = fopen("CarreUni.dat", "r");
    incisoc(archivo);
    fclose(archivo);
    archivo = fopen("CarreUni.dat", "r");
    incisod(archivo);
}

// electronica
// cod 1
// 2018: 20,23,30,15
// electromecanica
// cod 2
// 2018: 24,30,29,12