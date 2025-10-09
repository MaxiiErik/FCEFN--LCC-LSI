#include <stdio.h>
//Una farmacia procesa la información de 30 facturas emitidas en un día. De cada factura se ingresa:
//el número de factura y el importe total de la misma.
//Diseñe un algoritmo que usando subprogramas permita mostrar el número de cada factura cuyo 
//importe se encuentre entre los dos valores ingresados previamente por teclado por teclado

//Subprgrama Entre//
void pinga(float ximp, float xmin, float xmax,int numf){
	if ((ximp>xmin) && (ximp<xmax)){
		printf ("la factura numero: %d \nSe encuentra entre los valores maximos y minimos declarados",numf);
	}
	else printf ("la factura numero: %d no se encuentra entre los valores declarados", numf);
}
//ALGORITMO PRINCIPAL//
int main () {
	int numero_fact;
	float importe_factura, valmax, valmin;
	printf ("ingrese el numero de factura: \n");
	scanf ("%d", &numero_fact);
	printf ("ingrese el importe de su factura: \n");
	scanf ("%f", &importe_factura);
	printf ("ingrese el valor maximo \n");
	scanf ("%f", &valmax);
	printf ("ingrese valor minimo \n");
	scanf ("%f", &valmin);
	pinga(importe_factura,valmin,valmax,numero_fact);
	}
