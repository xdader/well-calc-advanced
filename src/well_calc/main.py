"""Инженерный калькулятор технологического режима (вариант Б)."""
from well_calc import config

def input_number(prompt: str, lo: float, hi: float) -> float:
    """Числовой ввод в диапазоне [lo; hi] с защитой от ошибок."""
    while True:
        raw = input(prompt).strip().replace(",", ".")
        try:
            value = float(raw)
        except ValueError:
            print(f"'{raw}' не число. Повторите.")
            continue
        if lo <= value <= hi:
            return value
        print(f"Значение должно быть в диапазоне [{lo}; {hi}].")

def calc_q_oil(q_liq: float, w_cut: float) -> float:
 return q_liq * (1 - w_cut)

def calc_q_water(q_liq: float, w_cut: float) -> float:
 return q_liq * w_cut

def calc_rho_mix(w_cut: float) -> float:
 return config.OIL_DENSITY * (1 - w_cut) + config.WATER_DENSITY * w_cut

def calc_p_hydro(rho_mix: float, depth: float) -> float:
 return rho_mix * config.G * depth / config.PA_TO_MPA

def calc_drawdown(p_res: float, p_bhp: float) -> float:
 return p_res - p_bhp

def main() -> None:
    print("ИНЖЕНЕРНЫЙ КАЛЬКУЛЯТОР ТЕХНОЛОГИЧЕСКОГО РЕЖИМА")
    print("=" * 52)

    q_liq = input_number("Дебит жидкости Qж, м³/сут: ", 0.0, 1000.0)
    w_pct = input_number("Обводнённость, %: ", 0.0, 100.0)
    depth = input_number("Глубина скважины H, м: ", 0.0, 5000.0)
    p_res = input_number("Пластовое давление Pпл, МПа: ", 0.0, 100.0)
    p_bhp = input_number("Забойное давление Pзаб, МПа: ", 0.0, 100.0)

    w_cut = w_pct / 100.0 # % -> доли ед.
    q_oil = calc_q_oil(q_liq, w_cut)
    q_water = calc_q_water(q_liq, w_cut)
    rho_mix = calc_rho_mix(w_cut)
    p_hydro = calc_p_hydro(rho_mix, depth)
    drawdown = calc_drawdown(p_res, p_bhp)

    print()
    print("СВОДКА РАСЧЁТА")
    print("-" * 52)
    print(f"{'Показатель':<28}{'Значение':>14}")
    print("-" * 52)
    print(f"{'Дебит нефти':<28}{q_oil:>12.2f} м³/сут")
    print(f"{'Дебит воды':<28}{q_water:>12.2f} м³/сут")
    print(f"{'Плотность смеси':<28}{rho_mix:>12.1f} кг/м³")
    print(f"{'Забойное (гидрост.) давление':<28}{p_hydro:>12.2f} МПа")
    print(f"{'Депрессия на пласт':<28}{drawdown:>12.2f} МПа")

    if drawdown < 0:
        print("(!) Забойное давление выше пластового — вероятно фонтанирование.")
    else:
        productivity = q_liq / drawdown
    print(f"{'Коэфф. продуктивности J':<28}{productivity:>12.3f} м³/(сут·МПа)")

if __name__ == "__main__":
    main()
