
/*int calculo (int arre[], int i){
    if (i!=N)
    {
        return (arre[i]-calculo(arre,i+1));
    }
    else
    {
        return(0);
    }
    
    
}
void main (){
    int A[]={7,4,3};
    printf("El resultado es %d: ".calculo(A,O));
}*/

#include <stdio.h>

#define N 3

int calculo(int arre[], int i) {
    if (i != N) {
        return (arre[i] - calculo(arre, i + 1));
    } else {
        return 0;
    }
}

int main() {
    int A[] = {7, 4, 3};
    int resultado = calculo(A, 0);
    printf("El resultado es %d\n", resultado); 
}
