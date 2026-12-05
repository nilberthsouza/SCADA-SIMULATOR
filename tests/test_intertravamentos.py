"""Testes dos intertravamentos e da montagem dos arranjos."""
import unittest

from scada.core import Engine
from scada.layouts import ARRANGEMENTS, build


def novo(arranjo="single"):
    sub = build(arranjo, 2, 2)
    return sub, Engine(sub)


def primeiro(sub, tipo, **filtro):
    return next(d for d in sub.by_kind(tipo)
                if all(getattr(d, k) == v for k, v in filtro.items()))


class TestArranjos(unittest.TestCase):
    def test_todos_os_arranjos_iniciam_sem_erros(self):
        for arranjo in ARRANGEMENTS:
            with self.subTest(arranjo=arranjo):
                sub, motor = novo(arranjo)
                self.assertEqual(motor.errors, 0)
                self.assertTrue(motor.res.live, "alguma barra deve estar energizada")


class TestIntertravamentos(unittest.TestCase):
    def test_equipamento_etiquetado_nao_manobra(self):
        sub, motor = novo()
        dj = primeiro(sub, "DJ", closed=True)
        motor.set_tag(dj.id)
        ok, msg = motor.command(dj.id, False)
        self.assertFalse(ok)
        self.assertIn("etiquetado", msg)
        motor.remove_tag(dj.id)
        ok, _ = motor.command(dj.id, False)
        self.assertTrue(ok)

    def test_comando_repetido_e_recusado(self):
        sub, motor = novo()
        dj = primeiro(sub, "DJ", closed=True)
        ok, _ = motor.command(dj.id, True)
        self.assertFalse(ok)

    def test_terra_em_circuito_energizado_e_erro_de_manobra(self):
        sub, motor = novo()
        terra = next(d for d in sub.by_kind("ST") if d.a in motor.res.live and not d.closed)
        motor._finish(terra, True)
        self.assertEqual(motor.errors, 1)


if __name__ == "__main__":
    unittest.main()
