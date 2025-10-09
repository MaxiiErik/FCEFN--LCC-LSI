/*Ejercicio 2
Realizar en Lenguaje C los siguientes programas:
Programa 1:
a) Generar un archivo alumnosPP.dat que contiene la siguiente información correspondiente a los alumnos que
cursan la materia Programación Procedural: Nombre, Número de Registro y Resultado de un parcial (‘A’: Aprobado –
‘R’: Reprobado). La información se ingresa ordenada por Número de Registro.
b) Codificar una función que permita mostrar la información de cada uno de los alumnos.
Programa 2:
a) Generar un archivo alumnosAL.dat que contiene la siguiente información correspondiente a los alumnos que
cursan la materia Algebra Lineal: Nombre, Número de Registro y Resultado de un parcial (‘A’: Aprobado – ‘R’:
Reprobado). El archivo debe estar ordenado por Número de Registro.
b) Codificar una función que permita mostrar la información de cada uno de los alumnos
Programa 3:
Codificar una función que permita mostrar Número de Registro y Nombre de alumnos que aprobaron ambas
materias*/
#include <stdio.h>
#include <string.h>
#include <malloc.h>
struct datos
{
    char Nombre[20];
    int registro;
    char nota;
};
void carga(FILE *archivo)
{
    datos alumno;
    printf("Ingrese el nombre del alumno, (FIN para finalizar)\n");
    gets(alumno.Nombre);
    while (strcmp((alumno.Nombre), "FIN"))
    {
        printf("Ingrese el numero de registro:\n");
        scanf("%d", &alumno.registro);
        printf("Ingrese la nota (A-R)\n");
        fflush(stdin);
        alumno.nota = getchar();
        fflush(stdin);
        fwrite(&alumno, sizeof(alumno), 1, archivo);
        printf("Ingrese el nombre del alumno, (FIN para finalizar)\n");
        gets(alumno.Nombre);
    }
}
void mostrar(FILE *archi)
{
    datos c;
    rewind(archi);
    fread(&c, sizeof(c), 1, archi); // Se debe hacer una lectura anticipada

    while ((feof(archi)) == 0)
    {

        printf("Nombre:%s\nRegistro: %d\nNota %c\n", c.Nombre, c.registro, c.nota);
        fread(&c, sizeof(c), 1, archi);
    }
}

void alumnosAprobados(FILE *archivoAL, FILE *archivoPP)
{
    datos alumnoAL, alumnoPP;
    // Leer el primer alumno de cada archivo
    fread(&alumnoAL, sizeof(alumnoAL), 1, archivoAL);
    fread(&alumnoPP, sizeof(alumnoPP), 1, archivoPP);

    // Mientras no se llegue al final de ninguno de los dos archivos
    printf("Alumnos que aprobaron ambas materias:\n");
    while (!feof(archivoAL) && !feof(archivoPP))
    {
        if (alumnoAL.registro == alumnoPP.registro)
        { // Valida que el registro sea el mismo en ambas materias
            if (alumnoAL.nota == 'A' && alumnoPP.nota == 'A')
            { // comprobar si el alumno ha aprobado ambas materias
                printf("Nombre: %s\nRegistro: %d\n",alumnoAL.Nombre,alumnoAL.registro);
            }
            fread(&alumnoAL, sizeof(alumnoAL), 1, archivoAL); // Leer el siguiente alumno de cada archivo
            fread(&alumnoPP, sizeof(alumnoPP), 1, archivoPP);
        }
        else if (alumnoAL.registro < alumnoPP.registro)
        {
            // Si el registro del alumno en archivoAL es menor,leer el siguiente alumno de archivoAL
            fread(&alumnoAL, sizeof(alumnoAL), 1, archivoAL);
        }
        else
        {
            // Si el registro del alumno en archivoPP es menor,leer el siguiente alumno de archivoPP
            fread(&alumnoPP, sizeof(alumnoPP), 1, archivoPP);
        }
    }
}

int main()
{
    FILE *archivoAL, *archivoPP;
    if ((archivoPP = fopen("alumnosPP.dat", "w")) == NULL)
    {
        printf("hay error en la creacion de archivo\n");
    }
    else
    {
        carga(archivoPP);
        fclose(archivoPP);
        fopen("alumnosPP.dat", "r");
        mostrar(archivoPP);
        fclose(archivoPP);
    }
    if ((archivoAL = fopen("alumnosAL.dat", "w")) == NULL)
    {
        printf("hay error en la creacion de archivo\n");
    }
    else
    {
        carga(archivoAL);
        fclose(archivoAL);
        fopen("alumnosAL.dat", "r");
        mostrar(archivoAL);
        fclose(archivoAL);
    }
    archivoPP = fopen("alumnosPP.dat", "r");
    archivoAL = fopen("alumnosAL.dat", "r");
    if (archivoPP == NULL || archivoAL == NULL)
    {
        printf("No se pudo abrir uno o ambos archivos\n");
    }
    else
    {
        alumnosAprobados(archivoAL, archivoPP);
    }
}
