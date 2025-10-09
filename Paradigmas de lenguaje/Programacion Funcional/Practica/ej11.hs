{-Ejercicio Nº 11: Construir un programa no recursivo que realice la suma de números complejos, los 
cuales se ingresan en sublistas con pares de números donde el primer elemento es la componente 
real y el segundo la componente imaginaria.-}

nose :: (Integral a)=> [(a,a)]->(a,a)
nose num= (sum( [fst x|x <-num] ), sum([snd x|x <-num]))