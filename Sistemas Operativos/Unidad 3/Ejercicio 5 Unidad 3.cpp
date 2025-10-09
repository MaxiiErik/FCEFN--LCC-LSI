/*Ejercicio 5
En la Facultad se realiza un congreso para el cual se destinan 6 salas de conferencias y cada una representa un área
temática. En cada sala se dictarán 4 conferencias en distintos turnos. Para procesar la información, en un primer
momento y por única vez se ingresa el nombre de cada una de las 6 áreas temáticas que se tratarán en el congreso y
el cupo de personas para la sala donde se dictará la misma. Por cada interesado se ingresa su nombre, nombre del
área temática, y número correspondiente a la conferencia a la que quiere asistir. La inscripción se realiza previa
verificación del cupo de la sala. A partir de la información ingresada generar una tabla que permita responder los
siguientes ítems:
1. Decir para cada área temática qué conferencia tuvo menos asistentes y cuál la mayor
2. cantidad (Suponer el mayor y el menor como valores únicos).
3. Indicar el nombre del área temática con menos inscriptos.
4. Dado un nombre de área temática decir cuál fue el promedio de inscriptos.
5. Indicar la/s áreas temáticas que en algún turno tuvieron la sala completa, si las hubiera.
*/

//Por IA, luego hay que realizarlo.
 
#include <stdio.h>
#include <string.h>

#define SALAS 6
#define CONFERENCIAS_POR_SALA 4
#define MAX_NOMBRE 50

struct AreaTematica {
    char nombre[MAX_NOMBRE];
    int cupo;
    int asistentes[CONFERENCIAS_POR_SALA];
};

struct AreaTematica conferencias[SALAS];

// Función para inicializar las áreas temáticas
void inicializarAreasTematicas() {
    for (int i = 0; i < SALAS; i++) {
        printf("Ingrese el nombre del área temática #%d: ", i + 1);
        scanf("%s", conferencias[i].nombre);

        printf("Ingrese el cupo para el área temática #%d: ", i + 1);
        scanf("%d", &conferencias[i].cupo);

        // Inicializamos el arreglo de asistentes a 0 para cada conferencia en la sala
        for (int j = 0; j < CONFERENCIAS_POR_SALA; j++) {
            conferencias[i].asistentes[j] = 0;
        }
    }
}

// Función para realizar las inscripciones
void realizarInscripciones() {
    int numInscritos;
    printf("Ingrese la cantidad de interesados: ");
    scanf("%d", &numInscritos);

    for (int i = 0; i < numInscritos; i++) {
        char nombre[MAX_NOMBRE];
        char area[MAX_NOMBRE];
        int conferencia;

        printf("Nombre del interesado #%d: ", i + 1);
        scanf("%s", nombre);

        printf("Nombre del área temática: ");
        scanf("%s", area);

        printf("Número de conferencia a la que quiere asistir: ");
        scanf("%d", &conferencia);

        // Buscamos el área temática correspondiente
        int sala = -1;
        for (int j = 0; j < SALAS; j++) {
            if (strcmp(area, conferencias[j].nombre) == 0) {
                sala = j;
                break;
            }
        }

        // Verificamos si hay cupo en la sala y conferencia seleccionada
        if (sala != -1 && conferencia >= 1 && conferencia <= CONFERENCIAS_POR_SALA) {
            if (conferencias[sala].asistentes[conferencia - 1] < conferencias[sala].cupo) {
                conferencias[sala].asistentes[conferencia - 1]++;
                printf("Inscripción exitosa para %s en la sala %s, conferencia %d\n", nombre, area, conferencia);
            } else {
                printf("Lo sentimos, no hay cupo disponible en la sala %s, conferencia %d\n", area, conferencia);
            }
        } else {
            printf("Error en los datos ingresados para el interesado #%d\n", i + 1);
        }
    }
}

