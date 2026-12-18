# ==============================================================================
# UNIVERSIDADE FEDERAL DA PARAÍBA (UFPB)
# Departamento de Química
#
# Nome: João Lucas de Figueiredo
# Curso: Engenharia Química
# Matrícula: 20250052657
# Disciplina: Termodinâmica Química I (Prof. Gerd Bruno da Rocha)
# Atividade: 1ª Atividade Computacional
# Data e Semestre: Dezembro de 2026 | Semestre 2026.2
#
# Ferramentas de IA utilizadas:
# Declara-se explicitamente o uso das ferramentas de Inteligência Artificial
# Gemini e Antigravity para apoio na estruturação, geração e revisão dos
# códigos em Python, bem como na organização dos resultados, tabelas e
# elaboração do relatório final.
# ==============================================================================

import os
import numpy as np
from scipy.integrate import quad
import matplotlib.pyplot as plt

# Configuração global de estilo dos gráficos
plt.rcParams["figure.dpi"] = 300
plt.rcParams["savefig.dpi"] = 300
plt.rcParams["font.size"] = 10
plt.rcParams["axes.titlesize"] = 12
plt.rcParams["axes.labelsize"] = 11

PASTA_GRAFICOS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "graficos")
os.makedirs(PASTA_GRAFICOS, exist_ok=True)

# Constante universal dos gases (CODATA / SI exato)
R = 8.314462618  # J/(mol·K)


def salvar_figura(fig, nome_arquivo):
    """Salva a figura na pasta graficos/ em PNG a 300 dpi e fecha a instância."""
    caminho = os.path.join(PASTA_GRAFICOS, nome_arquivo)
    fig.tight_layout()
    fig.savefig(caminho, dpi=300, bbox_inches="tight")
    plt.close(fig)


