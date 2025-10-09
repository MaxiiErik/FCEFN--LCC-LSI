/*Ejercicio 3 
Un laboratorio abastece a 30 farmacias de la provincia. Dicho laboratorio comercializa 80 medicamentos (1..80) de 
los que se debe registrar: Código de medicamento, nombre y precio unitario.
Se ingresan las ventas realizadas ordenada por farmacia. Por cada venta a una farmacia se ingresa: código de 
medicamento y cantidad de unidades, finalizando con código de medicamento igual a 0 (cero), como lo muestra el 
siguiente ejemplo:
                            Código Medicamento          Cant. Unidades
Farmacia 1                          23                         12
                                    32                         20
                                    41                          6
                                    0
Farmacia 2 
                                    43                          10
                                    25                          24
                                    0
Codificar un programa en C, que utilizando funciones permita:
1. Calcular y mostrar total de unidades vendidas de cada uno de los medicamentos.
2. Escribir el/los códigos/s del/los medicamento/s por el que se recaudó mayor importe.
3. Indicar la cantidad de unidades vendidas para un código de medicamento ingresado por teclado.
4. Dado el nombre de un medicamento indicar el importe total recaudado y la cantidad de unidades vendidas.
5. Indicar la cantidad de unidades vendida a cada farmacia y el importe total que pagó cada una.
*/

/*#include <stdio.h>
#include <stdlib.h>
#define N 80

struct datos
{
    int Cod;
    char Nombre[50];
    float precio;
    float importeTotal;
    int totalVendido;
};

struct ventas
{
    int codMed;
    int unidades;
};

void carga (datos medicamentos[N]){
    int numFar,i=0;
    printf ("Ingrese el numero de Farmacia: \n");
    scanf ("%d",&numFar);
    while (numFar!=0 & i<N){
        printf ("Ingrese  el codigo de medicamento: (1-80) \n");
        scanf ("%d", & medicamentos[i].Cod);
        printf ("Ingrese  el nombre de medicamento: (1-80) \n");
        scanf ("%s", & medicamentos[i].Nombre);
        printf ("Ingrese  el precio del medicamento: (1-80) \n");
        scanf ("%d", & medicamentos[i].precio);
        i++;
        printf ("Ingrese el numero de Farmacia: \n");
        scanf ("%d",&numFar);
    }
}

void venta (datos medicamentos){
    int numFar,i=0;
    printf ("Ingrese el numero de Farmacia en donde se realiza la venta: \n");
    scanf ("%d",&numFar);
    while (numFar!=0 & i<N){
        printf ("Ingrese  el codigo de medicamento: (1-80) \n");
        scanf ("%d", & medicamentos[i].Cod);
        printf ("Ingrese  el nombre de medicamento: (1-80) \n");
        scanf ("%s", & medicamentos[i].Nombre);
        printf ("Ingrese  el precio del medicamento: (1-80) \n");
        scanf ("%d", & medicamentos[i].precio);
        i++;
        printf ("Ingrese el numero de Farmacia: \n");
        scanf ("%d",&numFar);
    }
    
}

int main (){
    datos medicamentos[N];
    ventas venta;
    carga(medicamentos);
    venta (medicamentos);
}*/


#include <stdio.h>
#include <string.h>

#define FARMACIAS 30
#define MEDICAMENTOS 80

// Estructura para representar un medicamento
struct Medicamento {
    int codigo;
    char nombre[50];
    float precioUnitario;
};

// Estructura para representar una venta
struct Venta {
    int codigoMedicamento;
    int cantidadUnidades;
};

// Estructura para representar una farmacia
struct Farmacia {
    struct Venta ventas[MEDICAMENTOS]; // Máximo de ventas por farmacia
    int totalVentas; // Número total de ventas
};

