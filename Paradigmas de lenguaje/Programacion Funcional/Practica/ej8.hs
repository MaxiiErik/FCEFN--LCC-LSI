--Ejercicio Nº 8: Definir  una función recursiva que permita eliminar los elementos repetidos de una  lista de átomos
--[1,2,3,1,5,6,1] lista
eliminar_atomo ::  (Eq a)=> [a]->[a]
eliminar_atomo []=[]
eliminar_atomo (x:xs)
    | elem x xs= eliminar_atomo xs
    | otherwise= x:eliminar_atomo xs