# ==============================================================================
# QUESTÃO 1 — MODELOS DE GÁS REAL (O2)
# ==============================================================================
def questao_1():
    print("=" * 80)
    print("QUESTÃO 1 — MODELOS DE GÁS REAL (O2)")
    print("=" * 80)

    # Parâmetros fornecidos na tabela da atividade
    a_vdw = 0.1378       # Pa·m^6/mol^2
    b_vdw = 3.183e-5     # m^3/mol

    a_diet = 2.1964      # Pa·m^6/mol^2 (valor da tabela do PDF)
    b_diet = 3.446e-5    # m^3/mol

    # --- Item (a): Coordenadas críticas e Temperatura de Boyle ---
    # Van der Waals
    Pc_vdw = a_vdw / (27.0 * b_vdw**2)
    Vc_vdw = 3.0 * b_vdw
    Tc_vdw = (8.0 * a_vdw) / (27.0 * R * b_vdw)
    Zc_vdw = (Pc_vdw * Vc_vdw) / (R * Tc_vdw)  # Analiticamente = 3/8 = 0.375
    TB_vdw = a_vdw / (b_vdw * R)

    # Dieterici
    # Expressões analíticas padrão (Wikipedia "Real gas"):
    # Pc = a / (4 * e^2 * b^2), Vc = 2*b, Tc = a / (4 * R * b), Zc = 2 / e^2
    # Temperatura de Boyle conforme fórmula explícita da tabela do PDF:
    # TB = (a / (b * R))**(2/3)
    Pc_diet = a_diet / (4.0 * (np.e**2) * (b_diet**2))
    Vc_diet = 2.0 * b_diet
    Tc_diet = a_diet / (4.0 * R * b_diet)
    Zc_diet = (Pc_diet * Vc_diet) / (R * Tc_diet)  # Analiticamente = 2 / e^2 ~ 0.27067
    TB_diet = (a_diet / (b_diet * R)) ** (2.0 / 3.0)

    print("\n--- Item (a): Propriedades Críticas e Temperatura de Boyle ---")
    print(f"Van der Waals (a = {a_vdw} Pa·m^6/mol^2, b = {b_vdw:.3e} m^3/mol):")
    print(f"  Pc = {Pc_vdw:.2f} Pa ({Pc_vdw/1e5:.4f} bar | {Pc_vdw/101325:.4f} atm)")
    print(f"  Vc = {Vc_vdw:.6e} m^3/mol ({Vc_vdw*1e3:.6f} L/mol)")
    print(f"  Tc = {Tc_vdw:.4f} K")
    print(f"  Zc = {Zc_vdw:.6f}")
    print(f"  TB = {TB_vdw:.4f} K")

    print(f"\nDieterici (a = {a_diet} Pa·m^6/mol^2, b = {b_diet:.3e} m^3/mol):")
    print(f"  Pc = {Pc_diet:.2f} Pa ({Pc_diet/1e5:.4f} bar | {Pc_diet/101325:.4f} atm)")
    print(f"  Vc = {Vc_diet:.6e} m^3/mol ({Vc_diet*1e3:.6f} L/mol)")
    print(f"  Tc = {Tc_diet:.4f} K")
    print(f"  Zc = {Zc_diet:.6f}")
    print(f"  TB = {TB_diet:.4f} K  [usando TB = (a/(b*R))^(2/3) conforme tabela]")

    # Observação física sobre a = 2.1964 para o O2 na equação de Dieterici:
    # Valores experimentais do O2: Tc = 154.58 K, Pc = 50.43 bar, Vc = 0.0734 L/mol.
    # Na literatura, o parâmetro 'a' de Dieterici para O2 é ~0.175 Pa·m^6/mol^2
    # (que daria Tc ~ 153 K e Pc ~ 49.9 bar). O valor a = 2.1964 Pa·m^6/mol^2
    # da tabela gera Tc = 1916.5 K e Pc = 626.3 bar (discrepantes em ~12,4x),
    # provavelmente oriundo de outra convenção de equação/unidades (como Redlich-Kwong,
    # onde a tem unidade Pa·m^6·K^(1/2)/mol^2, o que também explica o expoente 2/3 em TB).
    # Mantemos todos os cálculos com a = 2.1964 conforme especificado na atividade.
    print("\n[OBSERVAÇÃO FÍSICA]:")
    print("  O valor a = 2.1964 Pa·m^6/mol^2 da tabela para Dieterici gera Tc = "
          f"{Tc_diet:.2f} K e Pc = {Pc_diet/1e5:.2f} bar,")
    print("  muito acima dos valores experimentais do O2 (Tc = 154.58 K, Pc = 50.43 bar).")
    print("  Na literatura, 'a' de Dieterici para O2 é ~0.175 Pa·m^6/mol^2 (Tc ~ 153 K).")
    print("  O valor 2.1964 e o expoente 2/3 em TB são típicos de equações com dependência em T^(1/2),")
    print("  como Redlich-Kwong. Os cálculos abaixo mantêm rigorosamente o valor da tabela do PDF.")

    # --- Item (b): Isotermas P vs V ---
    def P_vdw(V, T):
        return (R * T) / (V - b_vdw) - a_vdw / (V**2)

    def P_diet(V, T):
        return ((R * T) / (V - b_diet)) * np.exp(-a_diet / (R * T * V))

    def P_ideal(V, T):
        return (R * T) / V

    # 5 isotermas para van der Waals e Gás Ideal (2 abaixo de Tc, Tc, 2 acima de Tc)
    T_iso_vdw = [120.0, 140.0, Tc_vdw, 200.0, 300.0]
    labels_vdw = [
        "120.0 K (< Tc)",
        "140.0 K (< Tc)",
        f"{Tc_vdw:.2f} K (Tc)",
        "200.0 K (> Tc)",
        "300.0 K (> Tc)",
    ]

    # Gráfico 1: Van der Waals
    V_vdw = np.linspace(1.35 * b_vdw, 0.45e-3, 1000)  # m^3/mol (até 0.45 L/mol)
    fig, ax = plt.subplots(figsize=(8, 5.5))
    for T, lbl in zip(T_iso_vdw, labels_vdw):
        P_bar = P_vdw(V_vdw, T) / 1e5
        ax.plot(V_vdw * 1e3, P_bar, linewidth=1.8, label=lbl)
    ax.plot(Vc_vdw * 1e3, Pc_vdw / 1e5, "ko", markersize=6, label="Ponto Crítico (vdW)")
    ax.set_xlim(0.04, 0.45)
    ax.set_ylim(-20, 150)
    ax.set_xlabel("Volume molar, $V_m$ (L/mol)")
    ax.set_ylabel("Pressão, $P$ (bar)")
    ax.set_title("Isotermas de $O_2$ — Modelo de van der Waals")
    ax.grid(True, linestyle="--", alpha=0.5)
    ax.legend()
    salvar_figura(fig, "q1_isotermas_vdw.png")

    # Gráfico 2: Dieterici (5 isotermas centradas em Tc_diet)
    T_iso_diet = [0.75 * Tc_diet, 0.90 * Tc_diet, Tc_diet, 1.20 * Tc_diet, 1.50 * Tc_diet]
    labels_diet = [
        f"{T_iso_diet[0]:.1f} K (< Tc)",
        f"{T_iso_diet[1]:.1f} K (< Tc)",
        f"{Tc_diet:.1f} K (Tc)",
        f"{T_iso_diet[3]:.1f} K (> Tc)",
        f"{T_iso_diet[4]:.1f} K (> Tc)",
    ]
    V_diet = np.linspace(1.25 * b_diet, 0.35e-3, 1000)  # m^3/mol
    fig, ax = plt.subplots(figsize=(8, 5.5))
    for T, lbl in zip(T_iso_diet, labels_diet):
        P_bar = P_diet(V_diet, T) / 1e5
        ax.plot(V_diet * 1e3, P_bar, linewidth=1.8, label=lbl)
    ax.plot(Vc_diet * 1e3, Pc_diet / 1e5, "ko", markersize=6, label="Ponto Crítico (Dieterici)")
    ax.set_xlim(0.04, 0.35)
    ax.set_ylim(0, 1600)
    ax.set_xlabel("Volume molar, $V_m$ (L/mol)")
    ax.set_ylabel("Pressão, $P$ (bar)")
    ax.set_title("Isotermas de $O_2$ — Modelo de Dieterici ($a = 2.1964\\ \\mathrm{Pa\\cdot m^6/mol^2}$)")
    ax.grid(True, linestyle="--", alpha=0.5)
    ax.legend()
    salvar_figura(fig, "q1_isotermas_dieterici.png")

    # Gráfico 3: Gás Ideal (mesmas 5 temperaturas de referência de vdW)
    V_id = np.linspace(0.05e-3, 0.45e-3, 1000)
    fig, ax = plt.subplots(figsize=(8, 5.5))
    for T, lbl in zip(T_iso_vdw, labels_vdw):
        P_bar = P_ideal(V_id, T) / 1e5
        ax.plot(V_id * 1e3, P_bar, linewidth=1.8, label=lbl)
    ax.set_xlim(0.05, 0.45)
    ax.set_ylim(0, 150)
    ax.set_xlabel("Volume molar, $V_m$ (L/mol)")
    ax.set_ylabel("Pressão, $P$ (bar)")
    ax.set_title("Isotermas de $O_2$ — Modelo de Gás Ideal")
    ax.grid(True, linestyle="--", alpha=0.5)
    ax.legend()
    salvar_figura(fig, "q1_isotermas_ideal.png")

    # --- Item (c): Trabalho de expansão isotérmica reversível ---
    # T = 350 K, V1 = 0.5 L = 0.5e-3 m^3, V2 = 2.0 L = 2.0e-3 m^3 (1 mol)
    T_trab = 350.0
    V1 = 0.5e-3  # m^3
    V2 = 2.0e-3  # m^3

    w_ideal = R * T_trab * np.log(V2 / V1)
    w_vdw, err_vdw = quad(lambda V: P_vdw(V, T_trab), V1, V2)
    w_diet, err_diet = quad(lambda V: P_diet(V, T_trab), V1, V2)

    diff_vdw_pct = ((w_vdw - w_ideal) / w_ideal) * 100.0
    diff_diet_pct = ((w_diet - w_ideal) / w_ideal) * 100.0

    print("\n--- Item (c): Trabalho de Expansão Isotérmica Reversível (T = 350 K, 0.5 L -> 2.0 L) ---")
    print(f"  Gás Ideal    : w = {w_ideal:.4f} J ({w_ideal/1000:.6f} kJ)")
    print(f"  van der Waals: w = {w_vdw:.4f} J ({w_vdw/1000:.6f} kJ) | Diferença vs Ideal: {diff_vdw_pct:+.4f}%")
    print(f"  Dieterici    : w = {w_diet:.4f} J ({w_diet/1000:.6f} kJ) | Diferença vs Ideal: {diff_diet_pct:+.4f}%")

    return {
        "Pc_vdw": Pc_vdw, "Vc_vdw": Vc_vdw, "Tc_vdw": Tc_vdw, "Zc_vdw": Zc_vdw, "TB_vdw": TB_vdw,
        "Pc_diet": Pc_diet, "Vc_diet": Vc_diet, "Tc_diet": Tc_diet, "Zc_diet": Zc_diet, "TB_diet": TB_diet,
        "w_ideal": w_ideal, "w_vdw": w_vdw, "w_diet": w_diet,
        "diff_vdw_pct": diff_vdw_pct, "diff_diet_pct": diff_diet_pct,
    }


