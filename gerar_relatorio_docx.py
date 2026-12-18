# Script auxiliar para gerar o relatório final em Word (.docx)
# usando python-docx e os gráficos gerados pelo script principal.

import os
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
GRAFICOS_DIR = os.path.join(BASE_DIR, "graficos")
SAIDA_DOCX = os.path.join(BASE_DIR, "joao_lucas_relatorio_atividade_computacional.docx")


def add_heading_styled(doc, text, level=1):
    h = doc.add_heading(text, level=level)
    for run in h.runs:
        run.font.name = "Calibri"
        run.font.color.rgb = RGBColor(0x1B, 0x36, 0x5D)
    return h


def add_table(doc, headers, rows):
    table = doc.add_table(rows=1 + len(rows), cols=len(headers))
    table.style = "Light Grid Accent 1"
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    hdr_cells = table.rows[0].cells
    for i, h in enumerate(headers):
        hdr_cells[i].text = h
        for p in hdr_cells[i].paragraphs:
            for r in p.runs:
                r.bold = True
                r.font.size = Pt(9.5)
    for row_idx, row_data in enumerate(rows):
        row_cells = table.rows[row_idx + 1].cells
        for col_idx, val in enumerate(row_data):
            row_cells[col_idx].text = str(val)
            for p in row_cells[col_idx].paragraphs:
                for r in p.runs:
                    r.font.size = Pt(9.5)
    doc.add_paragraph()


def add_figure(doc, filename, caption, width=5.8):
    path = os.path.join(GRAFICOS_DIR, filename)
    if os.path.exists(path):
        p_img = doc.add_paragraph()
        p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
        run = p_img.add_run()
        run.add_picture(path, width=Inches(width))
        p_cap = doc.add_paragraph(caption)
        p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
        for r in p_cap.runs:
            r.italic = True
            r.font.size = Pt(9)


