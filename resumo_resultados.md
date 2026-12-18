# Resumo dos Resultados — 1ª Atividade Computacional de Termodinâmica Química I

**Universidade Federal da Paraíba (UFPB) — Departamento de Química**
- **Aluno:** João Lucas de Figueiredo
- **Curso:** Engenharia Química | **Matrícula:** 20250052657
- **Disciplina:** Termodinâmica Química I — Prof. Gerd Bruno da Rocha
- **Data / Semestre:** Dezembro de 2026 | Semestre 2026.2
- **Script principal:** `joao_lucas_atividade_computacional.py`

---

## Questão 1 — Modelos de Gás Real ($\text{O}_2$)

Constante universal dos gases: $R = 8{,}314462618\ \mathrm{J/(mol\cdot K)}$.

### a) Coordenadas Críticas e Temperatura de Boyle

| Propriedade | Expressão (van der Waals) | Valor (van der Waals) | Expressão (Dieterici) | Valor (Dieterici) |
| :--- | :---: | :---: | :---: | :---: |
| $P_c$ | $\dfrac{a}{27b^2}$ | $50{,}3747\ \mathrm{bar}$ ($49{,}7159\ \mathrm{atm}$) | $\dfrac{a}{4e^2 b^2}$ | $625{,}7948\ \mathrm{bar}$ ($617{,}6114\ \mathrm{atm}$) |
| $V_c$ | $3b$ | $0{,}095490\ \mathrm{L/mol}$ ($9{,}5490\times 10^{-5}\ \mathrm{m^3/mol}$) | $2b$ | $0{,}068920\ \mathrm{L/mol}$ ($6{,}8920\times 10^{-5}\ \mathrm{m^3/mol}$) |
| $T_c$ | $\dfrac{8a}{27Rb}$ | $154{,}2782\ \mathrm{K}$ | $\dfrac{a}{4Rb}$ | $1916{,}4698\ \mathrm{K}$ |
| $Z_c$ | $\dfrac{3}{8}$ | $0{,}375000$ | $\dfrac{2}{e^2}$ | $0{,}270671$ |
| $T_B$ | $\dfrac{a}{bR}$ | $520{,}6890\ \mathrm{K}$ | $\left(\dfrac{a}{bR}\right)^{2/3}$ | $388{,}7836\ \mathrm{K}$ |

> **Observação física sobre o parâmetro de Dieterici ($a = 2{,}1964\ \mathrm{Pa\cdot m^6/mol^2}$):**
> Os dados experimentais do $\text{O}_2$ são $T_c = 154{,}58\ \mathrm{K}$ e $P_c = 50{,}43\ \mathrm{bar}$. Enquanto o modelo de van der Waals reproduz com excelente precisão esses valores ($T_c = 154{,}28\ \mathrm{K}$, $P_c = 50{,}37\ \mathrm{bar}$), o valor $a = 2{,}1964\ \mathrm{Pa\cdot m^6/mol^2}$ fornecido na tabela para Dieterici gera $T_c = 1916{,}47\ \mathrm{K}$ e $P_c = 625{,}79\ \mathrm{bar}$ ($\sim 12{,}4\times$ acima do experimental). Na literatura, o parâmetro $a$ de Dieterici para $\text{O}_2$ é próximo de $0{,}175\ \mathrm{Pa\cdot m^6/mol^2}$ ($T_c \approx 153\ \mathrm{K}$). O valor $2{,}1964$ (e o expoente $2/3$ na fórmula de $T_B$) é característico de equações com dependência em $T^{1/2}$, como a equação de Redlich-Kwong. Todos os cálculos foram mantidos com o valor da tabela conforme solicitado.