# ==============================================================================
# QUESTÃO 2 — DISTRIBUIÇÃO DE VELOCIDADES DE MAXWELL-BOLTZMANN
# ==============================================================================
def maxwell_boltzmann(v, T, M):
    """Densidade de probabilidade de Maxwell-Boltzmann f(v) em s/m."""
    termo = M / (2.0 * np.pi * R * T)
    return 4.0 * np.pi * (termo ** 1.5) * (v ** 2) * np.exp(-M * (v ** 2) / (2.0 * R * T))


def questao_2():
    print("\n" + "=" * 80)
    print("QUESTÃO 2 — DISTRIBUIÇÃO DE VELOCIDADES DE MAXWELL-BOLTZMANN")
    print("=" * 80)

    M_CH4 = 0.01604  # kg/mol
    M_Ne = 0.02018   # kg/mol
    temps = [300.0, 1200.0]
    v = np.linspace(0.0, 3000.0, 1000)

    # --- Item (a): CH4 a 300 K e 1200 K ---
    fig, ax = plt.subplots(figsize=(8, 5))
    for T in temps:
        f_v = maxwell_boltzmann(v, T, M_CH4)
        v_mp = np.sqrt(2.0 * R * T / M_CH4)
        ax.plot(v, f_v, linewidth=2.0, label=f"$CH_4$ a {T:.0f} K ($v_{{mp}} = {v_mp:.1f}$ m/s)")
        ax.axvline(v_mp, linestyle=":", alpha=0.7)
    ax.set_xlabel("Velocidade molecular, $v$ (m/s)")
    ax.set_ylabel("Densidade de probabilidade, $f(v)$ (s/m)")
    ax.set_title("Distribuição de Maxwell-Boltzmann — $CH_4$ (M = 16,04 g/mol)")
    ax.grid(True, linestyle="--", alpha=0.5)
    ax.legend()
    salvar_figura(fig, "q2_mb_ch4.png")

    # --- Item (b): Ne a 300 K e 1200 K ---
    fig, ax = plt.subplots(figsize=(8, 5))
    for T in temps:
        f_v = maxwell_boltzmann(v, T, M_Ne)
        v_mp = np.sqrt(2.0 * R * T / M_Ne)
        ax.plot(v, f_v, linewidth=2.0, label=f"Ne a {T:.0f} K ($v_{{mp}} = {v_mp:.1f}$ m/s)")
        ax.axvline(v_mp, linestyle=":", alpha=0.7)
    ax.set_xlabel("Velocidade molecular, $v$ (m/s)")
    ax.set_ylabel("Densidade de probabilidade, $f(v)$ (s/m)")
    ax.set_title("Distribuição de Maxwell-Boltzmann — Neônio (M = 20,18 g/mol)")
    ax.grid(True, linestyle="--", alpha=0.5)
    ax.legend()
    salvar_figura(fig, "q2_mb_ne.png")

    # --- Itens (c), (d), (e) ---
    casos = [
        ("CH4", M_CH4, 300.0),
        ("CH4", M_CH4, 1200.0),
        ("Ne", M_Ne, 300.0),
        ("Ne", M_Ne, 1200.0),
    ]

    print("\n--- Itens (c), (d) e (e): v_mp, Normalização e Fração (v >= 650 m/s) ---")
    resultados = []
    for gas, M, T in casos:
        v_mp = np.sqrt(2.0 * R * T / M)
        integral_total, _ = quad(maxwell_boltzmann, 0.0, np.inf, args=(T, M))
        frac_650, _ = quad(maxwell_boltzmann, 650.0, np.inf, args=(T, M))
        print(f"  {gas:3s} | T = {T:6.1f} K | v_mp = {v_mp:7.2f} m/s | "
              f"Integral [0, inf) = {integral_total:.10f} | Fração (v >= 650 m/s) = {frac_650:.6f} ({frac_650*100:.2f}%)")
        resultados.append({
            "gas": gas, "M": M, "T": T, "v_mp": v_mp,
            "norm": integral_total, "frac_650": frac_650
        })
    return resultados


