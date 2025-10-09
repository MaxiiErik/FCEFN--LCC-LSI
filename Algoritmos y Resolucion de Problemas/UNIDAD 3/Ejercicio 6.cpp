//Ejercicio 6
//Un restaurante de comida vegetariana ofrece en su menú hamburguesas simples, dobles y triples, las 
//cuales tienen un costo de $400, $500 y $700 respectivamente. La empresa acepta efectivo y tarjeta de 
//crédito, este último tipo de pago tiene un recargo de 5 % sobre la compra. Suponiendo que un cliente 
//compra solo un tipo de hamburguesa, realice un algoritmo para determinar cuánto debe pagar una
//persona por N cantidad de hamburguesas. En el caso de tarjeta de crédito muestre por pantalla el gasto 
//total con y sin recargo.
#include <stdio.h>
int main(){
	int cant_hamb;
	char tipo_hamb, tipo_pago;
	float precio_hamb, precioxcredito, preciototal;
	printf ("¿Que tipo de hamburguesa a va querer hoy?, Elija entre ´simple´, ´dobles´, ´triples´");
	scanf ("%c", &cant_hamb);
	printf ("Ingrese la cantidad de hamburguesas: ");
	scanf ("%d", &cant_hamb);
	printf ("ingrese tipo de medio de pago, ´efectivo´ o ´credito´: ");
	scanf ("%c", &tipo_pago);
	if (tipo_hamb==simple){
		precio_hamb==400;
	}
	else if (tipo_hamb==dobles){
		precio_hamb==500
	}
	else (tipo_hamb==triples){
		precio_hamb==700
	}
	preciototal=(cant_hamb*precio_hamb);
	precioxcredito=(preciototal*1.05);
	if (tipo_pago==efectivo){
		print ("El pago total en efectivo es: $%f", preciototal);
	}
	else (tipo_pago==credito){
		print ("El pago total con credito es de: $%f", precioxcredito);
	}

}
