#include <stdio.h>
float promedioentre(float importetotal){
	float promedio;
	promedio=(importetotal/3);
	return(promedio);
}



int main(){
	int num_factura, contador_fac,bandera,facturamenor,i;
	float importe_factura, importetotal;
	contador_fac=0;
	bandera=10000000;
	facturamenor=0;
	importetotal=0;
	for(i=1;i<=3;i++){
		printf("Ingrese el numero de factura: \n");
		scanf("%d", &num_factura);
		printf("Ingrese el importe de la factura $");
		scanf("%f", &importe_factura);
		if (importe_factura<bandera){
			bandera==importe_factura;
			facturamenor=num_factura;
		}
		importetotal=(importetotal+importe_factura);
		if ((importe_factura>=25000) && (importe_factura<=50000)){
			contador_fac++;
		}
	}
	
	printf("La factura con menor importe es la numero: %d y su importe es de $%f \n",facturamenor,importemenor);
	printf ("Las facturas emitidas entre $25000 y $50000 son: %d\n",contador_fac);
	printf ("El importe promedio de lo facturado es de $%f\n",promedioentre(importetotal));
	
}	