# ==============================================================================
# QUESTÃO 3 — AJUSTE POR MÍNIMOS QUADRADOS E ENTALPIA DO ETANO (C2H6)
# ==============================================================================
def questao_3():
    print("\n" + "=" * 80)
    print("QUESTÃO 3 — AJUSTE POR MÍNIMOS QUADRADOS E ENTALPIA DO ETANO (C2H6)")
    print("=" * 80)

    # Dados de Cp (J/mol·K) em função de T (K) para o Etano (C2H6, CAS 74-84-0)
    # Fonte: NIST Chemistry WebBook — "Constant pressure heat capacity of gas"
    # (Gurvich, Veyts, et al., 1989; p = 1 bar).
    # OBS: Os vetores T_data e Cp_data abaixo podem ser ajustados facilmente caso
    # se deseje adicionar ou atualizar pontos da tabela do NIST.
    T_data = np.array([
        100.0, 200.0, 298.15, 300.0, 400.0, 500.0, 600.0, 700.0, 800.0, 900.0,
        1000.0, 1100.0, 1200.0, 1300.0, 1400.0, 1500.0, 1600.0, 1700.0, 1800.0, 1900.0,
        2000.0, 2100.0, 2200.0, 2300.0, 2400.0, 2500.0, 2600.0, 2700.0, 2800.0, 2900.0, 3000.0
    ], dtype=float)

    Cp_data = np.array([
        35.70, 42.30, 52.49, 52.71, 65.46, 77.94, 89.19, 99.14, 107.94, 115.71,
        122.55, 128.55, 133.80, 138.39, 142.40, 145.90, 148.98, 151.67, 154.04, 156.14,
        158.00, 159.65, 161.12, 162.43, 163.61, 164.67, 165.63, 166.49, 167.28, 168.00, 168.65
    ], dtype=float)

    # --- Item (a): Gráfico de dispersão Cp vs T ---
    fig, ax = plt.subplots(figsize=(8, 5))
    ax.scatter(T_data, Cp_data, color="navy", s=35, label="Dados NIST ($C_2H_6$)")
    ax.set_xlabel("Temperatura, $T$ (K)")
    ax.set_ylabel("Capacidade calorífica, $C_p$ (J/mol·K)")
    ax.set_title("Capacidade Calorífica Molar à Pressão Constante — Etano ($C_2H_6$)")
    ax.grid(True, linestyle="--", alpha=0.5)
    ax.legend()
    salvar_figura(fig, "q3_etano_dispersao.png")

    # --- Item (b): Ajuste por mínimos quadrados matricial: b = (X^T X)^(-1) X^T Y ---
    def ajuste_polinomial_mmq(T_vec, Y_vec, grau):
        X = np.column_stack([T_vec ** k for k in range(grau + 1)])
        b = np.linalg.inv(X.T @ X) @ X.T @ Y_vec
        Y_calc = X @ b
        ss_res = np.sum((Y_vec - Y_calc) ** 2)
        ss_tot = np.sum((Y_vec - np.mean(Y_vec)) ** 2)
        R2 = 1.0 - (ss_res / ss_tot)
        return b, Y_calc, R2

    b_quad, Y_quad, R2_quad = ajuste_polinomial_mmq(T_data, Cp_data, 2)
    b_cub, Y_cub, R2_cub = ajuste_polinomial_mmq(T_data, Cp_data, 3)

    print("\n--- Item (b): Ajuste por Mínimos Quadrados (b = (X^T X)^-1 X^T Y) ---")
    print("Polinômio Quadrático: Cp(T) = b0 + b1*T + b2*T^2")
    print(f"  Coeficientes: b0 = {b_quad[0]:.6f}, b1 = {b_quad[1]:.6e}, b2 = {b_quad[2]:.6e}")
    print(f"  R^2 = {R2_quad:.8f}")

    print("\nPolinômio Cúbico: Cp(T) = b0 + b1*T + b2*T^2 + b3*T^3")
    print(f"  Coeficientes: b0 = {b_cub[0]:.6f}, b1 = {b_cub[1]:.6e}, b2 = {b_cub[2]:.6e}, b3 = {b_cub[3]:.6e}")
    print(f"  R^2 = {R2_cub:.8f}")

    melhor = "Cúbico (grau 3)" if R2_cub > R2_quad else "Quadrático (grau 2)"
    print(f"  Melhor ajuste: {melhor}")

    # Plotagem comparativa
    T_curva = np.linspace(100.0, 3000.0, 500)
    Cp_quad_curva = b_quad[0] + b_quad[1] * T_curva + b_quad[2] * (T_curva ** 2)
    Cp_cub_curva = b_cub[0] + b_cub[1] * T_curva + b_cub[2] * (T_curva ** 2) + b_cub[3] * (T_curva ** 3)

    fig, ax = plt.subplots(figsize=(8.5, 5.5))
    ax.scatter(T_data, Cp_data, color="black", s=30, zorder=5, label="Dados NIST ($C_2H_6$)")
    ax.plot(T_curva, Cp_quad_curva, "--", color="tab:blue", linewidth=2,
            label=f"Ajuste Quadrático ($R^2 = {R2_quad:.5f}$)")
    ax.plot(T_curva, Cp_cub_curva, "-", color="tab:red", linewidth=2,
            label=f"Ajuste Cúbico ($R^2 = {R2_cub:.5f}$)")
    ax.set_xlabel("Temperatura, $T$ (K)")
    ax.set_ylabel("Capacidade calorífica, $C_p$ (J/mol·K)")
    ax.set_title("Ajuste por Mínimos Quadrados de $C_p(T)$ — Etano ($C_2H_6$)")
    ax.grid(True, linestyle="--", alpha=0.5)
    ax.legend()
    salvar_figura(fig, "q3_etano_ajustes.png")

    # --- Item (c): Variação de entalpia Delta H de 100 K até 3000 K ---
    # Integração analítica do polinômio cúbico:
    # Integral(b0 + b1*T + b2*T^2 + b3*T^3) dT = b0*T + (b1/2)*T^2 + (b2/3)*T^3 + (b3/4)*T^4
    def antiderivada_cub(T):
        return (b_cub[0] * T
                + (b_cub[1] / 2.0) * (T ** 2)
                + (b_cub[2] / 3.0) * (T ** 3)
                + (b_cub[3] / 4.0) * (T ** 4))

    dH_analitico_J = antiderivada_cub(3000.0) - antiderivada_cub(100.0)
    dH_quad_J, _ = quad(lambda T: b_cub[0] + b_cub[1]*T + b_cub[2]*T**2 + b_cub[3]*T**3, 100.0, 3000.0)

    print("\n--- Item (c): Variação de Entalpia (100 K -> 3000 K) com Polinômio Cúbico ---")
    print(f"  Delta H (analítico) = {dH_analitico_J:.2f} J/mol ({dH_analitico_J/1000.0:.4f} kJ/mol)")
    print(f"  Delta H (quad)      = {dH_quad_J:.2f} J/mol ({dH_quad_J/1000.0:.4f} kJ/mol)")

    return {
        "b_quad": b_quad, "R2_quad": R2_quad,
        "b_cub": b_cub, "R2_cub": R2_cub,
        "dH_J": dH_analitico_J, "dH_kJ": dH_analitico_J / 1000.0
    }


