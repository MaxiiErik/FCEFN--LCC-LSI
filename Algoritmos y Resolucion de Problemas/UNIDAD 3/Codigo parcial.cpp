#include <stdio.h>
float alpromedio (int edadtotal, int totalclientes){
    float promedio;
    promedio=(edadtotal/totalclientes);
    return (promedio);
}

int main(){
    int DNI, edad, band, contador, aux, max,DNImayor,edadtotal,totalclientes;
    float importe;
    band=17;
    contador=0;
    max=0;
    edadtotal=0;
    totalclientes=0;
    aux=0;
    while (aux=0){
        printf ("Ingrese el DNI del cliente \n");
        scanf ("%d", & DNI);
        printf ("Ingrese la edad del cliente \n");
        scanf ("%d", &edad);
        printf ("Ingrese el importe pagado por el cliente\n");
        scanf ("%f", &importe);
        if (edad>17) && (importe<10000){
            contador=(contador++);
        }
        if (edad>max){
            max=edad;
            DNImayor=DNI;
        }
        edadtotal=(edadtotal+edad);
        totalclientes=(totalclientes++);
        printf("Ingrese 0 para continuar o 1 para concluir \n");
        scanf ("%d", &aux);
    }
printf ("Los clientes mayores a 17 años que pagaron menos de $10.000 son: %d \n"),contador;
print ("La edad promedio de los clientes es de: %f años \n"), alpromedio(edadtotal,totalclientes);
print ("El DNI del cliente con mayor edad es: %d \n"),DNImayor;
}