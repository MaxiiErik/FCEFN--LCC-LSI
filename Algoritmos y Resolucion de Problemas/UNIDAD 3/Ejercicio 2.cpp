//Realizar un algoritmo con subprogramas que determine si alcanzan los bancos existentes en un curso,;
//de no ser así, informar cuantos bancos es necesario agregar.
//Se cuenta con la cantidad de bancos del curso y la cantidad de alumnos inscriptos para ese curso.
#include <stdio.h>
void cantidadBancos (int cantB, int cantA){
	if (cantB<=cantA){
		printf ("la cantidad de bancos no es suficiente para todos los alumnos");
		}
	else {
		printf ("la cantidad de bancos es suficiente para todo el curso");
	}
}
int main (){
	int cant_bancos, cant_alumnos;
	printf ("Ingrese la cantidad de bancos del curso: ");
	scanf ("%d", &cant_bancos);
	printf ("Ingrese la cantidad de alumnos del curso: ");
	scanf ("%d", &cant_alumnos);
	cantidadBancos (cant_bancos,cant_alumnos);
}
