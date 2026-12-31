from main import Maniobra


def test_tiempo_al_contacto():
    # 1 nudo = 0.514444 m/s; 514.444 m a 1 kn efectivo = 1000 s.
    m = Maniobra(514.444, 1, 0, 0)
    assert abs(m.segundos_al_contacto() - 1000) < 1


def test_corriente_en_contra_sin_avance():
    m = Maniobra(120, 1, 6, -1.5)
    assert m.segundos_al_contacto() is None


def test_riesgo_crece_con_velocidad_y_cercania():
    lejos = Maniobra(300, 2, 5, 0)
    cerca = Maniobra(40, 4, 10, 1, eslora_m=180)
    assert cerca.puntuacion_riesgo() > lejos.puntuacion_riesgo()
    assert "remolcador" in cerca.recomendacion()
    assert lejos.recomendacion() == "aproximación segura" or \
        "prudente" in lejos.recomendacion()


def test_riesgo_acotado_a_100():
    assert Maniobra(10, 20, 60, 5, eslora_m=300).puntuacion_riesgo() == 100.0


if __name__ == "__main__":
    test_tiempo_al_contacto()
    test_corriente_en_contra_sin_avance()
    test_riesgo_crece_con_velocidad_y_cercania()
    test_riesgo_acotado_a_100()
    print("OK 4 pruebas")
