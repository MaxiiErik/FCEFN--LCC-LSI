#include <stdio.h>
#define N 10
void carga (float temp[N]){
    int i;
    for (i=0;i<N;i++){
        scanf ("%f", &temp[i]);
    }
}

float promedio(float temp[N]){
    int i;
    float s, prom;
    s=0;
    for (i=0;i<N;i++){
        s=s+temp[i];
    }
    prom=s/N;
    return (prom);
}

void cantidad (float t[N], float xp){
    int i, ct;
    ct=0;
    for (i=0;i<N;i++){
        if (t[i]>xp){
            ct=(ct+1);
        }
    }
    printf("La cantidad de dias cuya temperatura fueron inferior al promedio son: %d\n",ct);
}

void muestra (float a[N], float temp1, float temp2){
    int i;
    for (i=0;i<N;i++){
        if ((a[i]>temp1) & (a[i]<temp2)){
            printf ("El dia %d vario su temperatura entre %f°C y %f°C\n",i+1,temp1,temp2);
        }
    }
}

int main (){
    float temp[N], temp1, temp2, p;
    carga(temp);
    p= promedio(temp);
    printf ("El promedio mensual de temperaturas de enero de 2019 es: %f\n",p);
    cantidad (temp, p);
    scanf ("%f", &temp1);
    scanf ("%f", &temp2);
    muestra(temp,temp1,temp2);
}