# ==============================================================================
# QUESTÃO 4 — EQUAÇÃO DE SHOMATE E DUAS REAÇÕES QUÍMICAS
# ==============================================================================
# Parâmetros de Shomate do NIST Chemistry WebBook (M.W. Chase Jr., 1998)
# Formato: lista de faixas [(T_min, T_max, dict_params), ...]
# Onde t = T / 1000
SHOMATE_DB = {
    "CO": [
        (298.0, 1300.0, {
            "A": 25.56759, "B": 6.096130, "C": 4.054656, "D": -2.671301,
            "E": 0.131021, "F": -118.0089, "G": 227.3665, "H": -110.5271
        }),
        (1300.0, 6000.0, {
            "A": 35.15070, "B": 1.300095, "C": -0.205921, "D": 0.013550,
            "E": -3.282780, "F": -127.8375, "G": 231.7120, "H": -110.5271
        }),
    ],
    "O2": [
        (100.0, 700.0, {
            "A": 31.32234, "B": -20.23531, "C": 57.86644, "D": -36.50624,
            "E": -0.007374, "F": -8.903471, "G": 246.7945, "H": 0.0
        }),
        (700.0, 2000.0, {
            "A": 30.03235, "B": 8.772972, "C": -3.988133, "D": 0.788313,
            "E": -0.741599, "F": -11.32468, "G": 236.1663, "H": 0.0
        }),
        (2000.0, 6000.0, {
            "A": 20.91111, "B": 10.72071, "C": -2.020498, "D": 0.146449,
            "E": 9.245722, "F": 5.337651, "G": 237.6185, "H": 0.0
        }),
    ],
    "CO2": [
        (298.0, 1200.0, {
            "A": 24.99735, "B": 55.18696, "C": -33.69137, "D": 7.948387,
            "E": -0.136638, "F": -403.6075, "G": 228.2431, "H": -393.5224
        }),
        (1200.0, 6000.0, {
            "A": 58.16639, "B": 2.720074, "C": -0.492289, "D": 0.038844,
            "E": -6.447293, "F": -425.9186, "G": 263.6125, "H": -393.5224
        }),
    ],
    "H2": [
        (298.0, 1000.0, {
            "A": 33.066178, "B": -11.363417, "C": 11.432816, "D": -2.772874,
            "E": -0.158558, "F": -9.980797, "G": 172.707974, "H": 0.0
        }),
        (1000.0, 2500.0, {
            "A": 18.563083, "B": 12.257357, "C": -2.859786, "D": 0.268238,
            "E": 1.977990, "F": -1.147438, "G": 156.288133, "H": 0.0
        }),
        (2500.0, 6000.0, {
            "A": 43.413560, "B": -4.293079, "C": 1.272428, "D": -0.096876,
            "E": -20.533862, "F": -38.515158, "G": 162.081354, "H": 0.0
        }),
    ],
    "Cl2": [
        (298.0, 1000.0, {
            "A": 33.05060, "B": 12.22940, "C": -12.06510, "D": 4.385330,
            "E": -0.159494, "F": -10.83480, "G": 259.0290, "H": 0.0
        }),
        (1000.0, 3000.0, {
            "A": 42.67730, "B": -5.009570, "C": 1.904621, "D": -0.165641,
            "E": -2.098480, "F": -17.28980, "G": 269.8400, "H": 0.0
        }),
        (3000.0, 6000.0, {
            "A": -42.55350, "B": 41.68570, "C": -7.126830, "D": 0.387839,
            "E": 101.1440, "F": 132.7640, "G": 264.7860, "H": 0.0
        }),
    ],
    "HCl": [
        (298.0, 1200.0, {
            "A": 32.12392, "B": -13.45805, "C": 19.86852, "D": -6.853936,
            "E": -0.049672, "F": -101.6206, "G": 228.6866, "H": -92.31201
        }),
        (1200.0, 6000.0, {
            "A": 31.91923, "B": 3.203184, "C": -0.541539, "D": 0.035925,
            "E": -3.438525, "F": -108.0150, "G": 218.2768, "H": -92.31201
        }),
    ],
}