// Función para encontrar la conferencia con menos asistentes en cada área temática
void conferenciaMenosAsistentes() {
    printf("Conferencias con menos asistentes en cada área temática:\n");
    for (int i = 0; i < SALAS; i++) {
        int minAsistentes = conferencias[i].asistentes[0];
        int conferenciaMin = 1;

        for (int j = 1; j < CONFERENCIAS_POR_SALA; j++) {
            if (conferencias[i].asistentes[j] < minAsistentes) {
                minAsistentes = conferencias[i].asistentes[j];
                conferenciaMin = j + 1;
            }
        }

        printf("Área temática %s: Conferencia %d con %d asistentes\n", conferencias[i].nombre, conferenciaMin, minAsistentes);
    }
}

// Función para encontrar la conferencia con más asistentes en cada área temática
void conferenciaMasAsistentes() {
    printf("Conferencias con más asistentes en cada área temática:\n");
    for (int i = 0; i < SALAS; i++) {
        int maxAsistentes = conferencias[i].asistentes[0];
        int conferenciaMax = 1;

        for (int j = 1; j < CONFERENCIAS_POR_SALA; j++) {
            if (conferencias[i].asistentes[j] > maxAsistentes) {
                maxAsistentes = conferencias[i].asistentes[j];
                conferenciaMax = j + 1;
            }
        }

        printf("Área temática %s: Conferencia %d con %d asistentes\n", conferencias[i].nombre, conferenciaMax, maxAsistentes);
    }
}

// Función para encontrar el área temática con menos inscriptos
void areaTematicaMenosInscriptos() {
    int minInscriptos = conferencias[0].asistentes[0];
    char areaMin[MAX_NOMBRE];

    for (int i = 0; i < SALAS; i++) {
        for (int j = 0; j < CONFERENCIAS_POR_SALA; j++) {
            if (conferencias[i].asistentes[j] < minInscriptos) {
                minInscriptos = conferencias[i].asistentes[j];
                strcpy(areaMin, conferencias[i].nombre);
            }
        }
    }

    printf("El área temática con menos inscriptos es %s con %d inscriptos en una conferencia\n", areaMin, minInscriptos);
}

// Función para calcular el promedio de inscriptos en un área temática
void promedioInscriptosPorArea() {
    char areaBuscada[MAX_NOMBRE];
    printf("Ingrese el nombre del área temática para calcular el promedio de inscriptos: ");
    scanf("%s", areaBuscada);

    int totalInscriptos = 0;
    int totalConferencias = 0;

    for (int i = 0; i < SALAS; i++) {
        if (strcmp(areaBuscada, conferencias[i].nombre) == 0) {
            for (int j = 0; j < CONFERENCIAS_POR_SALA; j++) {
                totalInscriptos += conferencias[i].asistentes[j];
                totalConferencias++;
            }
        }
    }

    if (totalConferencias > 0) {
        float promedio = (float)totalInscriptos / totalConferencias;
        printf("El promedio de inscriptos en el área temática %s es %.2f\n", areaBuscada, promedio);
    } else {
        printf("No se encontró el área temática especificada.\n");
    }
}

// Función para verificar si alguna sala tuvo la sala completa en algún turno
void salaCompletaEnTurno() {
    printf("Áreas temáticas con sala completa en algún turno:\n");

    for (int i = 0; i < SALAS; i++) {
        for (int j = 0; j < CONFERENCIAS_POR_SALA; j++) {
            if (conferencias[i].asistentes[j] == conferencias[i].cupo) {
                printf("%s tuvo sala completa en la conferencia %d\n", conferencias[i].nombre, j + 1);
                break;
            }
        }
    }
}

int main() {
    inicializarAreasTematicas();
    realizarInscripciones();
    conferenciaMenosAsistentes();
    conferenciaMasAsistentes();
    areaTematicaMenosInscriptos();
    promedioInscriptosPorArea();
    salaCompletaEnTurno();

    return 0;
}
