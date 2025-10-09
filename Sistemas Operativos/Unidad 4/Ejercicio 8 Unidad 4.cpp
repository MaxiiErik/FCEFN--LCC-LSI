/*Ejercicio 8
Implemente una función recursiva que nos diga si una cadena es palíndromo (palabra que se escribe igual al derecho
y al revés).*/
#include<stdio.h>
#define N 7
void palindromo (char palabra[N]){
    int i=0;
    int j=N-1;
    while (i<j)
    {
        if (palabra[i]!=palabra[j])
        {
            printf("La palabra %s no es palindromo",palabra);
        }
        else
        {
            printf("La palabra %s si es palidromo",palabra);
        }
        i++;
        j--;
    }
}




int main(){
    char palabra[N];
    printf("Ingrese una pablabrita: \n");
    fflush(stdin);
    gets(palabra);
    palindromo(palabra);
}
