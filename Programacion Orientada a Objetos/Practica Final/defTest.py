from claseClienteLocal import ClienteLocal
from claseClienteNacional import ClienteNacional
def Test(lista):
    test1 = ClienteLocal("Maxi", "Alcala", "alcala@maximiliano","Maxi123", "urquiza 97 sur", 2645007401)
    test2 = ClienteLocal("Rosa", "Perez", "rosita@perez", "Rosa234", "echverria 999 norte", 261781254)
    test3 = ClienteNacional("Juli", "Luna", "juli@juli", "juli123", "Direccion falsa 123 sur", 3395124781, "San Luis", "San Luis",8988)
    test4 = ClienteNacional("Ross", "Geller", "Ross@ross", "dinosaurio", "Direccion imaginaria 98 norte", 795451234, "Catamarca", "Catamarquita", 7500)
    test5 = ClienteNacional("Dolores", "Azcuenaga", "Dolo@res", "Dolo_res", "Casa dolo 123 sur", 2648999999, "San Juan", "Capital", 5400)
    test6 = ClienteLocal("Laura","Godoy","laura@laurag","laura123","Tucuman 91 sur",2645111111)

    lista.agregarCliente(test1)
    lista.agregarCliente(test2)
    lista.agregarCliente(test3)
    lista.agregarCliente(test4)
    lista.agregarCliente(test5)
    lista.agregarCliente(test6)

