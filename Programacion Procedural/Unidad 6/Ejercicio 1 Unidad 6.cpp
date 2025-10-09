/*Ejercicio 1
Almacenar la información de los asistentes a unas jornadas de capacitación, de cada asistente se conoce su nombre y
edad.
Utilizando funciones óptimas realice lo siguiente:
a) Genere un archivo de acceso secuencial con la información de los asistentes a las jornadas.
b) Muestre los nombres de los asistentes mayores de 40 años.*/
#include <stdio.h>
#include <string.h>
#include <malloc.h>

struct datosAsis
{
    int dni;
    int edad;
    char nombre[50];
};

void grabar(FILE *archivo)
{
    datosAsis Asistente;
    int i = 0;
    while (i == 0)
    {
        fflush(stdin);
        printf("Ingrese el nombre del asistente\n");
        fflush(stdin);
        gets(Asistente.nombre);
        printf("Ingrese la edad del asistente:\n");
        scanf("%d", &Asistente.edad);
        fwrite(&Asistente, sizeof(Asistente), 1, archivo);
        printf("Para seguir la carga ingrese 0, de lo contrario 1\n");
        scanf("%d", &i);
    }
}

void buscar(FILE *archivo)
{
    datosAsis busca;
    rewind(archivo);
    fread(&busca, sizeof(busca), 1, archivo);
    while ((feof(archivo))==0)
    {
        if (busca.edad > 40)
        {
            printf("Asistente encontrado\nNombre:%s\nEdad:%d\n", busca.nombre, busca.edad);
        }
        fread(&busca, sizeof(busca), 1, archivo);
    }
}

void mostrar (FILE *archivo){
    datosAsis asis;
    rewind(archivo);
    fread(&asis,sizeof(asis),1,archivo);
    printf("Se mostraran los datos cargados en los archivos:\n");
    while (feof(archivo)==0)
    {
        printf("Nombre:%s\nEdad:%d\n",asis.nombre,asis.edad);
        printf("==================\n");
        fread(&asis,sizeof(asis),1,archivo);
    }
    
}

int main()
{
    FILE *archivo;
    if ((archivo = fopen("Maxi.dat", "w")) == NULL)
    {
        printf("hay error en la creacion de archivo\n");
    }
    else
    {
        grabar(archivo);
        fclose(archivo);
        fopen("Maxi.dat","r");
        buscar(archivo);
        fclose(archivo);
        fopen("Maxi.dat","r");
        mostrar(archivo);
        fclose(archivo);
    }
}