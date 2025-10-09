//Ejercicio 9
//Para realizar una recarga virtual de una determinada empresa de telefonía celular, se ingresan por
//teclado los datos correspondientes al número de celular y el importe de la recarga. Considerar que si el 
//importe de la recarga es:
//? mayor o igual a $200 y menor que $700, el importe acreditado se incrementará en un 20%
//? igual o superior a $700 y menor que $900, el incremento es del 50% 
//? si la recarga supera los $900 el incremento será del 100%
//Realizar un algoritmo que utilizando subprogramas muestre el número de celular y el importe total 
//acreditado de la recarga.
#include <stdio.h>
void MUESTRA (int num,float importe){
	printf ("El importe a cargar para el numero %d es de $%2.f", num,importe); 
}
int main (){
	int num_celu;//Al colocar INT tiene un numero de caracteres a recnocer, es decir si coloco 05048210, lo reconoce, pero si es 26400027451 no.
	float importeCar;
	importeCar=0;
	num_celu=0;
	printf ("ingrese su numero de celular: \n");
	scanf ("%d", &num_celu);
	printf ("ingrese el importe a cargar: \n");
	scanf ("%f", &importeCar);
	if ((importeCar>=200) && (importeCar<700)){
		importeCar=(importeCar+(importeCar*0.2));
	}
	if ((importeCar>=700) && (importeCar<900)){
		importeCar=(importeCar+(importeCar*0.5));
	}
	if (importeCar>900){
		importeCar=(importeCar+(importeCar*1));
	}
	MUESTRA(num_celu,importeCar);
}