def obter_parametros_shomate(substancia, T):
    """Retorna o dicionário de parâmetros de Shomate válido para a temperatura T (K)."""
    faixas = SHOMATE_DB[substancia]
    for T_min, T_max, params in faixas:
        if T_min <= T <= T_max:
            return params
    # Caso esteja ligeiramente fora por arredondamento, usa a faixa mais próxima
    if T < faixas[0][0]:
        return faixas[0][2]
    return faixas[-1][2]


def shomate_cp(substancia, T_array):
    """Calcula Cp°(T) em J/(mol·K) para um escalar ou array de temperaturas."""
    T_arr = np.atleast_1d(np.asarray(T_array, dtype=float))
    res = np.zeros_like(T_arr)
    for i, T in enumerate(T_arr):
        p = obter_parametros_shomate(substancia, T)
        t = T / 1000.0
        res[i] = p["A"] + p["B"]*t + p["C"]*t**2 + p["D"]*t**3 + p["E"]/(t**2)
    return res[0] if np.ndim(T_array) == 0 else res


def shomate_H(substancia, T_array):
    """
    Calcula H°(T) = Delta_f H°(298.15 K) + [H°(T) - H°(298.15 K)] em kJ/mol.
    Pela definição de Shomate do NIST, H°(T) - H°(298.15) = A*t + B*t^2/2 + C*t^3/3 + D*t^4/4 - E/t + F - H,
    onde H = Delta_f H°(298.15 K), logo H°(T) absoluto convencional omite o '- H' final.
    """
    T_arr = np.atleast_1d(np.asarray(T_array, dtype=float))
    res = np.zeros_like(T_arr)
    for i, T in enumerate(T_arr):
        p = obter_parametros_shomate(substancia, T)
        t = T / 1000.0
        res[i] = (p["A"]*t + (p["B"]/2.0)*t**2 + (p["C"]/3.0)*t**3
                  + (p["D"]/4.0)*t**4 - p["E"]/t + p["F"])
    return res[0] if np.ndim(T_array) == 0 else res


