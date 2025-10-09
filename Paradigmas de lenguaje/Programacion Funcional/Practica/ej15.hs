buscar::[[Char]] -> [[Char]]
buscar [ ] = [ ]
buscar (x:xs) = [p | p <- x, elem p ['a'..'z']] : buscar xs

--Realizar el seguimiento para: buscar ["Estamos", "aprendiendo", "HasKell."]
-- 2) buscar ["Estamos", "aprendiendo", "HasKell."] = [p | p <- "Estamos", elem p ['a'..'z']] : buscar ["aprendiendo", "HasKell."]
    --p=["s","t", "a", "m", "o", "s"]
                                                                                                -- 2) buscar ["aprendiendo", "HasKell."] = [p | p <- "aprendiendo", elem p ['a'..'z']] : buscar ["HasKell."]
                                                                                                    --p=["a", "p", "r", "e", "n", "d", "i", "e", "n", "d", "o"]
                                                                                                                                                                                         -- 2) buscar ["HasKell."] = [p | p <- "HasKell.", elem p ['a'..'z']] : buscar []
                                                                                                                                                                                                --p=["a",s","e","l","l"]
                                                                                                                                                                                                                                                                -- 1) buscar [] = []        
-- Resultado: ["stamos", "aprendiendo", "asell"]
                                                                                                                                                                                    