### b) Isotermas $P \times V_m$
Foram gerados três gráficos separados em `graficos/` (300 dpi) contendo 5 isotermas cada (duas abaixo de $T_c$, uma em $T_c$ e duas acima de $T_c$):
- `graficos/q1_isotermas_vdw.png` ($120\ \mathrm{K},\ 140\ \mathrm{K},\ 154{,}28\ \mathrm{K},\ 200\ \mathrm{K},\ 300\ \mathrm{K}$)
- `graficos/q1_isotermas_dieterici.png` ($1437{,}4\ \mathrm{K},\ 1724{,}8\ \mathrm{K},\ 1916{,}5\ \mathrm{K},\ 2299{,}8\ \mathrm{K},\ 2874{,}7\ \mathrm{K}$)
- `graficos/q1_isotermas_ideal.png` (mesmas 5 temperaturas de referência do van der Waals)

### c) Trabalho de Expansão Isotérmica Reversível ($T = 350\ \mathrm{K}$, $V_1 = 0{,}5\ \mathrm{L} \to V_2 = 2{,}0\ \mathrm{L}$, $1\ \mathrm{mol}$)

$$w = \int_{V_1}^{V_2} P(V, T)\, dV$$

| Modelo | Trabalho $w$ (J) | Trabalho $w$ (kJ) | Diferença vs. Gás Ideal (%) |
| :--- | :---: | :---: | :---: |
| Gás Ideal ($RT\ln(V_2/V_1)$) | $4034{,}2024$ | $4{,}034202$ | — |
| van der Waals | $3972{,}2303$ | $3{,}972230$ | $-1{,}5362\%$ |
| Dieterici (tabela) | $1936{,}0601$ | $1{,}936060$ | $-52{,}0089\%$ |

No modelo de van der Waals, o trabalho realizado é ligeiramente menor ($-1{,}54\%$) que o do gás ideal devido à predominância das forças atrativas intermoleculares ($-a/V^2$), que reduzem a pressão exercida sobre as paredes durante a expansão. No modelo de Dieterici com o parâmetro $a = 2{,}1964$, o termo exponencial atrativo $\exp(-a/RTV)$ domina fortemente a $350\ \mathrm{K}$ (muito abaixo de $T_c = 1916{,}5\ \mathrm{K}$), reduzindo significativamente a pressão e o trabalho.

---

## Questão 2 — Distribuição de Velocidades de Maxwell-Boltzmann

Função densidade de probabilidade:
$$f(v) = 4\pi \left(\frac{M}{2\pi R T}\right)^{3/2} v^2 \exp\left(-\frac{M v^2}{2 R T}\right)$$

Massas molares: $M(\text{CH}_4) = 0{,}01604\ \mathrm{kg/mol}$ e $M(\text{Ne}) = 0{,}02018\ \mathrm{kg/mol}$.

### a) e b) Gráficos
- `graficos/q2_mb_ch4.png`: $\text{CH}_4$ a $300\ \mathrm{K}$ e $1200\ \mathrm{K}$ ($0$ a $3000\ \mathrm{m/s}$).
- `graficos/q2_mb_ne.png`: $\text{Ne}$ a $300\ \mathrm{K}$ e $1200\ \mathrm{K}$ ($0$ a $3000\ \mathrm{m/s}$).

### c), d) e e) Velocidade Mais Provável ($v_{mp}$), Normalização e Fração com $v \ge 650\ \mathrm{m/s}$

| Gás | $M$ (kg/mol) | $T$ (K) | $v_{mp} = \sqrt{\frac{2RT}{M}}$ (m/s) | $\int_0^\infty f(v)\,dv$ | Fração ($v \ge 650\ \mathrm{m/s}$) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| $\text{CH}_4$ | $0{,}01604$ | $300$ | $557{,}69$ | $1{,}0000000000$ | $0{,}437361$ ($43{,}74\%$) |
| $\text{CH}_4$ | $0{,}01604$ | $1200$ | $1115{,}37$ | $1{,}0000000000$ | $0{,}878078$ ($87{,}81\%$) |
| $\text{Ne}$ | $0{,}02018$ | $300$ | $497{,}20$ | $1{,}0000000000$ | $0{,}331533$ ($33{,}15\%$) |
| $\text{Ne}$ | $0{,}02018$ | $1200$ | $994{,}40$ | $1{,}0000000000$ | $0{,}836382$ ($83{,}64\%$) |

