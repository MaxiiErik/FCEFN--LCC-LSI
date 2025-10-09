-----  FUNCIONES MATEMÁTICAS  ----

mod 5 2                     -- Resultado: 1 (resto)
div 8 5                     -- Resultado: 1 (division entera 8/5)
sqrt 4.0                    -- Resultado: 2.0 (raiz cuadrada)
max 2 4                     -- Resultado: 4 (maximo entre 2 y 4)
min 4 1                     -- Resultado: 1 (minimo entre 4 y 1)
abs (-5)                    -- Resultado: 5 (valor absoluto de (-5))
succ 4                      -- Resultado: 5 (sucesor de 4)
odd 5                       -- Resultado: True (verifica imparidad)
even 4                      -- Resultado: True (verifica paridad)

----  FUNCIONES PARA LISTAS  ----

let lista=[3,5,8,7] --Definir una lista
lista !! 2                  -- Resultado: 8 (elemento en el indice 2)
length lista                -- Resultado: 4 (longitud de la lista)
null lista                  -- Resultado: False (lista no vacia)
take 2 lista                -- Resultado: [3,5] (toma los dos primeros elementos)
drop 2 lista                -- Resultado: [8,7] (toma los dos ultimos elementos)
maximum lista               -- Resultado: 8 (valor maximo de la lista)
minimum lista               -- Resultado: 3 (valor minimo de la lista)
sum lista                   -- Resultado: 23 (suma todos los elementos de la lista)
product lista               -- Resultado: 840 (multiplica todos los elementos de la lista)
[1,2]++[3,4]                -- Resultado: [1,2,3,4] (concatenar)
5: [6,7,8]                  -- Resultado: [5,6,7,8] (agrega a la cabeza).
[5] : [[6,7,8]]             -- Resultado: [[5], [6,7,8]]
head lista                  -- Resultado: 3 (retorna el primer elemento de la lista)
tail lista                  -- Resultado: [5,8,7] (retorna toda la lista menos la cabeza)
last lista                  -- Resultado: 7 (retorna el ultimo elemento)
elem 5 lista                -- Resultado: True (el elemento 5 esta en la lista)
zipWith (+) [1,2,3] [4,5,6] -- Resultado: [5,7,9] (aplica la operacion entre dos listas)
map (+3) [1,2,3]            -- Resultado: [4,5,6] (aplica la operacion a cada elemento de la lista)
filter (>3) [1,5,2,8]       -- Resultado: [5,8] (filtra elementos de la lista poniendo una condicion)

----  LISTAS POR RANGO  ----

[1..4]                      -- Resultado: [1,2,3,4]
[2,4..10]                   -- Resultado: [2,4,6,8,10]
[10,9..1]                   -- Resultado: [10,9,8,7,6,5,4,3,2,1]

----  LISTAS INFINITAS (usando take para ver un pedazo)  ----

take 6 (cycle [1,2,3])     -- Resultado: [1,2,3,1,2,3] (cicla una lista infinita)
take 4 (repeat 7)          -- Resultado: [7,7,7,7] (repite infinitamente el valor)
replicate 3 10             -- Resultado: [10,10,10] (replica 3 veces el valor)

----  LISTAS INTENCIONALES  ----

[x*2 | x <- [1..5], x > 2] -- Resultado: [6,8,10] (valores que toma x de la lista que cumplen la condicion x>2)

----  FUNCIONES PARA TUPLAS  ----

fst (8,11)                -- Resultado: 8 (devuelve el primer componente)
snd (8,11)                -- Resultado: 11 (devuelve el segundo componente)
zip [1,2] ['a','b']       -- Resultado: [(1,'a'),(2,'b')] (genera una lista de duplas, toma dos listas y las une en una lista uniendo sus elementos en una dupla.)

---- FUNCION LAMBDA ----
(\x -> x * 2) 4           -- Resultado: 8  (función lambda aplicada a 4)