def main():
    doc = Document()
    style = doc.styles["Normal"]
    style.font.name = "Calibri"
    style.font.size = Pt(11)

    # --- CAPA / CABEÇALHO ---
    p_inst = doc.add_paragraph()
    p_inst.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r1 = p_inst.add_run("UNIVERSIDADE FEDERAL DA PARAÍBA (UFPB)\nDepartamento de Química\n")
    r1.bold = True
    r1.font.size = Pt(14)
    r1.font.color.rgb = RGBColor(0x1B, 0x36, 0x5D)

    p_title = doc.add_paragraph()
    p_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r2 = p_title.add_run("\n1ª Atividade Computacional — Termodinâmica Química I\n")
    r2.bold = True
    r2.font.size = Pt(16)

    info = [
        ("Aluno:", "João Lucas de Figueiredo"),
        ("Curso:", "Engenharia Química"),
        ("Matrícula:", "20250052657"),
        ("Disciplina:", "Termodinâmica Química I"),
        ("Professor:", "Prof. Gerd Bruno da Rocha"),
        ("Data e Semestre:", "Dezembro de 2026 | Semestre 2026.2"),
        ("Arquivo de Código:", "joao_lucas_atividade_computacional.py"),
    ]
    add_table(doc, ["Campo", "Informação"], info)
    doc.add_page_break()

    # --- QUESTÃO 1 ---
    add_heading_styled(doc, "1. Modelos de Gás Real (O₂)", level=1)
    doc.add_paragraph(
        "Nesta questão foram analisadas as equações de estado de van der Waals e de Dieterici "
        "para 1 mol de gás oxigênio (O₂), utilizando R = 8,314462618 J/(mol·K) e os parâmetros "
        "fornecidos na atividade: van der Waals (a = 0,1378 Pa·m⁶/mol², b = 3,183×10⁻⁵ m³/mol) "
        "e Dieterici (a = 2,1964 Pa·m⁶/mol², b = 3,446×10⁻⁵ m³/mol)."
    )

    add_heading_styled(doc, "1.a) Coordenadas Críticas e Temperatura de Boyle", level=2)
    doc.add_paragraph(
        "As expressões analíticas utilizadas foram:\n"
        "• van der Waals: Pc = a/(27b²), Vc = 3b, Tc = 8a/(27Rb), Zc = 3/8, TB = a/(bR).\n"
        "• Dieterici: Pc = a/(4e²b²), Vc = 2b, Tc = a/(4Rb), Zc = 2/e², TB = (a/(bR))^(2/3) (conforme tabela da atividade)."
    )
    add_table(
        doc,
        ["Propriedade", "van der Waals", "Dieterici (tabela)"],
        [
            ["Pc", "50,3747 bar (49,7159 atm)", "625,7948 bar (617,6114 atm)"],
            ["Vc", "0,095490 L/mol (9,549×10⁻⁵ m³/mol)", "0,068920 L/mol (6,892×10⁻⁵ m³/mol)"],
            ["Tc", "154,2782 K", "1916,4698 K"],
            ["Zc", "0,375000", "0,270671"],
            ["TB", "520,6890 K", "388,7836 K"],
        ],
    )
    doc.add_paragraph(
        "Observação física: Os valores experimentais do O₂ são Tc = 154,58 K e Pc = 50,43 bar. "
        "O modelo de van der Waals reproduz esses dados com grande exatidão. Já o parâmetro "
        "a = 2,1964 Pa·m⁶/mol² atribuído a Dieterici na tabela gera Tc = 1916,47 K e Pc = 625,79 bar "
        "(~12,4 vezes acima do valor experimental; na literatura, a de Dieterici para O₂ é ~0,175 Pa·m⁶/mol²). "
        "Esse valor numérico e o expoente 2/3 em TB são característicos de equações com dependência em T^(1/2), "
        "como Redlich-Kwong. Os cálculos foram mantidos com o valor da tabela conforme especificado."
    )

    add_heading_styled(doc, "1.b) Isotermas P × Vm", level=2)
    doc.add_paragraph(
        "Foram plotadas 5 isotermas para cada modelo (duas abaixo de Tc, uma em Tc e duas acima de Tc):"
    )
    add_figure(doc, "q1_isotermas_vdw.png", "Figura 1: Isotermas de O₂ pelo modelo de van der Waals.")
    add_figure(doc, "q1_isotermas_dieterici.png", "Figura 2: Isotermas de O₂ pelo modelo de Dieterici.")
    add_figure(doc, "q1_isotermas_ideal.png", "Figura 3: Isotermas de O₂ pelo modelo de Gás Ideal.")

    add_heading_styled(doc, "1.c) Trabalho de Expansão Isotérmica Reversível (T = 350 K, 0,5 L → 2,0 L)", level=2)
    doc.add_paragraph("Calculou-se w = ∫ P dV entre V₁ = 0,5×10⁻³ m³ e V₂ = 2,0×10⁻³ m³ via scipy.integrate.quad:")
    add_table(
        doc,
        ["Modelo", "Trabalho w (J)", "Trabalho w (kJ)", "Diferença vs. Gás Ideal (%)"],
        [
            ["Gás Ideal (RT ln(V₂/V₁))", "4034,2024", "4,034202", "—"],
            ["van der Waals", "3972,2303", "3,972230", "-1,5362%"],
            ["Dieterici (tabela)", "1936,0601", "1,936060", "-52,0089%"],
        ],
    )
    doc.add_paragraph(
        "No modelo de van der Waals, o trabalho realizado é 1,54% menor que o do gás ideal devido às "
        "atrações intermoleculares (-a/V²), que reduzem a pressão efetiva durante a expansão. No modelo de "
        "Dieterici com a = 2,1964, a 350 K o gás encontra-se muito abaixo de sua Tc calculada (1916,5 K), "
        "fazendo com que o termo exponencial atenuador reduza acentuadamente a pressão e o trabalho."
    )

    # --- QUESTÃO 2 ---
    add_heading_styled(doc, "2. Distribuição de Velocidades de Maxwell-Boltzmann", level=1)
    doc.add_paragraph(
        "Utilizou-se a distribuição f(v) = 4π [M/(2πRT)]^(3/2) v² exp(-Mv²/(2RT)) para 1 mol de CH₄ "
        "(M = 0,01604 kg/mol) e 1 mol de Ne (M = 0,02018 kg/mol) nas temperaturas de 300 K e 1200 K."
    )
    add_figure(doc, "q2_mb_ch4.png", "Figura 4: Distribuição de Maxwell-Boltzmann para o CH₄ a 300 K e 1200 K.")
    add_figure(doc, "q2_mb_ne.png", "Figura 5: Distribuição de Maxwell-Boltzmann para o Ne a 300 K e 1200 K.")

    add_heading_styled(doc, "2.c, 2.d, 2.e) Velocidade Mais Provável, Normalização e Fração (v ≥ 650 m/s)", level=2)
    add_table(
        doc,
        ["Gás", "M (kg/mol)", "T (K)", "v_mp (m/s)", "Integral [0, ∞)", "Fração (v ≥ 650 m/s)"],
        [
            ["CH₄", "0,01604", "300", "557,69", "1,0000000000", "0,437361 (43,74%)"],
            ["CH₄", "0,01604", "1200", "1115,37", "1,0000000000", "0,878078 (87,81%)"],
            ["Ne", "0,02018", "300", "497,20", "1,0000000000", "0,331533 (33,15%)"],
            ["Ne", "0,02018", "1200", "994,40", "1,0000000000", "0,836382 (83,64%)"],
        ],
    )
    doc.add_paragraph(
        "Interpretação física:\n"
        "• Ao aumentar a temperatura (mesmo gás): Como v_mp = √(2RT/M) é proporcional a √T, quadruplicar T "
        "(300 K → 1200 K) dobra exatamente v_mp, alarga a distribuição e reduz a altura do pico, aumentando "
        "expressivamente a fração de moléculas rápidas (v ≥ 650 m/s).\n"
        "• Ao mudar o gás (mesma temperatura): Como v_mp é inversamente proporcional a √M, o gás mais leve "
        "(CH₄) apresenta maior v_mp e maior fração de moléculas com v ≥ 650 m/s em comparação ao Ne.\n"
        "• Normalização: A integração numérica em todo o domínio [0, ∞) resultou em 1,0000000000 em todos os casos."
    )

    # --- QUESTÃO 3 ---
    add_heading_styled(doc, "3. Ajuste por Mínimos Quadrados e Entalpia do Etano (C₂H₆)", level=1)
    doc.add_paragraph(
        "Foram utilizados 31 pontos experimentais/tabelados de Cp(T) do etano gasoso (CAS 74-84-0) "
        "entre 100 K e 3000 K, obtidos no portal NIST Chemistry WebBook."
    )
    add_figure(doc, "q3_etano_dispersao.png", "Figura 6: Gráfico de dispersão de Cp versus T para o etano (NIST).")

    add_heading_styled(doc, "3.b) Ajuste Polinomial por Mínimos Quadrados Matricial", level=2)
    doc.add_paragraph("Aplicou-se a equação normal b = (Xᵀ X)⁻¹ Xᵀ Y para polinômios de grau 2 e grau 3:")
    add_table(
        doc,
        ["Modelo", "Coeficientes", "R²"],
        [
            ["Quadrático (grau 2)", "b₀ = 25,385500; b₁ = 1,149354×10⁻¹; b₂ = -2,323764×10⁻⁵", "0,99120098"],
            ["Cúbico (grau 3)", "b₀ = 14,121983; b₁ = 1,561952×10⁻¹; b₂ = -5,619911×10⁻⁵; b₃ = 7,110809×10⁻⁹", "0,99843603"],
        ],
    )
    doc.add_paragraph(
        "O polinômio cúbico apresentou melhor ajuste (R² = 0,99844 contra 0,99120 do quadrático), "
        "capturando com maior fidelidade o comportamento assintótico de Cp em altas temperaturas."
    )
    add_figure(doc, "q3_etano_ajustes.png", "Figura 7: Comparação entre os ajustes quadrático e cúbico para o C₂H₆.")

    add_heading_styled(doc, "3.c) Variação de Entalpia (100 K → 3000 K)", level=2)
    doc.add_paragraph(
        "Integrando o polinômio cúbico ajustado no intervalo de 100 K a 3000 K, obteve-se:\n"
        "ΔH = 381 271,68 J/mol = 381,2717 kJ/mol."
    )

    # --- QUESTÃO 4 ---
    add_heading_styled(doc, "4. Equação de Shomate e Duas Reações Químicas", level=1)
    doc.add_paragraph(
        "Foram escolhidas e balanceadas duas reações envolvendo as substâncias permitidas, utilizando "
        "os parâmetros da equação de Shomate do NIST Chemistry WebBook (t = T / 1000):\n"
        "• Reação 1: CO(g) + 0,5 O₂(g) → CO₂(g)\n"
        "• Reação 2: H₂(g) + Cl₂(g) → 2 HCl(g)"
    )

    add_heading_styled(doc, "4.a) Capacidade Calorífica das Substâncias Individuais", level=2)
    add_figure(doc, "q4_cp_substancias_r1.png", "Figura 8: Cp°(T) para CO, O₂ e CO₂ (Reação 1).")
    add_figure(doc, "q4_cp_substancias_r2.png", "Figura 9: Cp°(T) para H₂, Cl₂ e HCl (Reação 2).")

    add_heading_styled(doc, "4.b, 4.c, 4.d) Funções Termodinâmicas de Reação (ΔCp, ΔHr, ΔSr e ΔGr)", level=2)
    add_table(
        doc,
        ["Grandeza", "Reação 1: CO + 0,5 O₂ → CO₂", "Reação 2: H₂ + Cl₂ → 2 HCl"],
        [
            ["ΔCp°(298 K)", "-6,7171 J/(mol·K)", "-4,5057 J/(mol·K)"],
            ["ΔHr°(500 K)", "-283,6607 kJ/mol", "-185,8276 kJ/mol"],
            ["ΔSr°(500 K)", "-88,2696 J/(mol·K)", "+17,0110 J/(mol·K)"],
            ["ΔGr°(500 K)", "-239,5259 kJ/mol", "-194,3331 kJ/mol"],
        ],
    )
    doc.add_paragraph(
        "Expressões de S°(t) na faixa de 500 K (t = T/1000, em J/mol·K):\n"
        "• CO: S°(t) = 25,56759 ln(t) + 6,09613 t + 2,02733 t² - 0,89043 t³ - 0,06551/t² + 227,3665\n"
        "• O₂: S°(t) = 31,32234 ln(t) - 20,23531 t + 28,93322 t² - 12,16875 t³ + 0,00369/t² + 246,7945\n"
        "• CO₂: S°(t) = 24,99735 ln(t) + 55,18696 t - 16,84568 t² + 2,64946 t³ + 0,06832/t² + 228,2431\n"
        "• H₂: S°(t) = 33,06618 ln(t) - 11,36342 t + 5,71641 t² - 0,92429 t³ + 0,07928/t² + 172,7080\n"
        "• Cl₂: S°(t) = 33,05060 ln(t) + 12,22940 t - 6,03255 t² + 1,46178 t³ + 0,07975/t² + 259,0290\n"
        "• HCl: S°(t) = 32,12392 ln(t) - 13,45805 t + 9,93426 t² - 2,28465 t³ + 0,02484/t² + 228,6866"
    )
    add_figure(doc, "q4_r1_cp_reacao.png", "Figura 10: Reação 1 — Cp de reagentes, produtos e ΔCp(T).")
    add_figure(doc, "q4_r1_dH.png", "Figura 11: Reação 1 — Entalpia de reação ΔHr°(T).")
    add_figure(doc, "q4_r1_dS.png", "Figura 12: Reação 1 — Entropia de reação ΔSr°(T).")
    add_figure(doc, "q4_r2_cp_reacao.png", "Figura 13: Reação 2 — Cp de reagentes, produtos e ΔCp(T).")
    add_figure(doc, "q4_r2_dH.png", "Figura 14: Reação 2 — Entalpia de reação ΔHr°(T).")
    add_figure(doc, "q4_r2_dS.png", "Figura 15: Reação 2 — Entropia de reação ΔSr°(T).")

    # --- DECLARAÇÃO DE USO DE IA ---
    add_heading_styled(doc, "5. Declaração de Uso de Inteligência Artificial", level=1)
    doc.add_paragraph(
        "Para a realização desta 1ª Atividade Computacional de Termodinâmica Química I, foram utilizadas "
        "as ferramentas de Inteligência Artificial Gemini e Antigravity como apoio técnico e computacional. "
        "Especificamente, essas ferramentas auxiliaram na estruturação modular do código em Python "
        "(joao_lucas_atividade_computacional.py), na implementação das rotinas de cálculo numérico com "
        "numpy e scipy.integrate.quad, na geração e padronização estética dos gráficos com matplotlib, na "
        "consulta e conferência dos parâmetros termoquímicos da literatura (NIST Chemistry WebBook) e na "
        "organização dos resultados, tabelas e formatação deste relatório final. Todos os equacionamentos "
        "termodinâmicos, unidades, resultados numéricos e interpretações físicas foram devidamente verificados "
        "e validados pelo autor."
    )

    doc.save(SAIDA_DOCX)
    print(f"Relatório DOCX salvo com sucesso em: {SAIDA_DOCX}")


if __name__ == "__main__":
    main()
