import numpy as np
from datetime import date

class aspirante:

    def __init__(self,Nombre,añonacimiento,mesNacimiento,Diadenacimiento,disparos,disparosapuerta,goles):
        self.Nombre=Nombre
        self.añodenacimiento=añonacimiento
        self.mesNacimiento=mesNacimiento
        self.Diadenacimiento=Diadenacimiento
        self.intentosPinolas=np.zeros(9)
        self.disparos=disparos
        self.disparosapuerta=disparosapuerta
        self.goles=goles
        self.Verificar_Valores_Atributos()

    def Calcular_Edad(self):
        fechaDeHoy = date.today()
        edad = None
        restar = 0
        diferencia_De_Años = fechaDeHoy.year - self.año_Nacimiento
        diferencia_De_Meses = fechaDeHoy.month - self.mes_Nacimiento
        diferencia_DeDías = fechaDeHoy.day - self.día_Nacimiento
        if diferencia_De_Meses < 0 or (diferencia_De_Meses == 0 and diferencia_DeDías < 0):
            restar = 1
        edad = diferencia_De_Años - restar
        return edad

    def DeterminarCategoría(self):
        categoría = None
        edadJugador= self.Calcular_Edad()
        if 5 <= edadJugador <=7:
            categoría="Prebenjaminez"
        elif 8 <= edadJugador <= 9:
            categoría="Benjaminez"
        elif 10 <= edadJugador <= 11:
            categoría="Alevines"
        elif 12 <= edadJugador <= 13:
            categoría="Infantil"
        elif 14 <= edadJugador <= 15:
            categoría="Cadetes"
        elif 16 <= edadJugador <= 18:
            categoría="Juvenil"
        elif 19 <= edadJugador <= 40:
            categoría="Mayores"
        elif 41 <= edadJugador <= 70:
            categoría="Master"
        else:
            categoría="Ninguna"

        return categoría


    def RegistrarPinolas(self, intentos, pinolas):
        self.intentosPinolas[intentos-1] = pinolas
    
    def CalcularTotalPinolas(self):
        totalPinolas = 0
        cantidadIntentos = len(self.intentosPinolas)
        for intentos in range(0, cantidadIntentos):
            totalPinolas = totalPinolas + self.intentosPinolas[intentos]
        return totalPinolas


    def IdentificarPeorIntento(self):
        índiceDeMejorIntento = 0
        pinolasEnMejorIntento = self.intentosPinolas[0]
        cantidadIntentos = len(self.intentosPinolas)
        for Intento in range(0,cantidadIntentos):
            if pinolasEnMejorIntento > self.intentosPinolas[Intento]:
                pinolasEnMejorIntento = self.intentosPinolas[Intento]
                índiceDeMejorIntento = Intento
        return índiceDeMejorIntento + 1, pinolasEnMejorIntento

    
    def IdentificarMejorIntento(self):
        índiceDePeorIntento = 0
        pinolasEnPeorIntento = self.intentosPinolas[0]
        cantidadIntentos = len(self.intentosPinolas)
        for intento in range(0,cantidadIntentos):
            if pinolasEnPeorIntento < self.intentosPinolas[intento]:
                pinolasEnPeorIntento = self.intentosPinolas[intento]
                índiceDePeorIntento = intento
        return índiceDePeorIntento + 1, pinolasEnPeorIntento

    def CalcularPromedioPinolas(self):
        cantidadIntentos = len(self.intentosPinolas)
        return round(self.CalcularTotalPinolas() / cantidadIntentos)

    def DeterminarResultado(self):
        resultado=None
        promedioEnPinolas = self.CalcularPromedioPinolas()
        mejorIntento = self.IdentificarMejorIntento()[1]
        peorIntento = self.IdentificarPeorIntento()[1]
        diferenciaEntreIntentos = mejorIntento - peorIntento
        margenAceptado = round(0.35 *mejorIntento)
        if promedioEnPinolas >= 50 and diferenciaEntreIntentos > margenAceptado:
             resultado="Paso a la siguiente etapa"
        
        else:
            resultado= "No paso a la siguiente etapa"

            
            return resultado

    def Punteria(self):
        punteria=(self.disparosapuerta/self.disparos)*100
        return round(punteria,2)
    
    def efectividad(self):
        Efectividad=(self.goles/self.disparosapuerta)*100
        return round(Efectividad,2)

    def proyecciongoles(self):
        golesPrimerMes = self.goles * 4
        golesMesActual = golesPrimerMes
        golesEsperados = 0
        for mes in range(5):
            golesEsperados += golesMesActual
            golesMesActual = ((golesMesActual * 0.9) + golesPrimerMes) / 2
        
        return round(golesEsperados)
        



    def niveldeefectividad(self):
        nivelefec=None
        Efectividad=self.efectividad()
        if Efectividad>50:
            nivelefec="Muy alta"
        elif Efectividad>=20 and Efectividad<=50:
            nivelefec="Alta"
        elif Efectividad<20:
            nivelefec="Baja"
            
            
        return nivelefec
    
    def nivelpunteria(self):
        nivel=None
        punteria=self.Punteria()
        if punteria>=80:
            nivel="Alta"
        elif punteria>=50 and punteria<80:
            nivel="Media"
        elif punteria<50:
            nivel="Baja"

        return nivel

    def Esaceptado(self):

        puntería = self.Punteria()
        efectividad = self.efectividad()
        resultado = None
        if ((efectividad > 50 and puntería >= 80) or 
           ((efectividad >= 20 and efectividad <= 50) and
            (puntería >= 50 and puntería < 80))):
            resultado = "Paso la prueba"
        else:
            resultado = "No paso la prueba"
        
        return resultado
    def Verificar_Valores_Atributos(self):
    
        año_Mínimo = 1900
        año_Máximo = date.today().year
        mes_Mínimo = 1
        mes_Máximo = 12
        día_Mínimo = 1
        día_Máximo = None
        if self.añodenacimiento <= año_Mínimo or self.añodenacimiento > año_Máximo:
            raise ValueError("año de nacimiento por fuera del rango válido")
        if self.mesNacimiento < mes_Mínimo or self.mesNacimiento > mes_Máximo:
            raise ValueError("mes de nacimiento por fuera del rango válido")
        if self.mesNacimiento == 2:
            if self.añodenacimiento % 4 == 0 and (self.añodenacimiento % 100 != 0 or self.añodenacimiento % 400 == 0):
                día_Máximo = 29
            else:
                día_Máximo = 28
        elif self.mesNacimiento in (4, 6, 9, 11):
            día_Máximo = 30
        else:
            día_Máximo = 31
        if self.Diadenacimiento < día_Mínimo or self.Diadenacimiento > día_Máximo:
            raise ValueError("día de nacimiento por fuera del rango válido")
        