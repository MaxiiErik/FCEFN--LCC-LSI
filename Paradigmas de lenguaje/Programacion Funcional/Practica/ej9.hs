--Ejercicio Nº 9: Implementar una función recursiva que pase un número decimal a binario
-- --Ejemplo: 10 -> 1010
-- --Ejemplo: 5 -> 101
decimal_a_binario :: Int -> [Int]
decimal_a_binario 0 = []
decimal_a_binario 1= [1]
decimal_a_binario n = decimal_a_binario (div n 2) ++ [mod n 2]
--n es el divisor, osea, se lee n es dividido por 2. ++ es concatenar listas
--mod n 2 es el residuo de la division, osea, el resto de la division