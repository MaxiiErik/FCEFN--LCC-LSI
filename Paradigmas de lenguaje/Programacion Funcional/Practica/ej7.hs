--Ejercicio Nº 7: Definir una función que transforme una lista de números en otra lista que contenga 
--el cubo de cada elemento.
cubos_lista:: (Integral a)=> [a]->[a]
cubos_lista lista= [x^3|x<-lista]