"""Calcolatore educativo dei rischi economici del mining.

Questo modulo non prevede guadagni e non è un consiglio finanziario.
Serve a rendere espliciti i costi e a chiedersi: "che cosa deve succedere
perché questo scenario non vada in perdita?"
"""

from __future__ import annotations

import argparse
import math
from dataclasses import dataclass, replace


@dataclass(frozen=True)
class MiningScenario:
    """Dati di partenza inseriti dall'utente.

    Gli importi sono nella stessa valuta scelta dall'utente (per esempio euro).
    ``expected_daily_reward_value`` è il valore lordo stimato delle ricompense
    in un giorno di funzionamento completo, prima di commissioni e fermi.
    """

    hardware_cost: float
    power_watts: float
    electricity_price_per_kwh: float
    expected_daily_reward_value: float
    pool_fee_percent: float = 0.0
    uptime_percent: float = 100.0
    other_daily_cost: float = 0.0
    hardware_resale_value: float = 0.0
    days: int = 365

    def __post_init__(self) -> None:
        non_negative = {
            "hardware_cost": self.hardware_cost,
            "power_watts": self.power_watts,
            "electricity_price_per_kwh": self.electricity_price_per_kwh,
            "expected_daily_reward_value": self.expected_daily_reward_value,
            "other_daily_cost": self.other_daily_cost,
            "hardware_resale_value": self.hardware_resale_value,
        }
        for name, value in non_negative.items():
            if not math.isfinite(value) or value < 0:
                raise ValueError(f"{name} deve essere un numero finito e non negativo")
        for name, value in {
            "pool_fee_percent": self.pool_fee_percent,
            "uptime_percent": self.uptime_percent,
        }.items():
            if not math.isfinite(value) or not 0 <= value <= 100:
                raise ValueError(f"{name} deve essere compreso tra 0 e 100")
        if self.days <= 0:
            raise ValueError("days deve essere maggiore di zero")


@dataclass(frozen=True)
class RiskAssessment:
    daily_electricity_cost: float
    daily_reward_net: float
    daily_operating_profit: float
    total_operating_profit: float
    net_profit_including_hardware: float
    break_even_daily_reward_value: float | None
    payback_days: float | None


def assess(scenario: MiningScenario) -> RiskAssessment:
    """Calcola costi, pareggio e recupero dell'investimento hardware."""

    uptime = scenario.uptime_percent / 100
    reward_after_pool_fee = 1 - scenario.pool_fee_percent / 100

    daily_electricity_cost = (
        scenario.power_watts / 1000
        * 24
        * scenario.electricity_price_per_kwh
        * uptime
    )
    daily_reward_net = (
        scenario.expected_daily_reward_value * uptime * reward_after_pool_fee
    )
    daily_operating_profit = (
        daily_reward_net - daily_electricity_cost - scenario.other_daily_cost
    )
    total_operating_profit = daily_operating_profit * scenario.days
    net_profit_including_hardware = (
        total_operating_profit
        - scenario.hardware_cost
        + scenario.hardware_resale_value
    )

    reward_factor = uptime * reward_after_pool_fee
    if reward_factor > 0:
        break_even_daily_reward_value = (
            daily_electricity_cost + scenario.other_daily_cost
        ) / reward_factor
    else:
        break_even_daily_reward_value = None

    amount_to_recover = scenario.hardware_cost - scenario.hardware_resale_value
    if amount_to_recover <= 0:
        payback_days = 0.0
    elif daily_operating_profit > 0:
        payback_days = amount_to_recover / daily_operating_profit
    else:
        payback_days = None

    return RiskAssessment(
        daily_electricity_cost=daily_electricity_cost,
        daily_reward_net=daily_reward_net,
        daily_operating_profit=daily_operating_profit,
        total_operating_profit=total_operating_profit,
        net_profit_including_hardware=net_profit_including_hardware,
        break_even_daily_reward_value=break_even_daily_reward_value,
        payback_days=payback_days,
    )


def stress_test(
    scenario: MiningScenario,
    *,
    reward_value_change_percent: float = 0.0,
    electricity_price_change_percent: float = 0.0,
) -> RiskAssessment:
    """Valuta uno scenario sfavorevole, per esempio ricompense -30%.

    Una variazione negativa del valore delle ricompense può rappresentare,
    in modo semplificato, un calo di prezzo, un aumento di difficoltà o
    entrambi. Non è una previsione.
    """

    if reward_value_change_percent < -100:
        raise ValueError("reward_value_change_percent non può essere inferiore a -100")
    if electricity_price_change_percent < -100:
        raise ValueError(
            "electricity_price_change_percent non può essere inferiore a -100"
        )

    stressed = replace(
        scenario,
        expected_daily_reward_value=scenario.expected_daily_reward_value
        * (1 + reward_value_change_percent / 100),
        electricity_price_per_kwh=scenario.electricity_price_per_kwh
        * (1 + electricity_price_change_percent / 100),
    )
    return assess(stressed)


