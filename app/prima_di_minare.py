"""Interfaccia grafica educativa per valutare i rischi del mining.

La schermata non simula più ricompense che crescono senza costi: chiede i
dati economici essenziali e mostra subito costo elettrico, risultato
giornaliero, punto di pareggio, recupero dell'hardware e scenario di stress.
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.gridlayout import GridLayout
from kivy.uix.label import Label
from kivy.uix.scrollview import ScrollView
from kivy.uix.textinput import TextInput

from risk_calculator import (
    assess,
    format_assessment_it,
    scenario_from_gui_inputs,
    stress_test,
)


FIELDS = [
    ("power_watts", "Consumo della macchina (W)", "3000"),
    ("electricity_price", "Prezzo elettricità (€/kWh)", "0,30"),
    ("daily_reward", "Ricompense attese (€/giorno)", "15"),
    ("hardware_cost", "Costo hardware (€)", "3000"),
    ("pool_fee", "Commissione pool (%)", "0"),
    ("downtime_days", "Giorni di fermo stimati all'anno", "0"),
]


def parse_number(text: str, label: str) -> float:
    """Legge un numero accettando sia la virgola sia il punto decimale."""

    cleaned = text.strip().replace(" ", "").replace(",", ".")
    if not cleaned:
        raise ValueError(f"Inserisci un valore per: {label}")
    try:
        return float(cleaned)
    except ValueError as exc:
        raise ValueError(f"Valore non valido per: {label}") from exc


class PrimaDiMinareUI(BoxLayout):
    def __init__(self, **kwargs):
        super().__init__(orientation="vertical", padding=16, spacing=12, **kwargs)

        self.add_widget(
            Label(
                text="PrimaDiMinare — valutare i rischi del mining",
                font_size=24,
                size_hint_y=None,
                height=40,
            )
        )
        self.add_widget(
            Label(
                text=(
                    "Inserisci i tuoi dati: le ricompense da sole non sono profitto. "
                    "Conta prima elettricità, hardware, commissioni e fermi."
                ),
                size_hint_y=None,
                height=48,
                text_size=(760, None),
                halign="center",
                valign="middle",
            )
        )

        form = GridLayout(cols=2, spacing=10, size_hint_y=None)
        form.bind(minimum_height=form.setter("height"))
        self.inputs: dict[str, TextInput] = {}

        for key, label, default in FIELDS:
            form.add_widget(
                Label(text=label, size_hint_y=None, height=42, halign="left")
            )
            text_input = TextInput(
                text=default,
                multiline=False,
                size_hint_y=None,
                height=42,
            )
            text_input.bind(text=lambda *_: self.calculate())
            self.inputs[key] = text_input
            form.add_widget(text_input)

        scroll = ScrollView(size_hint=(1, 0.45))
        scroll.add_widget(form)
        self.add_widget(scroll)

        calculate_button = Button(text="Calcola i rischi", size_hint_y=None, height=52)
        calculate_button.bind(on_press=lambda *_: self.calculate())
        self.add_widget(calculate_button)

        self.result_label = Label(
            text="",
            font_size=18,
            size_hint_y=None,
            height=190,
            text_size=(760, None),
            halign="left",
            valign="top",
        )
        self.add_widget(self.result_label)

        self.add_widget(
            Label(
                text=(
                    "Strumento educativo: non prevede guadagni e non è un consiglio "
                    "finanziario. Se qualcuno ti promette rendimenti garantiti, "
                    "è un segnale di allarme."
                ),
                size_hint_y=None,
                height=56,
                text_size=(760, None),
                halign="center",
                valign="middle",
            )
        )

        self.calculate()

    def calculate(self) -> None:
        try:
            values = {
                key: parse_number(self.inputs[key].text, label)
                for key, label, _default in FIELDS
            }
            scenario = scenario_from_gui_inputs(
                hardware_cost=values["hardware_cost"],
                power_watts=values["power_watts"],
                electricity_price_per_kwh=values["electricity_price"],
                expected_daily_reward_value=values["daily_reward"],
                pool_fee_percent=values["pool_fee"],
                downtime_days_per_year=values["downtime_days"],
            )
        except ValueError as exc:
            self.result_label.text = str(exc)
            self.result_label.color = (1, 0.35, 0.35, 1)
            return

        result = assess(scenario)
        stressed = stress_test(scenario, reward_value_change_percent=-30)
        self.result_label.text = format_assessment_it(result, stressed)
        if result.daily_operating_profit < 0:
            self.result_label.color = (1, 0.45, 0.45, 1)
        elif result.daily_operating_profit > 0:
            self.result_label.color = (0.45, 1, 0.55, 1)
        else:
            self.result_label.color = (1, 1, 1, 1)


class PrimaDiMinareApp(App):
    title = "PrimaDiMinare — rischi del mining"

    def build(self):
        return PrimaDiMinareUI()


if __name__ == "__main__":
    PrimaDiMinareApp().run()
