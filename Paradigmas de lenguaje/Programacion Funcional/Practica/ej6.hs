--Ejercicio Nº 6: Definir una función que reciba una lista de listas y entregue la cantidad de elementos 
--de la lista de mayor longitud.
long_lista:: [[a]]->Int
long_lista lista= maximum [length x | x <- lista]
