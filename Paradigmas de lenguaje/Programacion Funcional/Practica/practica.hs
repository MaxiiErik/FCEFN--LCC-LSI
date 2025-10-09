-- Realizar un programa en Haskell que permita contar la cantidad de ocurrencias de un elemento dado, en una lista. Ej contar (7,[3,6,7,3,9,7,1,7],X)=>X=3.
contar :: (Integral a) => a->[a]->a
contar _ [] = 0
contar e (x:xs)
    | e == x    = 1 + contar e xs
    | otherwise = contar e xs

--Dada una lista de numeros, y una lista de numeros ordenada, realizar un programa que permita en Haskell que inserte los elementos de la
--primera lista en la segunda, de modo que la lista resultante quede ordenada. No insertar elementos repetidos. ejemplo inserta [3,9,5] [4,5,8]->[3,4,5,8,9]
inserta :: (Integral a) => [a] -> [a] -> [a]
inserta [] l2= l2
inserta (x:xs) l2 = inserta xs (insertar x l2)

insertar :: (Integral a) => a -> [a] -> [a]
insertar x [] = [x]
insertar x (y:ys)
    | x < y     = x : y : ys
    | x == y    = y : ys  -- No insertar elementos repetidos
    | otherwise = y : insertar x ys

--Definir una funcion enlace que reciba como argumentos dos listas de pares de elementos y construya una nueva lista de pares de la siguiente
--manera: enlace [[1,2],[5,6],[20,8]...] [[6,100],[1,200],[3,300],[2,400],[8,500]...] => [[1,400],[5,100],[20,500]...]

enlace :: (Integral a) => [[a]] -> [[a]] -> [[a]]
enlace [] _=[]
enlace _ []=[]
--enlace (x:xs) y = buscar x y : enlace xs y

--buscar :: (Integral a) => [a] -> [[a]] -> [a]
--buscar _ [] = []
--buscar [a,b] ([c,d]:ys)
--    | b == c    = [a,d]
--      | otherwise = buscar [a,b] ys

--Defina en Haskeell la funcion "SumaPoli" que permita realizar la suma de polinomios. Donde cada polinomio esta expresado como una lista
--de listass, y cada sublista representa la base el exponente de cada termino.
--Ejemplo 3x^4 + 2x + 6 equivale a P1 = [[3,4],[2,1],[6,0]]
--6x^3 + 5x + 8 equivale a P2 = [[6,3],[5,1],[8,0]]
--deberia devovler P3 = [[3,4],[6,3],[7,1],[14,0]]

sumaPoli :: (Integral a)=> [[a]] -> [[a]] -> [[a]]
sumaPoli [] y = y
sumaPoli x [] = x
sumaPoli (x:xs) (y:ys)
    | last x == last y = [ [head x + head y, last y] ] ++ sumaPoli xs ys
    | last x > last y  = [x] ++ sumaPoli xs (y:ys)
    | otherwise        = [y] ++ sumaPoli (x:xs) ys







--definir la funcion traduce que reciba dos listas y construya una lista de la siguiente manera:
--traduce ["el","gato","con","botas"] [["el","the"],["gato","cat"],["con","with"],["botas","boots"]] -> ["the","cat","with","boots"] nota:
--reemplazar con "*" las palabras que no se encuentren.
traduce :: [String] -> [[String]] -> [String]
traduce [] _ = []
traduce (x:xs) l2 = buscar x l2 : traduce xs l2

buscar :: String -> [[String]] -> String
buscar _ [] = "*"
buscar x ([a,b]:ys)
    | x == a    = b
    | otherwise = buscar x ys
