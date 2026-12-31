# Simulador de maniobras en puerto

Simula el atraque con viento, corriente y velocidad de aproximación.

Categoría: Barcos y radares. Proyecto de Carlos Destrades (nonenine6534), parte de su serie de 70 repositorios de práctica.

## Problema que resuelve

Atracar es gestionar energía cerca de un muelle: la misma velocidad que
lejos es normal, a 40 metros es un golpe. Este modelo educativo combina
distancia al muelle, velocidad de aproximación, viento lateral,
corriente (a favor o en contra) y eslora para estimar los segundos
hasta el contacto, una puntuación de riesgo 0-100 y una recomendación,
incluido pedir remolcador o abortar. También detecta el caso de
corriente en contra tan fuerte que el buque ni siquiera avanza.

## Cómo correrlo

```bash
python3 main.py        # demo
python3 test_main.py   # 4 pruebas, sin dependencias
```

## Ejemplo de salida

```text
Atraque tranquilo: riesgo 9.4/100, 194 s al contacto -> aproximación segura
Viento empujando: riesgo 37.8/100, 52 s al contacto -> reducir velocidad y valorar remolcador
Rápido y cerca: riesgo 90.0/100, 16 s al contacto -> abortar o pedir remolcador: riesgo alto
Corriente en contra: riesgo 1.8/100, sin avance -> aproximación segura
```

## Nota

Modelo simplificado y educativo con datos de ejemplo; no sirve para
maniobras reales ni sustituye al práctico de puerto.
