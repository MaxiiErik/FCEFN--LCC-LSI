/*Ejercicio 7
Para el siguiente programa se pide:
1. En cada subprograma indicar variables locales y globales.
2. Hacer el seguimiento de la ejecución y mostrar el estado de la memoria cuando se ejecuta la función calculo en
la última invocación. Lote de prueba: (2,3) (0,1), (3, 5), (0, 1), (8,7) (3,3).
3. Indicar variables automáticas, estáticas y externas según corresponda.*/

int m=0; //global
int calculo(int v, int w){ 
    static int z=0;//local: estatica
    if ((w==1)&& (v==0)) z++;
    return z;
}

void main(void){
    int a,b, y=0,x=0;//local: automaticas
    printf("\n ingrese par de valores a y b");
    scanf("%d %d", &a, &b);
    while (a<b){
        int c;//local: automatica
        c=a*b;
        calculo (a,b);
        x+=a;
        y+=b;
        printf("\n ingrese valor a y b");
        scanf("%d %d", &a, &b);
        printf("\n ......%d", c);
    }
    printf("\n ......%d", calculo(a,b));
    printf("\n ......%d .....%d",x,y);
}




