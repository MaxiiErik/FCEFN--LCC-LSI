#include <stdio.h>
#include <string.h>
#define N 5

typedef struct {
    int DNI;
    char AyN[100];
    float promCar;
} Alumno;

typedef struct {
    int DNI;
    char AyN[100];
    float promCar;
} Egresado;

void carga(Alumno AlumnO[N]) {
    int i;
    for (i = 0; i < N; i++) {
        printf("Ingrese el Apellido y nombre del Alumno: ");
        scanf("%s", AlumnO[i].AyN);
        printf("Ingrese el DNI del alumno: ");
        scanf("%d", &AlumnO[i].DNI);
        printf("Ingrese el promedio de carrera: ");
        scanf("%f", &AlumnO[i].promCar);
    }
}

int busquedabin(Alumno Alum[N], int DNI) {
    int inicio, medio, fin;
    inicio = 0;
    fin = N - 1;
    medio = (inicio + fin) / 2;
    while (inicio <= fin) {
        if (DNI == Alum[medio].DNI){
            return medio;
        }else if (DNI<Alum[medio].DNI){
            fin=medio-1;
        }else {inicio=medio+1;}
        medio=(inicio+fin)/2;
    }
    return -1;
}

void busquedaAlum(Alumno Alum[N], int p) {
    int i;
    for (i = 0; i < N; i++) {
        if (p == Alum[i].DNI) {
            printf("El Apellido y Nombre del alumno es: %s\n", Alum[i].AyN);
            printf("El DNI es: %d\n", Alum[i].DNI);
            printf("El promedio de carrera es: %.2f\n", Alum[i].promCar);
        }
    }
}

int busquedalineal(Alumno Alum[N], int DNI) {
    int i = 0;
    while (i < N && Alum[i].DNI != DNI) {
        i++;
    }
    return i;
}

void promedio(Alumno Alumno1[N], Egresado Alumno2[N]) {
    int i, cont = 0, j;
    for (i = 0; i < N; i++) {
        if (Alumno1[i].promCar >= 8) {
            Alumno2[cont].DNI = Alumno1[i].DNI;
            strcpy(Alumno2[cont].AyN, Alumno1[i].AyN);
            Alumno2[cont].promCar = Alumno1[i].promCar;
            cont++;
        }
    }
    printf("Los datos de los alumno con promedio mayor o igual a 8 son:\n");
    for (j = 0; j < cont; j++) {
        printf("Apellido y Nombre: %s\n", Alumno2[j].AyN);
        printf("DNI: %d\n", Alumno2[j].DNI);
        printf("Promedio: %.2f\n", Alumno2[j].promCar);
    }
}

int main() {
    Alumno AlumnO[N];
    Egresado Alumno[N];
    int p, l;
    carga(AlumnO);
    printf("Ingrese el DNI a buscar: ");
    scanf("%d", &p);
    p = busquedabin(AlumnO, p);
    if (p != -1) {
        printf("El elemento se encontro en el indice: %d\n", p);
        printf("Los datos del alumno son:\n");
        busquedaAlum(AlumnO, p);
    } else {
        printf("El elemento no se encuentra en el arreglo\n");
    }
    l = busquedalineal(AlumnO, p);
    printf("El elemento se encontro en el indice: %d\n", l);
    printf("Los datos del alumno son:\n");
    busquedaAlum(AlumnO, l);
    promedio(AlumnO, Alumno);
    return 0;
}
