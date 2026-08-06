import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter

BLUE = Font(name="Arial", color="0000FF")
BLACK = Font(name="Arial", color="000000")
BOLD = Font(name="Arial", bold=True)
HEADER_FONT = Font(name="Arial", bold=True, color="F6F4EE")
HEADER_FILL = PatternFill("solid", fgColor="14141A")
ASSUMPTION_FILL = PatternFill("solid", fgColor="FFFF00")
TITLE_FILL = PatternFill("solid", fgColor="B8963E")
THIN = Side(style="thin", color="D8D4C8")
BORDER = Border(left=THIN, right=THIN, top=THIN, bottom=THIN)

CURRENCY = '"R$"#,##0.00;("R$"#,##0.00);-'
PCT = '0.0%'

wb = openpyxl.Workbook()

# ---------- Sheet 1: Instruções ----------
ws = wb.active
ws.title = "Instruções"
ws.sheet_view.showGridLines = False
ws.column_dimensions["A"].width = 4
ws.column_dimensions["B"].width = 100

ws["B2"] = "Planilha de Métricas de Funil — Método 360"
ws["B2"].font = Font(name="Arial", bold=True, size=16, color="14141A")
ws["B3"] = "por Caio Borges"
ws["B3"].font = Font(name="Arial", italic=True, color="8A8778")

instructions = [
    "",
    "COMO USAR ESTA PLANILHA",
    "1. Vá até a aba 'Métricas Semanais' e preencha uma linha por semana, apenas nas células AZUIS.",
    "2. As colunas em preto (taxas, CAC, ticket médio) são calculadas automaticamente — não edite.",
    "3. A linha 5 já vem preenchida como EXEMPLO — apague os valores de exemplo antes de lançar seus dados reais.",
    "4. Na aba 'Resumo', preencha a célula amarela 'Nº médio de compras por cliente' para calcular o LTV.",
    "",
    "O QUE CADA MÉTRICA SIGNIFICA (ver Capítulo 7 do e-book Método 360)",
    "• Taxa de qualificação: % dos contatos recebidos que viraram contatos qualificados.",
    "• Taxa conversa → venda: % das conversas de venda que fecharam.",
    "• Taxa geral de conversão: % dos contatos recebidos que viraram venda fechada.",
    "• CAC (Custo de Aquisição de Cliente): investimento em aquisição dividido pelo número de vendas fechadas.",
    "• Ticket médio: receita total dividida pelo número de vendas fechadas.",
    "• LTV (Lifetime Value): ticket médio multiplicado pelo número médio de compras por cliente ao longo do tempo.",
    "",
    "Legenda de cores: azul = célula para você preencher · preto = fórmula (não editar) · amarelo = premissa-chave.",
]
r = 5
for line in instructions:
    cell = ws.cell(row=r, column=2, value=line)
    if line.isupper() or (line and line[0] in "OC" and line.endswith("SIGNIFICAM") is False and line.isupper()):
        pass
    if line.startswith(("COMO USAR", "O QUE CADA")):
        cell.font = Font(name="Arial", bold=True, color="14141A")
    else:
        cell.font = Font(name="Arial", color="232228")
    cell.alignment = Alignment(wrap_text=True, vertical="top")
    r += 1

# ---------- Sheet 2: Métricas Semanais ----------
ws2 = wb.create_sheet("Métricas Semanais")
ws2.sheet_view.showGridLines = False

headers = [
    "Semana (data início)", "Contatos recebidos", "Contatos qualificados",
    "Conversas de venda", "Vendas fechadas", "Investimento em aquisição (R$)",
    "Receita total (R$)", "Taxa de qualificação", "Taxa conversa → venda",
    "Taxa geral de conversão", "CAC (R$)", "Ticket médio (R$)",
]
widths = [18, 16, 18, 16, 14, 22, 16, 16, 18, 18, 12, 14]
for i, (h, w) in enumerate(zip(headers, widths), start=1):
    c = ws2.cell(row=4, column=i, value=h)
    c.font = HEADER_FONT
    c.fill = HEADER_FILL
    c.alignment = Alignment(wrap_text=True, vertical="center", horizontal="center")
    c.border = BORDER
    ws2.column_dimensions[get_column_letter(i)].width = w

ws2.merge_cells("A1:L1")
ws2["A1"] = "Métricas Semanais de Funil"
ws2["A1"].font = Font(name="Arial", bold=True, size=14, color="14141A")
ws2.merge_cells("A2:L2")
ws2["A2"] = "Preencha apenas as células azuis. Linha 5 é um exemplo — apague antes de usar."
ws2["A2"].font = Font(name="Arial", italic=True, color="8A8778")

