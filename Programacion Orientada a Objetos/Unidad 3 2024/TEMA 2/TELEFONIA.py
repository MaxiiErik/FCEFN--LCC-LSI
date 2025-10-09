from PLAN import Plan

class PlanTelefonia(Plan):
    __tipo_llamadas: str
    __cantidad_minutos: int

    def __init__(self, nombre_compania, duracion_plan, cobertura_geografica, precio_base, tipo_llamadas, cantidad_minutos):
        super().__init__(nombre_compania, duracion_plan, cobertura_geografica, precio_base)
        self.__tipo_llamadas = tipo_llamadas
        self.__cantidad_minutos = cantidad_minutos

    def calcular_importe_final(self):
        importe_final = self.get_precio_base()
        if self.__tipo_llamadas == 'Nacional e Internacional':
            importe_final *= 1.20
            
        if self.__tipo_llamadas == 'Regional':
            importe_final *= 0.925
            
        return importe_final
    
    def get_cobertura_geografica(self):
        return super().get_cobertura_geografica()
