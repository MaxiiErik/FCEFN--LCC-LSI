/*Ejercicio 2
Dada la frase “Programación Procedural 2023”, leerla desde teclado en una cadena de caracteres y:
a) Reemplazar el 2 por un 0 (Solo cambiar ese carácter)
b) Copiar la palabra “Programación” a una nueva cadena de caracteres.
c) Contar la cantidad de vocales de la frase.*/

#include <string.h>
#include <stdio.h>
#include <ctype.h>

void Reemplazar (char frase[30]){
    int i;
    for (i=0;i<30;i++){
        if (frase[i]=='2'){
            frase[i]='0';
        }
    }
    printf ("La frase cambiada es: %s\n",frase);
}

void copiar (char frase [30]){
    char frase2[12];
    strncpy (frase2,frase,12);
    frase2[12]='\0';
    puts(frase2);


}

void contarVocales (char frase[30]){
    int cont,i;
    cont=0;
    for (i=0;i<30;i++){
        if (frase[i]=='a'|| frase[i]=='e'|| frase[i]=='i'|| frase[i]=='o'|| frase[i]=='u'
        || frase[i]=='A'|| frase[i]=='E'|| frase[i]=='I'|| frase[i]=='O'|| frase[i]=='U'){
            cont++;
        }
    }
    printf("La frase tiene %d vocales\n",cont);
}

int main(){
    char frase[30]="Programacion Procedural 2023";
    Reemplazar(frase);
    copiar(frase);
    contarVocales (frase);
}