// Función para calcular y mostrar el total de unidades vendidas de cada medicamento
void calcularTotalUnidadesVendidas(struct Medicamento medicamentos[], struct Farmacia farmacias[], int numFarmacias) {
    int totalUnidades[MEDICAMENTOS] = {0};

    // Recorre todas las farmacias y sus ventas
    for (int i = 0; i < numFarmacias; i++) {
        for (int j = 0; j < farmacias[i].totalVentas; j++) {
            int codigoMedicamento = farmacias[i].ventas[j].codigoMedicamento;
            int cantidadUnidades = farmacias[i].ventas[j].cantidadUnidades;
            totalUnidades[codigoMedicamento] += cantidadUnidades;
        }
    }

    // Imprime los totales de unidades vendidas
    printf("Total de unidades vendidas de cada medicamento:\n");
    for (int i = 1; i <= MEDICAMENTOS; i++) {
        printf("Medicamento %d: %d unidades\n", i, totalUnidades[i]);
    }
}

// Función para encontrar el medicamento con mayor importe recaudado
void encontrarMedicamentoMayorImporte(struct Medicamento medicamentos[], struct Farmacia farmacias[], int numFarmacias) {
    float importeMaximo = 0;
    int codigoMedicamentoMaximo = 0;

    // Recorre todas las farmacias y sus ventas
    for (int i = 0; i < numFarmacias; i++) {
        for (int j = 0; j < farmacias[i].totalVentas; j++) {
            int codigoMedicamento = farmacias[i].ventas[j].codigoMedicamento;
            int cantidadUnidades = farmacias[i].ventas[j].cantidadUnidades;
            float precioUnitario = medicamentos[codigoMedicamento].precioUnitario;
            float importeVenta = cantidadUnidades * precioUnitario;

            if (importeVenta > importeMaximo) {
                importeMaximo = importeVenta;
                codigoMedicamentoMaximo = codigoMedicamento;
            }
        }
    }

    // Imprime el código del medicamento con mayor importe
    printf("El medicamento con mayor importe recaudado es el %d con un importe de $%.2f\n", codigoMedicamentoMaximo, importeMaximo);
}

// Función para calcular el total de unidades vendidas para un medicamento específico
int calcularUnidadesVendidasPorCodigo(struct Medicamento medicamentos[], struct Farmacia farmacias[], int numFarmacias, int codigoMedicamentoBuscado) {
    int totalUnidades = 0;

    // Recorre todas las farmacias y sus ventas
    for (int i = 0; i < numFarmacias; i++) {
        for (int j = 0; j < farmacias[i].totalVentas; j++) {
            int codigoMedicamento = farmacias[i].ventas[j].codigoMedicamento;
            int cantidadUnidades = farmacias[i].ventas[j].cantidadUnidades;
            
            if (codigoMedicamento == codigoMedicamentoBuscado) {
                totalUnidades += cantidadUnidades;
            }
        }
    }

    return totalUnidades;
}

// Función para encontrar el medicamento por nombre y mostrar el importe total recaudado y la cantidad de unidades vendidas
void encontrarMedicamentoPorNombre(struct Medicamento medicamentos[], struct Farmacia farmacias[], int numFarmacias, char nombreBuscado[]) {
    float importeTotal = 0;
    int totalUnidades = 0;

    // Recorre todas las farmacias y sus ventas
    for (int i = 0; i < numFarmacias; i++) {
        for (int j = 0; j < farmacias[i].totalVentas; j++) {
            int codigoMedicamento = farmacias[i].ventas[j].codigoMedicamento;
            int cantidadUnidades = farmacias[i].ventas[j].cantidadUnidades;
            float precioUnitario = medicamentos[codigoMedicamento].precioUnitario;
            char nombreMedicamento[50];
            strcpy(nombreMedicamento, medicamentos[codigoMedicamento].nombre);

            if (strcmp(nombreMedicamento, nombreBuscado) == 0) {
                float importeVenta = cantidadUnidades * precioUnitario;
                importeTotal += importeVenta;
                totalUnidades += cantidadUnidades;
            }
        }
    }

    // Imprime el importe total recaudado y la cantidad de unidades vendidas
    printf("Medicamento: %s\n", nombreBuscado);
    printf("Importe total recaudado: $%.2f\n", importeTotal);
    printf("Cantidad de unidades vendidas: %d\n", totalUnidades);
}

