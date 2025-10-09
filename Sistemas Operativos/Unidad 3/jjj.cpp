#include <stdio.h>
#include <string.h>

// Estructura para representar una venta de seguro
struct VentaSeguro {
    int promotor;
    char tipoSeguro; // "A", "B" o "C"
    char nombre[50]; // Nombre del seguro
    float precio;
};

// Estructura para representar a un promotor
struct Promotor {
    int codigoSector; // Código de sector
};

int main() {
    struct VentaSeguro ventas[100];
    struct Promotor promotores[10];
    int opcion;
    int numVentas = 0;
    int numPromotores = 0;

    do {
        printf("Menu de opciones:\n");
        printf("1. Ingresar las ventas de seguros\n");
        printf("2. Ingresar un tipo de seguro y encontrar el sector con más ventas\n");
        printf("3. Encontrar el seguro más consumido en un sector\n");
        printf("4. Mostrar el importe total de ventas por tipo de seguro\n");
        printf("0. Salir\n");

        printf("Ingrese su opcion: ");
        scanf("%d", &opcion);

        switch (opcion) {
            case 1:
                printf("Ingrese el numero de promotor (1-10): ");
                int promotorNum;
                scanf("%d", &promotorNum);
                if (promotorNum < 1 || promotorNum > 10) {
                    printf("Numero de promotor invalido. Debe estar entre 1 y 10.\n");
                    break;
                }

                printf("Ingrese el tipo de seguro (A, B o C): ");
                char tipoSeguro;
                scanf(" %c", &tipoSeguro);

                if (tipoSeguro != 'A' && tipoSeguro != 'B' && tipoSeguro != 'C') {
                    printf("Tipo de seguro invalido. Debe ser A, B o C.\n");
                    break;
                }

                printf("Ingrese el nombre del seguro: ");
                char nombreSeguro[50];
                scanf(" %[^\n]", nombreSeguro);

                printf("Ingrese el precio del seguro: ");
                float precioSeguro;
                scanf("%f", &precioSeguro);

                // Almacenar la venta de seguro en el arreglo
                ventas[numVentas].promotor = promotorNum;
                ventas[numVentas].tipoSeguro = tipoSeguro;
                strcpy(ventas[numVentas].nombre, nombreSeguro);
                ventas[numVentas].precio = precioSeguro;
                numVentas++;
                break;

            case 2:
                printf("Ingrese el tipo de seguro para encontrar el sector con más ventas (A, B o C): ");
                char tipoBusqueda;
                scanf(" %c", &tipoBusqueda);

                if (tipoBusqueda != 'A' && tipoBusqueda != 'B' && tipoBusqueda != 'C') {
                    printf("Tipo de seguro invalido. Debe ser A, B o C.\n");
                    break;
                }

                int sectorCount[8] = {0}; // Un arreglo para contar las ventas en cada sector (índice 30 a 37)
                int maxSector = 30;
                int maxVentas = 0;

                for (int i = 0; i < numVentas; i++) {
                    if (ventas[i].tipoSeguro == tipoBusqueda) {
                        int sector = promotores[ventas[i].promotor - 1].codigoSector;
                        sectorCount[sector - 30]++;
                    }
                }

                for (int i = 0; i < 8; i++) {
                    if (sectorCount[i] > maxVentas) {
                        maxVentas = sectorCount[i];
                        maxSector = i + 30;
                    }
                }

                printf("El sector con más ventas de seguro tipo %c es el %d con %d promotores.\n", tipoBusqueda, maxSector, maxVentas);
                break;

            case 3:
                printf("Ingrese el numero de sector para encontrar el seguro más consumido (30-37): ");
                int sectorBusqueda;
                scanf("%d", &sectorBusqueda);

                if (sectorBusqueda < 30 || sectorBusqueda > 37) {
                    printf("Numero de sector invalido. Debe estar entre 30 y 37.\n");
                    break;
                }

                int seguroCount[3] = {0}; // Un arreglo para contar las ventas de cada tipo de seguro (A, B, C)
                char maxTipo = 'A';
                int maxVentasTipo = 0;

                for (int i = 0; i < numVentas; i++) {
                    int sector = promotores[ventas[i].promotor - 1].codigoSector;
                    if (sector == sectorBusqueda) {
                        char tipo = ventas[i].tipoSeguro;
                        if (tipo == 'A') {
                            seguroCount[0]++;
                        } else if (tipo == 'B') {
                            seguroCount[1]++;
                        } else if (tipo == 'C') {
                            seguroCount[2]++;
                        }
                    }
                }

                for (int i = 0; i < 3; i++) {
                    if (seguroCount[i] > maxVentasTipo) {
                        maxVentasTipo = seguroCount[i];
                        if (i == 0) {
                            maxTipo = 'A';
                        } else if (i == 1) {
                            maxTipo = 'B';
                        } else {
                            maxTipo = 'C';
                        }
                    }
                }

                printf("El seguro más consumido en el sector %d es el tipo %c con %d ventas.\n", sectorBusqueda, maxTipo, maxVentasTipo);
                break;

            case 4:
                // Calcular el importe total de ventas por tipo de seguro
                float totalVentasA = 0, totalVentasB = 0, totalVentasC = 0;

                for (int i = 0; i < numVentas; i++) {
                    char tipo = ventas[i].tipoSeguro;
                    if (tipo == 'A') {
                        totalVentasA += ventas[i].precio;
                    } else if (tipo == 'B') {
                        totalVentasB += ventas[i].precio;
                    } else if (tipo == 'C') {
                        totalVentasC += ventas[i].precio;
                    }
                }

                printf("Importe total de ventas por tipo de seguro:\n");
                printf("Tipo A: %.2f\n", totalVentasA);
                printf("Tipo B: %.2f\n", totalVentasB);
                printf("Tipo C: %.2f\n", totalVentasC);
                break;

            case 0:
                printf("Saliendo del programa.\n");
                break;

            default:
                printf("Opcion no valida. Intente nuevamente.\n");
                break;
        }
    } while (opcion != 0);

    return 0;
}