def shomate_S(substancia, T_array):
    """Calcula S°(T) em J/(mol·K)."""
    T_arr = np.atleast_1d(np.asarray(T_array, dtype=float))
    res = np.zeros_like(T_arr)
    for i, T in enumerate(T_arr):
        p = obter_parametros_shomate(substancia, T)
        t = T / 1000.0
        res[i] = (p["A"]*np.log(t) + p["B"]*t + (p["C"]/2.0)*t**2
                  + (p["D"]/3.0)*t**3 - p["E"]/(2.0*t**2) + p["G"])
    return res[0] if np.ndim(T_array) == 0 else res


def formatar_expressao_S(substancia, T_ref=500.0):
    """Retorna string com a expressão analítica de S°(T) na faixa de T_ref."""
    p = obter_parametros_shomate(substancia, T_ref)
    return (f"S°_{substancia}(t) = {p['A']:.5f}*ln(t) + ({p['B']:.5f})*t + "
            f"({p['C']/2:.5f})*t^2 + ({p['D']/3:.5f})*t^3 - ({p['E']/2:.5f})/t^2 + {p['G']:.4f}  [J/(mol·K), t=T/1000]")


def analisar_reacao(nome, titulo, reagentes, produtos, prefixo_arq, T_grid):
    """Executa todos os cálculos e gráficos (b, c, d) para uma reação balanceada."""
    print(f"\n--- {nome}: {titulo} ---")

    def calc_comb(func, T):
        val_r = sum(nu * func(esp, T) for esp, nu in reagentes.items())
        val_p = sum(nu * func(esp, T) for esp, nu in produtos.items())
        return val_r, val_p, val_p - val_r

    # Item (b): Cp_reagentes, Cp_produtos, Delta Cp
    Cp_r, Cp_p, dCp = calc_comb(shomate_cp, T_grid)
    _, _, dCp_298 = calc_comb(shomate_cp, 298.0)

    fig, ax = plt.subplots(figsize=(8, 5))
    ax.plot(T_grid, Cp_r, label="$C_{p,\\mathrm{reagentes}}(T)$", linewidth=2)
    ax.plot(T_grid, Cp_p, label="$C_{p,\\mathrm{produtos}}(T)$", linewidth=2)
    ax.plot(T_grid, dCp, label="$\\Delta C_p(T)$", linewidth=2, linestyle="--")
    ax.axhline(0, color="gray", linewidth=0.8)
    ax.set_xlabel("Temperatura, $T$ (K)")
    ax.set_ylabel("Capacidade calorífica (J/mol·K)")
    ax.set_title(f"{nome}: $C_p$ de Reagentes, Produtos e $\\Delta C_p(T)$\n{titulo}")
    ax.grid(True, linestyle="--", alpha=0.5)
    ax.legend()
    salvar_figura(fig, f"{prefixo_arq}_cp_reacao.png")

    # Item (c): Delta H_r(T)
    _, _, dH_r = calc_comb(shomate_H, T_grid)
    _, _, dH_500 = calc_comb(shomate_H, 500.0)

    fig, ax = plt.subplots(figsize=(8, 5))
    ax.plot(T_grid, dH_r, color="tab:red", linewidth=2)
    ax.plot(500.0, dH_500, "ko", label=f"500 K: $\\Delta H_r = {dH_500:.3f}$ kJ/mol")
    ax.set_xlabel("Temperatura, $T$ (K)")
    ax.set_ylabel("$\\Delta H_r^\\circ(T)$ (kJ/mol)")
    ax.set_title(f"{nome}: Variação da Entalpia de Reação $\\Delta H_r^\\circ(T)$\n{titulo}")
    ax.grid(True, linestyle="--", alpha=0.5)
    ax.legend()
    salvar_figura(fig, f"{prefixo_arq}_dH.png")

    # Item (d): Delta S_r(T) e Delta G_r(500 K)
    _, _, dS_r = calc_comb(shomate_S, T_grid)
    _, _, dS_500 = calc_comb(shomate_S, 500.0)
    dG_500 = dH_500 - 500.0 * (dS_500 / 1000.0)  # kJ/mol

    fig, ax = plt.subplots(figsize=(8, 5))
    ax.plot(T_grid, dS_r, color="tab:purple", linewidth=2)
    ax.plot(500.0, dS_500, "ko", label=f"500 K: $\\Delta S_r = {dS_500:.3f}$ J/(mol·K)")
    ax.set_xlabel("Temperatura, $T$ (K)")
    ax.set_ylabel("$\\Delta S_r^\\circ(T)$ (J/mol·K)")
    ax.set_title(f"{nome}: Variação da Entropia de Reação $\\Delta S_r^\\circ(T)$\n{titulo}")
    ax.grid(True, linestyle="--", alpha=0.5)
    ax.legend()
    salvar_figura(fig, f"{prefixo_arq}_dS.png")

    print(f"  Delta Cp(298 K) = {dCp_298:.4f} J/(mol·K)")
    print(f"  Delta H_r(500 K) = {dH_500:.4f} kJ/mol")
    print(f"  Delta S_r(500 K) = {dS_500:.4f} J/(mol·K)")
    print(f"  Delta G_r(500 K) = {dG_500:.4f} kJ/mol")
    print("  Expressões de S°(T) (faixa de 500 K):")
    for esp in list(reagentes.keys()) + list(produtos.keys()):
        print(f"    {formatar_expressao_S(esp, 500.0)}")

    return {
        "dCp_298": dCp_298,
        "dH_500": dH_500,
        "dS_500": dS_500,
        "dG_500": dG_500,
    }


