{--Listas orde de formas ascendentes y unica lista 

listaOrd :: (Ord a) => [a] -> [a] -> [a]
listaOrd [] ys = ys
listaOrd xs [] = xs
listaOrd (x:xs) (y:ys)
    | x == y    = x : y : listaOrd xs ys
    | x < y     = x : listaOrd xs (y:ys)
    | otherwise = y : listaOrd (x:xs) ys

--COPIAR 
ordenar2 :: (Integral a) => [a] -> [a]
ordenar2 [] = []
ordenar2 (x:xs) = insertar x (ordenar2 xs)

insertar :: (Integral a) => a -> [a] -> [a]
insertar x [] = [x]
insertar x (y:ys)
    | x <= y    = x : y : ys
    | otherwise = y : insertar x ys

--COPIAR
divisores :: (Integral a) => a -> [a]
divisores n
  | n <= 0    = error "El número debe ser mayor que 0"
  | otherwise = [x | x <- [1..n], mod n x == 0]

--COPIAR
mayorLista :: (Integral a) => [a] -> a
mayorLista [] = 0
mayorLista [n] = n
mayorLista (x:xs)
    | x > mayorLista xs = x
    | otherwise         = mayorLista xs-}

{-cond :: [[String]] -> [String]
cond [] = []
cond (x:xs) = [intercalar (tail x) (head x)] ++ cond xs

intercalar :: [String] -> String -> String
intercalar [] _ = ""
intercalar [x] _ = x
intercalar (x:xs) op = x ++ op ++ intercalar xs op-}

cond :: [String] -> [String]
cond [] = []
cond (x:xs) = map (head x:) (tail x) ++ cond xs

