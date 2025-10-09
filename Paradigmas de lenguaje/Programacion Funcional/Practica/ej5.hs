--Ejercicio N°5: Definir una función que cuente los elementos pares de una lista de números.
pares_lista:: (Integral a)=> [a]->Int
pares_lista lista=length [x | x <- lista, even x]
