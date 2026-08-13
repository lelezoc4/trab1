"""
Nome: LETICIA MARIA OLIVEIRA BERNARDES
Data: 13/08/2026
"""

import math
import os
import gi
gi.require_version('Gtk', '3.0')
from gi.repository import Gtk

PASTA = os.path.dirname(os.path.abspath(__file__))
ARQUIVO = os.path.join(PASTA, "agua.glade")

class App:

    def __init__(self):
        self.construtor = Gtk.Builder()
        self.construtor.add_from_file(ARQUIVO)
        self.construtor.connect_signals(self)

        self.janela = self.construtor.get_object('jan_principal')
        self.spn_peso = self.construtor.get_object('spn_peso')
        self.cmb_atividade = self.construtor.get_object('cmb_atividade')
        self.ck_clima = self.construtor.get_object('ck_clima')
        self.lbl_resultado = self.construtor.get_object('lbl_resultado')

        self.janela.show_all()

    def fator_da_atividade(self, componente=None, dados=None):
            atv = self.cmb_atividade.get_active()
    
            '''pesquisei no google se existia um switch em python 
            e ele falou que eu podia usar o match'''
            match atv:
                case 0:
                    fator = 1.00
                case 1:
                    fator = 1.15
                case 2:
                    fator = 1.30
            return fator

    def calcular_meta(self, peso, fator_atividade, clima_quente):
        """pedi pro chat me ajudar nessa"""
        fator_clima = 1.10 if clima_quente else 1.00
        meta_ml = peso * 35 * fator_atividade * fator_clima
        return meta_ml

    def contar_copos(self, meta_ml):
        copos = math.ceil(meta_ml / 200)
        return copos

    def ao_calcular(self, widget=None):
        peso = self.spn_peso.get_value()
        fator = self.fator_da_atividade()
        clima = self.ck_clima.get_active()

        meta_ml = self.calcular_meta(peso, fator, clima)
        meta_litros = meta_ml / 1000
        qtd_copos = self.contar_copos(meta_ml)

        texto_final = f"<b>{meta_litros:.2f} L por dia</b>\nCerca de {qtd_copos} copos de 200 ml"
        self.lbl_resultado.set_markup(texto_final)

    def ao_limpar(self, widget=None):
        self.spn_peso.set_value(0)
        self.cmb_atividade.set_active(0)
        self.ck_clima.set_active(False)
        self.lbl_resultado.set_text("")

    def ao_destruir(self, componentes=None, dados=None):
        Gtk.main_quit()


if __name__ == "__main__":
    App()
    Gtk.main()
