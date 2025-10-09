from clase_manejadorbeneficiarios import ManejadorBeneficiarios
from clase_manejadorbecas import ManejadorBecas
from clase_menu import Menu

if __name__ == '__main__':
    a=ManejadorBeneficiarios()
    b=ManejadorBecas()
    menu=Menu(a,b)
    menu.opciones()
    print("Nos vimo")  

    