// Función para calcular la cantidad de unidades vendidas a cada farmacia y el importe total que pagó cada una
void calcularUnidadesYImportePorFarmacia(struct Medicamento medicamentos[], struct Farmacia farmacias[], int numFarmacias) {
    for (int i = 0; i < numFarmacias; i++) {
        float importeTotalFarmacia = 0;
        int totalUnidadesFarmacia = 0;

        for (int j = 0; j < farmacias[i].totalVentas; j++) {
            int codigoMedicamento = farmacias[i].ventas[j].codigoMedicamento;
            int cantidadUnidades = farmacias[i].ventas[j].cantidadUnidades;
            float precioUnitario = medicamentos[codigoMedicamento].precioUnitario;
            float importeVenta = cantidadUnidades * precioUnitario;

            importeTotalFarmacia += importeVenta;
            totalUnidadesFarmacia += cantidadUnidades;
        }

        // Imprime la información por farmacia
        printf("Farmacia %d\n", i + 1);
        printf("Cantidad de unidades vendidas: %d\n", totalUnidadesFarmacia);
        printf("Importe total pagado: $%.2f\n", importeTotalFarmacia);
    }
}

int main() {
    struct Medicamento medicamentos[MEDICAMENTOS];
    struct Farmacia farmacias[FARMACIAS];

    // Inicializar farmacias y medicamentos
    for (int i = 0; i < FARMACIAS; i++) {
        farmacias[i].totalVentas = 0;
    }

    for (int i = 1; i <= MEDICAMENTOS; i++) {
        medicamentos[i].codigo = i;
        sprintf(medicamentos[i].nombre, "Medicamento %d", i);
        medicamentos[i].precioUnitario = 10.0 * i;
    }

    int numFarmacia = 0;

    // Ingresar las ventas por farmacia
    while (numFarmacia < FARMACIAS) {
        int codigoMedicamento;
        int cantidadUnidades;

        printf("Farmacia %d\n", numFarmacia + 1);

        while (1) {
            printf("Código Medicamento (0 para finalizar): ");
            scanf("%d", &codigoMedicamento);

            if (codigoMedicamento == 0) {
                break;
            }

            printf("Cantidad Unidades: ");
            scanf("%d", &cantidadUnidades);

            // Guardar la venta en la farmacia actual
            farmacias[numFarmacia].ventas[farmacias[numFarmacia].totalVentas].codigoMedicamento = codigoMedicamento;
            farmacias[numFarmacia].ventas[farmacias[numFarmacia].totalVentas].cantidadUnidades = cantidadUnidades;
            farmacias[numFarmacia].totalVentas++;
        }

        numFarmacia++;
    }

    // Calcular y mostrar el total de unidades vendidas de cada medicamento
    calcularTotalUnidadesVendidas(medicamentos, farmacias, FARMACIAS);

    // Encontrar el medicamento con mayor importe recaudado
    encontrarMedicamentoMayorImporte(medicamentos, farmacias, FARMACIAS);

    // Solicitar código de medicamento e indicar la cantidad de unidades vendidas
    int codigoBuscado;
    printf("Ingrese el código de medicamento a buscar: ");
    scanf("%d", &codigoBuscado);
    int totalUnidadesBuscado = calcularUnidadesVendidasPorCodigo(medicamentos, farmacias, FARMACIAS, codigoBuscado);
    printf("Cantidad de unidades vendidas para el medicamento %d: %d\n", codigoBuscado, totalUnidadesBuscado);

    // Solicitar nombre de medicamento e indicar el importe total recaudado y la cantidad de unidades vendidas
    char nombreBuscado[50];
    printf("Ingrese el nombre del medicamento a buscar: ");
    scanf("%s", nombreBuscado);
    encontrarMedicamentoPorNombre(medicamentos, farmacias, FARMACIAS, nombreBuscado);

    // Calcular y mostrar la cantidad de unidades vendida a cada farmacia y el importe total que pagó cada una
    calcularUnidadesYImportePorFarmacia(medicamentos, farmacias, FARMACIAS);

    return 0;
}