def scenario_from_gui_inputs(
    *,
    hardware_cost: float,
    power_watts: float,
    electricity_price_per_kwh: float,
    expected_daily_reward_value: float,
    pool_fee_percent: float = 0.0,
    downtime_days_per_year: float = 0.0,
) -> MiningScenario:
    """Crea uno scenario dai campi semplici mostrati nell'interfaccia."""

    if not math.isfinite(downtime_days_per_year) or not (
        0 <= downtime_days_per_year <= 365
    ):
        raise ValueError("I giorni di fermo all'anno devono essere tra 0 e 365")
    uptime_percent = (365 - downtime_days_per_year) / 365 * 100
    return MiningScenario(
        hardware_cost=hardware_cost,
        power_watts=power_watts,
        electricity_price_per_kwh=electricity_price_per_kwh,
        expected_daily_reward_value=expected_daily_reward_value,
        pool_fee_percent=pool_fee_percent,
        uptime_percent=uptime_percent,
    )


def format_euro_it(value: float) -> str:
    """Formatta un importo in euro con virgola decimale."""

    formatted = f"{value:,.2f}"
    formatted = formatted.replace(",", " ").replace(".", ",")
    return f"{formatted} €"


def format_assessment_it(
    result: RiskAssessment, stressed: RiskAssessment
) -> str:
    """Testo dei risultati mostrato dalla GUI."""

    if result.break_even_daily_reward_value is None:
        break_even = "irraggiungibile con questi dati"
    else:
        break_even = format_euro_it(result.break_even_daily_reward_value) + " al giorno"
    if result.payback_days is None:
        payback = "non recuperato in questo scenario"
    else:
        payback = f"circa {result.payback_days:,.0f} giorni".replace(",", " ")

    return "\n".join(
        [
            f"Costo elettrico giornaliero: {format_euro_it(result.daily_electricity_cost)}",
            f"Ricompense nette giornaliere: {format_euro_it(result.daily_reward_net)}",
            f"Risultato operativo giornaliero: {format_euro_it(result.daily_operating_profit)}",
            f"Pareggio operativo: ricompense lorde di almeno {break_even}",
            f"Recupero del costo hardware: {payback}",
            "Scenario di stress, ricompense -30%: "
            f"{format_euro_it(stressed.daily_operating_profit)} al giorno",
        ]
    )


def _format_money(value: float) -> str:
    return f"{value:,.2f}"


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Valuta i costi e il punto di pareggio di uno scenario di mining."
    )
    parser.add_argument("--hardware-cost", type=float, required=True)
    parser.add_argument("--power-watts", type=float, required=True)
    parser.add_argument("--electricity-price", type=float, required=True)
    parser.add_argument("--daily-reward-value", type=float, required=True)
    parser.add_argument("--pool-fee-percent", type=float, default=0.0)
    parser.add_argument("--uptime-percent", type=float, default=100.0)
    parser.add_argument("--other-daily-cost", type=float, default=0.0)
    parser.add_argument("--hardware-resale-value", type=float, default=0.0)
    parser.add_argument("--days", type=int, default=365)
    args = parser.parse_args()

    scenario = MiningScenario(
        hardware_cost=args.hardware_cost,
        power_watts=args.power_watts,
        electricity_price_per_kwh=args.electricity_price,
        expected_daily_reward_value=args.daily_reward_value,
        pool_fee_percent=args.pool_fee_percent,
        uptime_percent=args.uptime_percent,
        other_daily_cost=args.other_daily_cost,
        hardware_resale_value=args.hardware_resale_value,
        days=args.days,
    )
    result = assess(scenario)
    stressed = stress_test(scenario, reward_value_change_percent=-30)

    print("Valutazione educativa — non è una previsione né un consiglio finanziario")
    print(f"Costo elettrico giornaliero: {_format_money(result.daily_electricity_cost)}")
    print(f"Ricompense nette giornaliere: {_format_money(result.daily_reward_net)}")
    print(f"Risultato operativo giornaliero: {_format_money(result.daily_operating_profit)}")
    if result.break_even_daily_reward_value is None:
        print("Punto di pareggio: irraggiungibile con questi dati")
    else:
        print(
            "Valore lordo giornaliero necessario per il pareggio operativo: "
            f"{_format_money(result.break_even_daily_reward_value)}"
        )
    if result.payback_days is None:
        print("Recupero del costo hardware: non raggiunto in questo scenario")
    else:
        print(f"Recupero stimato del costo hardware: {result.payback_days:,.0f} giorni")
    print(
        f"Risultato netto su {scenario.days} giorni, hardware incluso: "
        f"{_format_money(result.net_profit_including_hardware)}"
    )
    print(
        "Scenario di stress con ricompense -30%: risultato operativo giornaliero "
        f"{_format_money(stressed.daily_operating_profit)}"
    )


if __name__ == "__main__":
    main()
