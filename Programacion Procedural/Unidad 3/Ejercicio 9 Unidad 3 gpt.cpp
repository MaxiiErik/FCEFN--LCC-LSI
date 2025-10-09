/*Ejercicio 9
Una empresa de seguros procesa la información de las ventas que han realizado sus 10 promotores. De cada uno de
los 10 promotores se conoce el código de sector donde trabaja (número entre 30 y 37) codificado: 30: Moto - 31:
Auto - 32: Camioneta - 33: Camión - 34: Ómnibus de Corta distancia - 35: Ómnibus de larga distancia - 36: Combis de
pasajeros - 37: taxis.
De cada seguro (son 3 tipos de seguros distintos) se conoce el tipo (una letra entre “A” y
“C”), el nombre y su precio. Los tipos de seguro se codifican: “A”: Seguro contra terceros, “B”: Seguro de Incendio y
“C”: Seguro Total.
Nota: Leer la información que se pide, y de acuerdo a eso, ¿Qué estructura es la más adecuada para el
almacenamiento de los datos?
Se pide realizar un programa que permita (utilizando Menú de opciones):
1. Ingresar las ventas de seguros realizadas. Por cada venta se ingresa número de promotor (de 1...10) y tipo de
seguro(“A”…“C”). Las ventas no traen ningún orden específico y termina el ingreso con número de promotor
igual a 0.
2. Ingresar un tipo de seguro e indicar en qué sector se lo vende más y cuantos promotores
3. tiene ese sector.
4. Dado un número de sector, indicar cuál es el seguro que más se consume.
5. Indicar para cada tipo de seguro, el nombre y el importe total de venta.
*/

#include <stdio.h>
#include <string.h>

// Constantes para los códigos de sector
const int NUM_SECTORES = 8;
const int CODIGOS_SECTOR[NUM_SECTORES] = {30, 31, 32, 33, 34, 35, 36, 37};

// Constantes para los tipos de seguro
const int NUM_SEGUROS = 3;
const char TIPOS_SEGURO[NUM_SEGUROS] = {'A', 'B', 'C'};
const char NOMBRES_SEGURO[NUM_SEGUROS][30] = {
    "Seguro contra terceros", "Seguro de Incendio", "Seguro Total"
};
const double PRECIOS_SEGURO[NUM_SEGUROS] = {100.0, 150.0, 200.0};

// Función para ingresar las ventas de seguros
void ingresarVentas(int ventas[][NUM_SEGUROS], int numPromotores) {
    int promotor, tipoSeguro;
    
    printf("Ingrese las ventas de seguros (promotor y tipo de seguro) o 0 para terminar:\n");
    
    while (1) {
        printf("Promotor (1...%d): ", numPromotores);
        scanf("%d", &promotor);
        
        if (promotor == 0) {
            break;
        }
        
        printf("Tipo de seguro (A, B, C): ");
        char tipo[2];
        scanf("%s", tipo);
        tipoSeguro = tipo[0];
        
        if (promotor >= 1 && promotor <= numPromotores && (tipoSeguro == 'A' || tipoSeguro == 'B' || tipoSeguro == 'C')) {
            ventas[promotor - 1][tipoSeguro - 'A']++;
        } else {
            printf("Entrada inválida. Intente nuevamente.\n");
        }
    }
}

// Función para encontrar el sector que más vende un tipo de seguro
void encontrarSectorMasVendido(int ventas[][NUM_SEGUROS], int numPromotores) {
    char tipoSeguro;
    
    printf("Ingrese un tipo de seguro (A, B, C): ");
    char tipo[2];
    scanf("%s", tipo);
    tipoSeguro = tipo[0];
    
    int tipoSeguroIndex = tipoSeguro - 'A';
    
    if (tipoSeguroIndex >= 0 && tipoSeguroIndex < NUM_SEGUROS) {
        int maxVentas = 0;
        int sectorMasVendido = -1;
        
        for (int i = 0; i < NUM_SECTORES; i++) {
            int ventasSector = 0;
            for (int j = 0; j < numPromotores; j++) {
                ventasSector += ventas[j][tipoSeguroIndex];
            }
            
            if (ventasSector > maxVentas) {
                maxVentas = ventasSector;
                sectorMasVendido = i;
            }
        }
        
        printf("El sector que más vende el seguro %c es el código %d.\n", tipoSeguro, CODIGOS_SECTOR[sectorMasVendido]);
    } else {
        printf("Tipo de seguro inválido.\n");
    }
}

// Función para encontrar el seguro más consumido en un sector dado
void encontrarSeguroMasConsumido(int ventas[][NUM_SEGUROS], int numPromotores) {
    int codigoSector;
    
    printf("Ingrese un código de sector (30...37): ");
    scanf("%d", &codigoSector);
    
    int sectorIndex = -1;
    for (int i = 0; i < NUM_SECTORES; i++) {
        if (codigoSector == CODIGOS_SECTOR[i]) {
            sectorIndex = i;
            break;
        }
    }
    
    if (sectorIndex != -1) {
        int maxVentas = 0;
        char tipoSeguroMasConsumido = ' ';
        
        for (int i = 0; i < NUM_SEGUROS; i++) {
            int ventasSeguro = 0;
            for (int j = 0; j < numPromotores; j++) {
                ventasSeguro += ventas[j][i];
            }
            
            if (ventasSeguro > maxVentas) {
                maxVentas = ventasSeguro;
                tipoSeguroMasConsumido = TIPOS_SEGURO[i];
            }
        }
        
        printf("El seguro más consumido en el sector %d es el tipo %c.\n", codigoSector, tipoSeguroMasConsumido);
    } else {
        printf("Código de sector inválido.\n");
    }
}

// Función para calcular el importe total de venta por tipo de seguro
void calcularImporteTotalVenta(int ventas[][NUM_SEGUROS]) {
    double importes[NUM_SEGUROS] = {0.0};
    
    for (int i = 0; i < NUM_SEGUROS; i++) {
        for (int j = 0; j < NUM_SEGUROS; j++) {
            importes[i] += ventas[j][i] * PRECIOS_SEGURO[j];
        }
    }
    
    for (int i = 0; i < NUM_SEGUROS; i++) {
        printf("Tipo de seguro: %c, Importe total de venta: %.2lf\n", TIPOS_SEGURO[i], importes[i]);
    }
}

int main() {
    const int NUM_PROMOTORES = 10;
    int ventas[NUM_PROMOTORES][NUM_SEGUROS] = {0};
    
    int opcion;
    
    do {
        printf("\nMenú de opciones:\n");
        printf("1. Ingresar ventas de seguros\n");
        printf("2. Encontrar sector que más vende un tipo de seguro\n");
        printf("3. Encontrar seguro más consumido en un sector\n");
        printf("4. Calcular importe total de venta por tipo de seguro\n");
        printf("5. Salir\n");
        printf("Ingrese su opción: ");
        scanf("%d", &opcion);
        
        switch (opcion) {
            case 1:
                ingresarVentas(ventas, NUM_PROMOTORES);
                break;
            case 2:
                encontrarSectorMasVendido(ventas, NUM_PROMOTORES);
                break;
            case 3:
                encontrarSeguroMasConsumido(ventas, NUM_PROMOTORES);
                break;
            case 4:
                calcularImporteTotalVenta(ventas);
                break;
            case 5:
                printf("Saliendo del programa. Gracias por usarlo.\n");
                break;
            default:
                printf("Opción no válida. Intente nuevamente.\n");
                break;
        }
    } while (opcion != 5);
    
    return 0;
}
