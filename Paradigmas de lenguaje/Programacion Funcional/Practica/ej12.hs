--Ejercicio Nº 12: Dada una lista ordenada y un átomo escribir una función que inserte el átomo en el 
--lugar correspondiente
lista_ordenada:: (Ord a)=> [a]->a->[a]
lista_ordenada [] y=[y]
lista_ordenada (x:xs) y
    | x==y= x:xs
    | x<y= x:lista_ordenada xs y
    | otherwise= y:x:xs
