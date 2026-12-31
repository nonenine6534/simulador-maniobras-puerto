"""Simulador de maniobras en puerto: atraque.

Modelo educativo y simplificado de la aproximación al muelle: combina
velocidad de aproximación, viento lateral, corriente y distancia al
muelle para estimar tiempo hasta el contacto, nivel de riesgo y si
conviene pedir remolcador. No sirve para maniobras reales.
"""
from dataclasses import dataclass

NUDO_A_MS = 0.514444


@dataclass
class Maniobra:
    distancia_muelle_m: float
    velocidad_kn: float          # de aproximación, hacia el muelle
    viento_lateral_kn: float     # empuja el buque hacia el muelle
    corriente_kn: float          # a favor (+) o en contra (-) del avance
    eslora_m: float = 100

    def __post_init__(self):
        if self.distancia_muelle_m < 0 or self.velocidad_kn < 0:
            raise ValueError("distancia y velocidad no pueden ser negativas")

    @property
    def velocidad_efectiva_kn(self):
        return self.velocidad_kn + self.corriente_kn

    def segundos_al_contacto(self):
        v = self.velocidad_efectiva_kn * NUDO_A_MS
        if v <= 0:
            return None  # no avanza hacia el muelle
        return self.distancia_muelle_m / v

    def puntuacion_riesgo(self):
        """0-100: velocidad y viento lateral pesan más cerca del muelle."""
        cercania = 1.0 if self.distancia_muelle_m < 50 else \
            0.6 if self.distancia_muelle_m < 150 else 0.3
        puntos = (self.velocidad_efectiva_kn * 12
                  + abs(self.viento_lateral_kn) * 1.5) * cercania
        if self.eslora_m > 150:
            puntos *= 1.2  # buque grande: más inercia, más margen
        return min(100.0, round(puntos, 1))

    def recomendacion(self):
        riesgo = self.puntuacion_riesgo()
        if riesgo >= 60:
            return "abortar o pedir remolcador: riesgo alto"
        if riesgo >= 35:
            return "reducir velocidad y valorar remolcador"
        if riesgo >= 15:
            return "aproximación prudente, vigilar el viento"
        return "aproximación segura"


def demo():
    casos = [
        ("Atraque tranquilo", Maniobra(200, 2, 5, 0)),
        ("Viento empujando", Maniobra(80, 2.5, 18, 0.5)),
        ("Rápido y cerca", Maniobra(40, 4, 10, 1, eslora_m=180)),
        ("Corriente en contra", Maniobra(120, 1, 6, -1.5)),
    ]
    for nombre, m in casos:
        segundos = m.segundos_al_contacto()
        tiempo = f"{segundos:.0f} s al contacto" if segundos else "sin avance"
        print(f"{nombre}: riesgo {m.puntuacion_riesgo()}/100, {tiempo} -> "
              f"{m.recomendacion()}")


if __name__ == "__main__":
    demo()