**Análise Teórica:**
1. **Efeito do aumento da temperatura (mesmo gás):** Como $v_{mp} \propto \sqrt{T}$, quadruplicar a temperatura ($300\ \mathrm{K} \to 1200\ \mathrm{K}$) dobra exatamente $v_{mp}$ ($557{,}69 \to 1115{,}37\ \mathrm{m/s}$ no $\text{CH}_4$; $497{,}20 \to 994{,}40\ \mathrm{m/s}$ no $\text{Ne}$). Além disso, a curva se alarga e seu pico diminui (conservando a área unitária), deslocando uma fração muito maior de moléculas para velocidades acima de $650\ \mathrm{m/s}$ ($43{,}74\% \to 87{,}81\%$ no $\text{CH}_4$).
2. **Efeito da massa molar (mesma temperatura):** Como $v_{mp} \propto 1/\sqrt{M}$, o gás mais leve ($\text{CH}_4$, $16{,}04\ \mathrm{g/mol}$) possui $v_{mp}$ maior e curva mais espalhada que o gás mais pesado ($\text{Ne}$, $20{,}18\ \mathrm{g/mol}$) na mesma temperatura. Consequentemente, a fração de moléculas com $v \ge 650\ \mathrm{m/s}$ é sempre maior para o $\text{CH}_4$ ($43{,}74\%$ vs. $33{,}15\%$ a $300\ \mathrm{K}$).
3. **Normalização:** A integração numérica via `scipy.integrate.quad` de $0$ a $\infty$ resultou em $1{,}0000000000$ para todos os casos, confirmando que $f(v)$ é uma função densidade de probabilidade devidamente normalizada.

---

## Questão 3 — Ajuste por Mínimos Quadrados e Entalpia do Etano ($\text{C}_2\text{H}_6$)

Dados de $C_p(T)$ de $100\ \mathrm{K}$ a $3000\ \mathrm{K}$ obtidos do NIST Chemistry WebBook (CAS 74-84-0, 31 pontos).

### a) e b) Ajuste Polinomial por Mínimos Quadrados Matricial
Utilizando $\mathbf{b} = (\mathbf{X}^T \mathbf{X})^{-1} \mathbf{X}^T \mathbf{Y}$:

| Modelo | Equação Ajustada ($C_p$ em J/mol·K) | $R^2$ |
| :--- | :--- | :---: |
| **Quadrático (grau 2)** | $C_p(T) = 25{,}385500 + 1{,}149354\times 10^{-1} T - 2{,}323764\times 10^{-5} T^2$ | $0{,}99120098$ |
| **Cúbico (grau 3)** | $C_p(T) = 14{,}121983 + 1{,}561952\times 10^{-1} T - 5{,}619911\times 10^{-5} T^2 + 7{,}110809\times 10^{-9} T^3$ | $0{,}99843603$ |

- **Melhor ajuste:** O **polinômio cúbico (grau 3)**, pois apresenta maior coeficiente de determinação ($R^2 = 0{,}99844$ vs. $0{,}99120$) e acompanha melhor a curvatura assintótica de $C_p$ em altas temperaturas (gráficos: `graficos/q3_etano_dispersao.png` e `graficos/q3_etano_ajustes.png`).

### c) Variação de Entalpia ($\Delta H$) de $100\ \mathrm{K}$ a $3000\ \mathrm{K}$
Integrando o polinômio cúbico:
$$\Delta H = \int_{100}^{3000} C_p(T)\, dT = \left[b_0 T + \frac{b_1}{2}T^2 + \frac{b_2}{3}T^3 + \frac{b_3}{4}T^4\right]_{100}^{3000}$$

