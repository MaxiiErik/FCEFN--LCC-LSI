--Ejercicio Nº 10: Implementar una función recursiva que permita obtener la unión de dos listas dadas; los elementos repetidos solo deben aparecer una vez. 
eliminar_atomo ::  (Eq a)=> [a]->[a]
eliminar_atomo []=[]
eliminar_atomo (x:xs)
    | elem x xs= eliminar_atomo xs
    | otherwise= x:eliminar_atomo xs



unionlimpia ::(Eq a)=> [a]->[a]->[a]
unionlimpia lista1 lista2= eliminar_atomo(lista1++lista2)