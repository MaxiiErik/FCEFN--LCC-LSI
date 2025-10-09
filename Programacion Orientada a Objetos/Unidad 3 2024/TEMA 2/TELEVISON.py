from PLAN import Plan

class PlanTelevision(Plan):
    __cantidad_canales_nacionales: int
    __cantidad_canales_internacionales: int

    def __init__(self, nombre_compania, duracion_plan, cobertura_geografica, precio_base, cantidad_canales_nacionales, cantidad_canales_internacionales):
        super().__init__(nombre_compania, duracion_plan, cobertura_geografica, precio_base)
        self.__cantidad_canales_nacionales = cantidad_canales_nacionales
        self.__cantidad_canales_internacionales = cantidad_canales_internacionales

    def calcular_importe_final(self):
        importe_final = self.get_precio_base()
        if self.__cantidad_canales_internacionales > 10:
            importe_final *= 1.15
        return importe_final

    def get_canales_int(self):
        return self.__cantidad_canales_internacionales
    
    def get_cobertura_geografica(self):
        return super().get_cobertura_geografica()