def questao_4():
    print("\n" + "=" * 80)
    print("QUESTÃO 4 — EQUAÇÃO DE SHOMATE E DUAS REAÇÕES QUÍMICAS")
    print("=" * 80)

    T_grid = np.linspace(298.15, 2500.0, 500)

    # --- Item (a): Cp vs T para cada substância das duas reações ---
    # Reação 1: CO(g) + 0.5 O2(g) -> CO2(g)
    fig, axes = plt.subplots(1, 3, figsize=(13, 4.2))
    for ax, esp, cor in zip(axes, ["CO", "O2", "CO2"], ["tab:blue", "tab:green", "tab:red"]):
        cp_vals = shomate_cp(esp, T_grid)
        ax.plot(T_grid, cp_vals, color=cor, linewidth=2)
        ax.set_title(f"$C_p^\\circ(T)$ — {esp}")
        ax.set_xlabel("Temperatura, $T$ (K)")
        ax.set_ylabel("$C_p^\\circ$ (J/mol·K)")
        ax.grid(True, linestyle="--", alpha=0.5)
    fig.suptitle("Questão 4(a) — Capacidade Calorífica (Shomate) — Substâncias da Reação 1", y=1.03)
    salvar_figura(fig, "q4_cp_substancias_r1.png")

    # Reação 2: H2(g) + Cl2(g) -> 2 HCl(g)
    fig, axes = plt.subplots(1, 3, figsize=(13, 4.2))
    for ax, esp, cor in zip(axes, ["H2", "Cl2", "HCl"], ["tab:cyan", "tab:olive", "tab:orange"]):
        cp_vals = shomate_cp(esp, T_grid)
        ax.plot(T_grid, cp_vals, color=cor, linewidth=2)
        ax.set_title(f"$C_p^\\circ(T)$ — {esp}")
        ax.set_xlabel("Temperatura, $T$ (K)")
        ax.set_ylabel("$C_p^\\circ$ (J/mol·K)")
        ax.grid(True, linestyle="--", alpha=0.5)
    fig.suptitle("Questão 4(a) — Capacidade Calorífica (Shomate) — Substâncias da Reação 2", y=1.03)
    salvar_figura(fig, "q4_cp_substancias_r2.png")

    # --- Itens (b), (c), (d) para as duas reações ---
    res_r1 = analisar_reacao(
        nome="Reação 1",
        titulo="CO(g) + 0,5 O2(g) -> CO2(g)",
        reagentes={"CO": 1.0, "O2": 0.5},
        produtos={"CO2": 1.0},
        prefixo_arq="q4_r1",
        T_grid=T_grid,
    )

    res_r2 = analisar_reacao(
        nome="Reação 2",
        titulo="H2(g) + Cl2(g) -> 2 HCl(g)",
        reagentes={"H2": 1.0, "Cl2": 1.0},
        produtos={"HCl": 2.0},
        prefixo_arq="q4_r2",
        T_grid=T_grid,
    )

    return res_r1, res_r2


# ==============================================================================
# EXECUÇÃO PRINCIPAL
# ==============================================================================
if __name__ == "__main__":
    r1 = questao_1()
    r2 = questao_2()
    r3 = questao_3()
    r4 = questao_4()
    print("\n" + "=" * 80)
    print(f"Execução concluída com sucesso! Gráficos salvos em: {PASTA_GRAFICOS}")
    print("=" * 80)