- $\Delta H = 381\,271{,}68\ \mathrm{J/mol} = \mathbf{381{,}2717\ \mathrm{kJ/mol}}$

---

## Questão 4 — Equação de Shomate e Duas Reações Químicas

Equações de Shomate do NIST ($t = T / 1000$):
- $C_p^\circ(t) = A + Bt + Ct^2 + Dt^3 + \dfrac{E}{t^2}$ ($\mathrm{J/mol\cdot K}$)
- $H^\circ(t) = At + \dfrac{Bt^2}{2} + \dfrac{Ct^3}{3} + \dfrac{Dt^4}{4} - \dfrac{E}{t} + F$ ($\mathrm{kJ/mol}$, referenciado a $\Delta_f H^\circ_{298{,}15}$)
- $S^\circ(t) = A\ln(t) + Bt + \dfrac{Ct^2}{2} + \dfrac{Dt^3}{3} - \dfrac{E}{2t^2} + G$ ($\mathrm{J/mol\cdot K}$)

**Reações Balanceadas Escolhidas:**
1. **Reação 1:** $\mathrm{CO(g)} + 0{,}5\,\mathrm{O_2(g)} \longrightarrow \mathrm{CO_2(g)}$
2. **Reação 2:** $\mathrm{H_2(g)} + \mathrm{Cl_2(g)} \longrightarrow 2\,\mathrm{HCl(g)}$

### Resultados Termodinâmicos das Reações

| Grandeza | Reação 1 ($\mathrm{CO} + 0{,}5\mathrm{O_2} \to \mathrm{CO_2}$) | Reação 2 ($\mathrm{H_2} + \mathrm{Cl_2} \to 2\mathrm{HCl}$) |
| :--- | :---: | :---: |
| $\Delta C_p^\circ(298\ \mathrm{K})$ | $-6{,}7171\ \mathrm{J/(mol\cdot K)}$ | $-4{,}5057\ \mathrm{J/(mol\cdot K)}$ |
| $\Delta H_r^\circ(500\ \mathrm{K})$ | $-283{,}6607\ \mathrm{kJ/mol}$ | $-185{,}8276\ \mathrm{kJ/mol}$ |
| $\Delta S_r^\circ(500\ \mathrm{K})$ | $-88{,}2696\ \mathrm{J/(mol\cdot K)}$ | $+17{,}0110\ \mathrm{J/(mol\cdot K)}$ |
| $\Delta G_r^\circ(500\ \mathrm{K}) = \Delta H_r - 500\,\Delta S_r$ | $-239{,}5259\ \mathrm{kJ/mol}$ | $-194{,}3331\ \mathrm{kJ/mol}$ |

**Gráficos gerados em `graficos/`:**
- Substâncias individuais: `q4_cp_substancias_r1.png`, `q4_cp_substancias_r2.png`
- Reação 1: `q4_r1_cp_reacao.png`, `q4_r1_dH.png`, `q4_r1_dS.png`
- Reação 2: `q4_r2_cp_reacao.png`, `q4_r2_dH.png`, `q4_r2_dS.png`

---

## Declaração de Uso de Inteligência Artificial

> *(Texto pronto para copiar para o relatório em Word)*
>
> Para a realização desta 1ª Atividade Computacional de Termodinâmica Química I, foram utilizadas as ferramentas de Inteligência Artificial **Gemini** e **Antigravity** como apoio técnico e computacional. Especificamente, essas ferramentas auxiliaram na estruturação modular do código em Python (`joao_lucas_atividade_computacional.py`), na implementação das rotinas de cálculo numérico com `numpy` e `scipy.integrate.quad`, na geração e padronização estética dos gráficos com `matplotlib`, na consulta e conferência dos parâmetros termoquímicos da literatura (NIST Chemistry WebBook) e na organização dos resultados, tabelas e formatação do relatório final. Todos os equacionamentos termodinâmicos, unidades, resultados numéricos e interpretações físicas foram devidamente verificados e validados pelo autor.
