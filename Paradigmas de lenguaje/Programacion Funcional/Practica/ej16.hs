--Ejercicio 16: Definir una función pp que reciba una lista de listas y devuelva una lista con el primer elemento de cada sublista.
pp::(Integral a) => [[a]] -> [a]
pp [] = []
pp (x:xs) = [head x] ++ pp xs

-- Ejemplo de uso:
-- pp [[1, 2, 3], [2, 3, 4, 5], [6, 7, 8]] = [1, 2, 6]

--2) pp ([1, 2, 3]:[[2, 3, 4, 5], [6, 7, 8]]) = [1] ++ pp xs
                                                        --2) pp ([2, 3, 4, 5]:[[6, 7, 8]]) = [2] ++ pp xs
                                                                                                    --2) pp ([6, 7, 8]:[]) = [6] ++ pp []
                                                                                                                               --1) pp [] = []
--- Resultado: [1, 2, 6]
-- Nota: Si una sublista está vacía, head fallará.