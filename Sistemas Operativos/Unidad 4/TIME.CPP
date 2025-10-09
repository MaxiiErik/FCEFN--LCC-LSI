#include <stdio.h>
#include <time.h>
#include <stdlib.h>

int main() {
  // Obtenemos el tiempo inicial
  clock_t start = clock();

  // Ejecutamos el programa
  srand(time(NULL));
  for (int i = 0; i < 10000; i++) {
    printf("%d\n", rand() % 100000);
  }

  // Obtenemos el tiempo final
  clock_t end = clock();

  // Calculamos el tiempo de ejecución
  double time_taken = (double)(end - start) / CLOCKS_PER_SEC;

  // Imprimimos el tiempo de ejecución
  printf("El tiempo de ejecución es de %f segundos.\n", time_taken);

  // Imprimimos el tiempo de ejecución en milisegundos
  printf("El tiempo de ejecución es de %f milisegundos.\n", time_taken * 1000);

  return 0;
}
