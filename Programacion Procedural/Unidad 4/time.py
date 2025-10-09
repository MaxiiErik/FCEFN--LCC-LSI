import time
import random

def main():
  # Obtenemos el tiempo inicial
  start = time.time()

  # Ejecutamos el programa
  for i in range(10000):
    print(random.randint(0, 100000))

  # Obtenemos el tiempo final
  end = time.time()

  # Calculamos el tiempo de ejecución
  time_taken = end - start

  # Imprimimos el tiempo de ejecución
  print("El tiempo de ejecución es de %f segundos." % time_taken)

  # Imprimimos el tiempo de ejecución en milisegundos
  print("El tiempo de ejecución es de %f milisegundos." % (time_taken * 1000))

if __name__ == "__main__":
  main()