# Example row (row 5) with realistic values, blue font for inputs
example = ["01/09/2026", 120, 48, 30, 9, 350.00, 1350.00]
for i, val in enumerate(example, start=1):
    c = ws2.cell(row=5, column=i, value=val)
    c.font = BLUE
    c.border = BORDER
    c.alignment = Alignment(horizontal="center")

# Formulas for row 5 (and template rows below)
def add_formula_row(row):
    ws2.cell(row=row, column=8, value=f"=IFERROR(C{row}/B{row},0)").number_format = PCT
    ws2.cell(row=row, column=9, value=f"=IFERROR(E{row}/D{row},0)").number_format = PCT
    ws2.cell(row=row, column=10, value=f"=IFERROR(E{row}/B{row},0)").number_format = PCT
    ws2.cell(row=row, column=11, value=f"=IFERROR(F{row}/E{row},0)").number_format = CURRENCY
    ws2.cell(row=row, column=12, value=f"=IFERROR(G{row}/E{row},0)").number_format = CURRENCY
    for col in (6, 7):
        ws2.cell(row=row, column=col).number_format = CURRENCY
    for col in range(1, 13):
        cell = ws2.cell(row=row, column=col)
        cell.border = BORDER
        if col >= 8:
            cell.font = BLACK
            cell.alignment = Alignment(horizontal="center")

add_formula_row(5)

# 20 blank template rows (6-25) ready for input
for row in range(6, 26):
    for col in range(1, 7):
        c = ws2.cell(row=row, column=col)
        c.font = BLUE
        c.border = BORDER
        c.alignment = Alignment(horizontal="center")
    add_formula_row(row)

ws2.freeze_panes = "A5"

# ---------- Sheet 3: Resumo ----------
ws3 = wb.create_sheet("Resumo")
ws3.sheet_view.showGridLines = False
ws3.column_dimensions["A"].width = 34
ws3.column_dimensions["B"].width = 18
ws3.column_dimensions["C"].width = 60

ws3.merge_cells("A1:C1")
ws3["A1"] = "Resumo Consolidado"
ws3["A1"].font = Font(name="Arial", bold=True, size=14, color="14141A")

rows_summary = [
    ("Total de contatos recebidos", "='Métricas Semanais'!B6+'Métricas Semanais'!B5", CURRENCY.replace('"R$"', '')),
    ("Total de vendas fechadas", "=SUM('Métricas Semanais'!E5:E25)", None),
    ("Total investido em aquisição", "=SUM('Métricas Semanais'!F5:F25)", CURRENCY),
    ("Receita total", "=SUM('Métricas Semanais'!G5:G25)", CURRENCY),
    ("Taxa geral de conversão média", "=IFERROR(AVERAGE('Métricas Semanais'!J5:J25),0)", PCT),
    ("CAC médio", "=IFERROR(SUM('Métricas Semanais'!F5:F25)/SUM('Métricas Semanais'!E5:E25),0)", CURRENCY),
    ("Ticket médio geral", "=IFERROR(SUM('Métricas Semanais'!G5:G25)/SUM('Métricas Semanais'!E5:E25),0)", CURRENCY),
]

r = 3
for label, formula, fmt in rows_summary:
    ws3.cell(row=r, column=1, value=label).font = BOLD
    c = ws3.cell(row=r, column=2, value=formula)
    c.font = BLACK
    if fmt:
        c.number_format = fmt
    for col in (1, 2):
        ws3.cell(row=r, column=col).border = BORDER
    r += 1

# fix first row (contacts) formula — simpler direct sum
ws3["B3"] = "=SUM('Métricas Semanais'!B5:B25)"

r += 1
ws3.cell(row=r, column=1, value="Cálculo de LTV").font = Font(name="Arial", bold=True, size=12, color="14141A")
r += 1
ws3.cell(row=r, column=1, value="Nº médio de compras por cliente (preencha)").font = BOLD
assump_cell = ws3.cell(row=r, column=2, value=2)
assump_cell.font = BLACK
assump_cell.fill = ASSUMPTION_FILL
assump_cell.border = BORDER
assump_row = r
ws3.cell(row=r, column=3, value="Premissa a preencher — quantas vezes, em média, um cliente compra de você ao longo do tempo").font = Font(name="Arial", italic=True, size=9, color="8A8778")
r += 1
ws3.cell(row=r, column=1, value="LTV (Lifetime Value) estimado").font = BOLD
ltv_cell = ws3.cell(row=r, column=2, value=f"=B9*B{assump_row}")
ltv_cell.font = BLACK
ltv_cell.number_format = CURRENCY
ws3.cell(row=r, column=3, value="= Ticket médio geral × Nº médio de compras por cliente").font = Font(name="Arial", italic=True, size=9, color="8A8778")

for row in ws3.iter_rows(min_row=3, max_row=r, min_col=1, max_col=2):
    for cell in row:
        cell.border = BORDER

wb.save("Planilha-Metricas-Funil.xlsx")
print("saved")
