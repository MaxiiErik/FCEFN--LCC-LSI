/*Ejercicio 1*/
humano(turing).
humano(socrates).
griego(socrates).
mortal(X) :- humano(X).
/*Ejercicio 2*/
% Una persona es hermana de su misma porque la regla no marca las
% personas distintas
progenitor(joaquin, marcos).
progenitor(joaquin, facundo).
progenitor(florencia, matias).
progenitor(martia, andrea).
hermano(X,Y) :- progenitor(Z,X),progenitor(Z,Y),X\=Y.
/*Ejercicio 3 */

%hechos base:

padre(juan, maria).
padre(juan, pedro).
padre(carlos, juan).
padre(carlos, sofia).

madre(laura, juan).
madre(ana, maria).
madre(ana, pedro).
madre(laura, sofia).

hombre(juan).
hombre(pedro).
hombre(carlos).
mujer(ana).
mujer(maria).
mujer(laura).
mujer(sofia).

progenitor(X,Y):-padre(X,Y).
progenitor(X,Y):-madre(X,Y).

% X es madre si existe al menos un Y tal que madre(X, Y)
es_madre(X) :- madre(X, _).
% X es padre si existe al menos un Y tal que padre(X, Y)
es_padre(X) :- padre(X, _).

%X es hijo si tiene padre o madre.
es_hijo(X):-progenitor(_,X).
%X es hija de Y si su progenitor y X es mujer.
hija(X,Y):-progenitor(Y,X),mujer(X).
%X es hermano de Y si tienen el mismo progenitor
hermano(X,Y):-progenitor(Z,X),progenitor(Z,Y),X\=Y.
%X es tio de Y si X es hombre y X es hermano del progenitor de Y.
tio(X,Y):-hombre(X),progenitor(Z,Y),hermano(X,Z).
%X es sobrino de Y si Y es tio de X.
sobrino(X,Y):-tio(Y,X), hombre(X).
%X es prima de Y si comparten un abuelo y X es mujer.
prima(X,Y):-mujer(X),progenitor(A,X),progenitor(B,Y),hermano(A,B),X\=Y.
%X es abuelo o abuela de Y si X es progenitor de un progenitor de Y.
abuelo_o_abuela(X,Y):-progenitor(X,Z),progenitor(Z,Y).

%Ejercicio 4 seguimiento en cuaderno.

%Ejercicio 5
potencia(_,0,1).
potencia(1,_,1).
potencia(X,Y,Z):-Y>0,Y1 is Y-1,potencia(X,Y1,Z1),Z is Z1*X.

%Ejercicio 6:
% Caso base: si el numerador es menor que el divisor, ese es el resto.
modulo(X,X,0).
modulo(Numerador, Divisor, Resto) :-Numerador < Divisor,Resto = Numerador.

% Paso recursivo: si el numerador es mayor o igual que el divisor,
% restamos el divisor y seguimos buscando el resto.
moudlo(Numerador, Divisor, Resto) :-
    Numerador >= Divisor,
    NuevoNumerador is Numerador - Divisor,
    modulo(NuevoNumerador, Divisor, Resto).

%Ejercicio 7
union([], L2, L2).
union([X|L1], L2, [X|L3]) :- union(L1, L2, L3).

%Ejercicio 8.
% Caso base: el elemento es la cabeza de la lista
miembro(X, [X|_]).
miembro(X, [_|Cola]) :-miembro(X, Cola).

% Ejercicio 9.
%elementos adyacentes (uno al lado del otro, en cualquier
% orden
adyac(X, Y, [X,Y|_]). %verifica si X esta seguido por Y al pricipio de la lista.
adyac(X, Y, [Y,X|_]). %verifica si Y esta seuido por X.
adyac(X, Y, [_|T]) :- adyac(X, Y, T). %Si no estan seguidos, busca en la cola T.


