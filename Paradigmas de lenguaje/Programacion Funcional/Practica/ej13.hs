--Ejercicio Nº 13: Calcular la suma de dos matrices
-- --Ejemplo: [[1,2,3],[4,5,6]] + [[7,8,9],[10,11,12]] = [[8,10,12],[14,16,18]]
sumaMatrices :: (Integral a) => [[a]] -> [[a]] -> [[a]]
sumaMatrices [] [] = []
sumaMatrices (x:xs) (y:ys) = zipWith (+) x y : sumaMatrices xs ys