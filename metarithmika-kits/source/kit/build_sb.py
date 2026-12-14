"""Builds the Canada Small Business Bookkeeping System (blank + example)."""
import json, sys, datetime as dt
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.workbook.defined_name import DefinedName
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.formatting.rule import FormulaRule
from openpyxl.comments import Comment
from openpyxl.utils import get_column_letter as L
from openpyxl.chart import BarChart, LineChart, Reference

HERE = sys.path[0] if sys.path[0] else '.'
BR = json.load(open(HERE + '/../brackets.json'))

INK, GOLD, PAPER = '111A22', 'D9B86F', 'F7F6F2'
F_BASE = Font(name='Arial', size=10)
F_B = Font(name='Arial', size=10, bold=True)
F_H = Font(name='Arial', size=10, bold=True, color='FFFFFF')
F_T = Font(name='Arial', size=16, bold=True, color=INK)
F_S = Font(name='Arial', size=9, italic=True, color='555555')
FILL_H = PatternFill('solid', fgColor=INK)
FILL_IN = PatternFill('solid', fgColor='FFF2CC')
FILL_CALC = PatternFill('solid', fgColor='F2F2F2')
FILL_GOLD = PatternFill('solid', fgColor='F6EBD0')
THIN = Side(style='thin', color='D0D0D0')
BOX = Border(left=THIN, right=THIN, top=THIN, bottom=THIN)
MONEY = '$#,##0.00;($#,##0.00);"-"'
MONEY0 = '$#,##0;($#,##0);"-"'
PCT = '0.00%'
DATE = 'yyyy-mm-dd'
NROWS = 500  # data rows in each log

PROV = [  # code, name, type, gst/hst rate, pst rate, pst name, pst recoverable, pension, corp SBD rate, BPA26, BPA27, lowest rate, PST due rule
    ('AB', 'Alberta', 'GST', .05, 0, 'None', 'No', 'CPP', .02, 22769, 23225, .08, ''),
    ('BC', 'British Columbia', 'GST', .05, .07, 'PST', 'No', 'CPP', .02, 13216, 13216, .056, 'EOM'),
    ('MB', 'Manitoba', 'GST', .05, .07, 'RST', 'No', 'CPP', 0, 15780, 15780, .108, 'D20'),
    ('NB', 'New Brunswick', 'HST', .15, 0, 'None', 'No', 'CPP', .025, 13664, 14019, .094, ''),
    ('NL', 'Newfoundland and Labrador', 'HST', .15, 0, 'None', 'No', 'CPP', .025, 13094, 15495, .087, ''),
    ('NS', 'Nova Scotia', 'HST', .14, 0, 'None', 'No', 'CPP', .015, 11932, 12350, .0879, ''),
    ('NT', 'Northwest Territories', 'GST', .05, 0, 'None', 'No', 'CPP', .02, 18198, 18672, .059, ''),
    ('NU', 'Nunavut', 'GST', .05, 0, 'None', 'No', 'CPP', .03, 19659, 20170, .04, ''),
    ('ON', 'Ontario', 'HST', .13, 0, 'None', 'No', 'CPP', .032, 12989, 13261, .0505, ''),
    ('PE', 'Prince Edward Island', 'HST', .15, 0, 'None', 'No', 'CPP', .01, 15000, 15000, .095, ''),
    ('QC', 'Quebec', 'GST', .05, .09975, 'QST', 'Yes', 'QPP', .032, 18952, 19549, .14, 'GST'),
    ('SK', 'Saskatchewan', 'GST', .05, .06, 'PST', 'No', 'CPP', .01, 20381, 21411, .105, 'D20'),
    ('YT', 'Yukon', 'GST', .05, 0, 'None', 'No', 'CPP', 0, 16452, 16879, .064, ''),
]
NP = len(PROV)

INCOME_CATS = [
    ('Sales, fees or commissions', 'Part 3 line 3A', 'Yes'),
    ('Other business income', '8230', 'Yes'),
    ('Grants or subsidies', '8230', 'Yes'),
    ('Not business income (loan, owner deposit, transfer)', '-', 'No'),
]
EXP_CATS = [  # name, T2125 line, deductible %, ITC %
    ('Advertising and marketing', '8521', 1, 1),
    ('Meals and entertainment (50%)', '8523', .5, .5),
    ('Bad debts', '8590', 1, 0),
    ('Insurance (business)', '8690', 1, 1),
    ('Interest and bank charges', '8710', 1, 1),
    ('Business taxes, licences and memberships', '8760', 1, 1),
    ('Office expenses', '8810', 1, 1),
    ('Software and subscriptions', '8810', 1, 1),
    ('Office stationery and supplies', '8811', 1, 1),
    ('Professional fees (legal, accounting)', '8860', 1, 1),
    ('Management and administration fees', '8871', 1, 1),
    ('Rent (business premises)', '8910', 1, 1),
    ('Repairs and maintenance', '8960', 1, 1),
    ('Salaries, wages and benefits', '9060', 1, 1),
    ('Property taxes (business premises)', '9180', 1, 1),
    ('Travel (transit, hotels, flights)', '9200', 1, 1),
    ('Telephone and utilities', '9220', 1, 1),
    ('Fuel (not for vehicles)', '9224', 1, 1),
    ('Delivery, freight and courier', '9275', 1, 1),
    ('Subcontractors', '8360', 1, 1),
    ('Purchases / cost of goods sold', '8320', 1, 1),
    ('Training and professional development', '9270', 1, 1),
    ('Other expenses', '9270', 1, 1),
    ('Equipment or asset purchase (CCA - ask your accountant)', '9936', 0, 1),
    ('Personal / owner draw (not deductible)', '-', 0, 0),
]
VEH_TYPES = ['Fuel', 'Insurance', 'Licence and registration', 'Maintenance and repairs',
             'Interest on car loan', 'Lease payments', 'Car washes', 'Other vehicle cost']
TAX_CODES = ['Taxable: all my sales taxes', 'Taxable: GST/HST only (no PST/QST)', 'No sales tax (zero-rated or exempt)']


def style_range(ws, ref, font=None, fill=None, fmt=None, border=None, align=None):
    for row in ws[ref]:
        for c in row:
            if font: c.font = font
            if fill: c.fill = fill
            if fmt: c.number_format = fmt
            if border: c.border = border
            if align: c.alignment = align


def header(ws, row, labels, col=1):
    for i, h in enumerate(labels):
        c = ws.cell(row=row, column=col + i, value=h)
        c.font = F_H; c.fill = FILL_H; c.border = BOX
        c.alignment = Alignment(wrap_text=True, vertical='center')
    ws.row_dimensions[row].height = 30


def title(ws, text, sub=None):
    ws['A1'] = text; ws['A1'].font = F_T
    if sub:
        ws['A2'] = sub; ws['A2'].font = F_S
    ws.sheet_view.showGridLines = False


def name(wb, n, ref):
    wb.defined_names[n] = DefinedName(n, attr_text=ref)


def dv_list(ws, formula, ref, prompt=None):
    dv = DataValidation(type='list', formula1=formula, allow_blank=True)
    if prompt:
        dv.prompt = prompt; dv.showInputMessage = True
    dv.error = 'Please pick from the list.'; dv.showErrorMessage = True
    ws.add_data_validation(dv); dv.add(ref)


def widths(ws, w):
    for i, x in enumerate(w, 1):
        ws.column_dimensions[L(i)].width = x


def build(path, example=None):
    wb = Workbook()
    wb._named_styles['Normal'].font = F_BASE

    # ------------------------------------------------------------------ Start Here
    ws = wb.active; ws.title = 'Start Here'
    title(ws, 'Small Business Bookkeeping System: Canada edition',
          'Made by Metarithmika Inc. | metarithmika.ca | (613) 706-9580 | Works for every province and territory')
    rows = [
        ('How to start (10 minutes)', None),
        ('1. Go to the Setup tab. Pick your province or territory, your business structure, the tax year, and the first day of your fiscal year.', None),
        ('2. Say whether you are registered for GST/HST and for PST, RST or QST, and how often you file.', None),
        ('3. Record money coming in on the Income tab and money going out on the Expenses tab. Keep your receipts.', None),
        ('4. If you drive for work, use the Vehicle Log. If you work from home, fill in Home Office once a year. Enter each bill in ONE place only: home bills (rent, hydro, water, heat, home internet) go on Home Office, not on Expenses.', None),
        ('5. Check the Dashboard each month: profit, sales tax to set aside, an estimate of income tax to set aside, and two charts (profit by month; income and expenses by month).', None),
        ('6. At year end, send the Year-End Pack to your accountant.', None),
        ('', None),
        ('Colour legend', None),
        ('Yellow cells: type here.', FILL_IN),
        ('Grey cells: calculated for you. Please do not type over them.', FILL_CALC),
        ('Gold tabs: you fill these in (Setup, Income, Expenses, Vehicle Log, Home Office, and your forecast on Cash Flow).', None),
        ('Dark tabs: calculated for you. Just read them.', None),
        ('', None),
        ('What changes by province', None),
        ('GST, HST, PST, RST and QST rates; whether sales tax can be recovered; provincial income tax brackets and basic personal amount; CPP or QPP (and QPIP in Quebec); small business corporate rate; and provincial deadlines. Rates are on the Rates tab, with sources.', None),
        ('', None),
        ('Important', None),
        ('This kit organizes your records and gives estimates. It is not tax advice. Rates were checked in December 2026 against the sources listed on the Rates tab. Governments can change rates at any time, so confirm them each year.', None),
        ('The income tax set-aside is an estimate for a typical person. It uses the basic personal amount and CPP/QPP only, not other credits such as tuition, dependants or RRSP. It does not include the federal basic personal amount reduction for incomes over about $181,000.', None),
        ('Need help? Call (613) 706-9580 or book a free Clarity Call at metarithmika.ca. Services in English, Spanish and Greek.', None),
    ]
    r = 4
    for text, fill in rows:
        c = ws.cell(row=r, column=1, value=text)
        c.alignment = Alignment(wrap_text=True, vertical='top')
        if text and fill is None and not text[0].isdigit() and len(text) < 40:
            c.font = Font(name='Arial', size=12, bold=True, color=INK)
        if fill: c.fill = fill
        if len(text) > 110: ws.row_dimensions[r].height = 42
        r += 1
    ws.column_dimensions['A'].width = 120

    # ------------------------------------------------------------------ Lists (hidden)
    li = wb.create_sheet('Lists')
    li['A1'] = 'Provinces'; li['B1'] = 'Structures'; li['C1'] = 'Yes/No'; li['D1'] = 'Frequency'
    li['E1'] = 'Income categories'; li['F1'] = 'Line'; li['G1'] = 'Counts as business income'
    li['H1'] = 'Expense categories'; li['I1'] = 'T2125 line'; li['J1'] = 'Deductible %'; li['K1'] = 'ITC %'
    li['L1'] = 'Tax codes'; li['M1'] = 'Vehicle cost types'; li['N1'] = 'Tax years'
    for i, p in enumerate(PROV): li.cell(row=2 + i, column=1, value=p[1])
    for i, s in enumerate(['Sole proprietor', 'Partnership', 'Corporation (CCPC)']): li.cell(row=2 + i, column=2, value=s)
    for i, s in enumerate(['Yes', 'No']): li.cell(row=2 + i, column=3, value=s)
    for i, s in enumerate(['Monthly', 'Quarterly', 'Annual']): li.cell(row=2 + i, column=4, value=s)
    for i, (n, l, b) in enumerate(INCOME_CATS):
        li.cell(row=2 + i, column=5, value=n); li.cell(row=2 + i, column=6, value=l); li.cell(row=2 + i, column=7, value=b)
    for i, (n, l, d, t) in enumerate(EXP_CATS):
        li.cell(row=2 + i, column=8, value=n); li.cell(row=2 + i, column=9, value=l)
        li.cell(row=2 + i, column=10, value=d); li.cell(row=2 + i, column=11, value=t)
    for i, s in enumerate(TAX_CODES): li.cell(row=2 + i, column=12, value=s)
    for i, s in enumerate(VEH_TYPES): li.cell(row=2 + i, column=13, value=s)
    for i, s in enumerate([2026, 2027]): li.cell(row=2 + i, column=14, value=s)
    nI, nE = len(INCOME_CATS), len(EXP_CATS)
    name(wb, 'L_Prov', f"Lists!$A$2:$A${1+NP}")
    name(wb, 'L_Struct', "Lists!$B$2:$B$4")
    name(wb, 'L_YN', "Lists!$C$2:$C$3")
    name(wb, 'L_Freq', "Lists!$D$2:$D$4")
    name(wb, 'L_IncCat', f"Lists!$E$2:$E${1+nI}")
    name(wb, 'L_IncBiz', f"Lists!$G$2:$G${1+nI}")
    name(wb, 'L_ExpCat', f"Lists!$H$2:$H${1+nE}")
    name(wb, 'L_ExpLine', f"Lists!$I$2:$I${1+nE}")
    name(wb, 'L_ExpDed', f"Lists!$J$2:$J${1+nE}")
    name(wb, 'L_ExpITC', f"Lists!$K$2:$K${1+nE}")
    name(wb, 'L_TaxCode', "Lists!$L$2:$L$4")
    name(wb, 'L_Veh', f"Lists!$M$2:$M${1+len(VEH_TYPES)}")
    name(wb, 'L_Year', "Lists!$N$2:$N$3")
    li.sheet_state = 'hidden'

    # ------------------------------------------------------------------ Rates
    ra = wb.create_sheet('Rates')
    title(ra, 'Rates by province and territory (2026 and 2027)',
          'Checked December 2026. Change a rate here if a government announces a change: every tab updates.')
    hdr = ['Code', 'Province or territory', 'Federal tax type', 'GST or HST rate', 'Provincial sales tax rate',
           'Provincial tax name', 'Provincial tax recoverable (input tax refund)?', 'Pension plan',
           'Small business corporate rate (provincial)', 'Basic personal amount 2026', 'Basic personal amount 2027',
           'Lowest provincial income tax rate', 'Provincial sales tax due rule']
    header(ra, 4, hdr)
    for i, p in enumerate(PROV):
        r = 5 + i
        for j, v in enumerate(p):
            c = ra.cell(row=r, column=1 + j, value=v); c.border = BOX
            if j in (3, 4, 8, 11): c.number_format = PCT
            if j in (9, 10): c.number_format = MONEY0
            if j >= 3: c.fill = FILL_IN
    endr = 4 + NP
    ra.cell(row=7, column=11).comment = Comment('BC: the new government has pledged to raise the 2027 basic personal amount to $32,000. Not law as of December 2026. Update this cell if it passes.', 'Metarithmika')
    for i in range(NP):
        ra.cell(row=5 + i, column=13).value = {'': 'No provincial sales tax', 'EOM': 'End of month after the period', 'D20': '20th of month after the period', 'GST': 'Same as GST/HST return'}[PROV[i][12]]
    name(wb, 'R_Code', f"Rates!$A$5:$A${endr}"); name(wb, 'R_Name', f"Rates!$B$5:$B${endr}")
    for col, n in zip('CDEFGHIJKLM', ['R_Type', 'R_GST', 'R_PST', 'R_PSTName', 'R_PSTRecov', 'R_Pension', 'R_SBD', 'R_BPA26', 'R_BPA27', 'R_Low', 'R_PSTDue']):
        name(wb, n, f"Rates!${col}$5:${col}${endr}")

    # federal + payroll-type parameters
    r0 = endr + 3
    ra.cell(row=r0, column=1, value='Federal and pension parameters').font = F_B
    header(ra, r0 + 1, ['Item', '2026', '2027', 'Note'])
    params = [
        ('Federal basic personal amount', 16452, 16879, 'Maximum amount. Reduced for net income over $181,440 (2026) / $186,157 (2027); not modelled.', MONEY0),
        ('Federal lowest tax rate', .14, .14, '', PCT),
        ('Quebec federal abatement', .165, .165, 'Reduces federal tax for Quebec residents.', PCT),
        ('Federal small business corporate rate', .09, .09, 'On active business income up to $500,000.', PCT),
        ('CPP/QPP basic exemption', 3500, 3500, '', MONEY0),
        ('YMPE (max pensionable earnings)', 74600, 76700, '', MONEY0),
        ('YAMPE (second ceiling)', 85000, 87400, '', MONEY0),
        ('CPP employee rate', .0595, .0575, 'Self-employed pay double.', PCT),
        ('CPP enhancement part of employee rate', .01, .01, 'Deductible, not a credit.', PCT),
        ('QPP employee rate', .063, .063, '2027 QPP rate not yet published: 2026 rate used. Confirm in January.', PCT),
        ('QPP enhancement part of employee rate', .01, .01, '', PCT),
        ('CPP2 / QPP2 employee rate', .04, .04, 'Self-employed pay double.', PCT),
        ('QPIP self-employed rate (Quebec)', .00878, .00878, '2025 rate used for 2026 and 2027. Confirm at revenuquebec.ca.', '0.000%'),
        ('QPIP maximum insurable earnings', 98000, 98000, '2025 amount used. Confirm at revenuquebec.ca.', MONEY0),
        ('GST/HST small supplier threshold (4 quarters)', 30000, 30000, 'Register once you pass $30,000 in taxable sales.', MONEY0),
        ('Ontario surtax threshold 1 (20%)', 5818, 5940, 'On Ontario basic tax. 2027 worked out from where TaxTips shows the surtax starting.', MONEY0),
        ('Ontario surtax threshold 2 (extra 36%)', 7446, 7603, 'On Ontario basic tax.', MONEY0),
    ]
    pnames = ['P_FedBPA', 'P_FedLow', 'P_QCAbate', 'P_FedSBD', 'P_Exempt', 'P_YMPE', 'P_YAMPE', 'P_CPPRate', 'P_CPPEnh',
              'P_QPPRate', 'P_QPPEnh', 'P_CPP2', 'P_QPIP', 'P_QPIPMax', 'P_SmallSupplier', 'P_ONS1', 'P_ONS2']
    for i, (lab, a, b, note, fmt) in enumerate(params):
        r = r0 + 2 + i
        ra.cell(row=r, column=1, value=lab).border = BOX
        for j, v in enumerate((a, b)):
            c = ra.cell(row=r, column=2 + j, value=v); c.number_format = fmt; c.fill = FILL_IN; c.border = BOX
        ra.cell(row=r, column=4, value=note).font = F_S
        name(wb, pnames[i], f"Rates!$B${r}:$C${r}")
    r1 = r0 + 2 + len(params) + 2
    ra.cell(row=r1, column=1, value='Ontario Health Premium is calculated on the Tax Estimate tab (from $0 to $900 a year).').font = F_S
    src = ['Sources',
           'Income tax brackets and basic personal amounts: TaxTips.ca provincial tax rate pages, revised November 2026 (taxtips.ca/taxrates/).',
           'Federal 2026 and 2027 brackets: TaxTips.ca Canada page; Canada Revenue Agency (canada.ca/taxes).',
           'Sales tax rates: TaxTips.ca, "GST/HST and PST rates 2026", revised August 28, 2026. Nova Scotia HST is 14% since April 1, 2025.',
           'CPP and QPP: TaxTips.ca CPP/QPP contribution rates, revised November 2026. Quebec reduced the QPP base rate to 5.3% (total 6.3%) for 2026.',
           'Small business corporate rates: TaxTips.ca corporate income tax rates 2025 (latest table). Confirm 2026/2027 with your accountant.',
           'CRA T2125 line numbers: CRA guide T4002, Self-employed Business, Professional, Commission, Farming, and Fishing Income.']
    for i, s in enumerate(src):
        c = ra.cell(row=r1 + 2 + i, column=1, value=s); c.font = F_B if i == 0 else F_S
    widths(ra, [8, 26, 12, 11, 12, 12, 16, 10, 14, 14, 14, 12, 26])
    ra.freeze_panes = 'C5'

    # ------------------------------------------------------------------ Brackets
    bk = wb.create_sheet('Brackets')
    title(bk, 'Income tax brackets: federal (first row) and each province or territory',
          'Source: TaxTips.ca federal and provincial tax rate pages, revised November 2026. "From" = income where the rate starts.')
    NB = 8
    for yi, yr in enumerate(('2026', '2027')):
        top = 4 + yi * (NP + 6)
        bk.cell(row=top, column=1, value=f'{yr} thresholds and rates').font = F_B
        header(bk, top + 1, ['Code'] + [f'From {k+1}' for k in range(NB)] + [f'Rate {k+1}' for k in range(NB)] + [f'Step {k+1}' for k in range(NB)])
        for i, p in enumerate([('FED',)] + PROV):
            r = top + 2 + i
            bk.cell(row=r, column=1, value=p[0])
            br = BR['FED'][yr] if p[0] == 'FED' else BR[p[0]][yr]['prov']
            for k in range(NB):
                t, rt = (br[k] if k < len(br) else (1e12, br[-1][1]))
                c1 = bk.cell(row=r, column=2 + k, value=t); c1.number_format = MONEY0
                c2 = bk.cell(row=r, column=2 + NB + k, value=round(rt, 4)); c2.number_format = PCT
                prev = f"{L(1 + NB + k)}{r}" if k else '0'
                c3 = bk.cell(row=r, column=2 + 2 * NB + k, value=f"={L(2+NB+k)}{r}-{prev}"); c3.number_format = PCT; c3.fill = FILL_CALC
        name(wb, f'B_FThr{yr}', f"Brackets!$B${top+2}:${L(1+NB)}${top+2}")
        name(wb, f'B_FStep{yr}', f"Brackets!${L(2+2*NB)}${top+2}:${L(1+3*NB)}${top+2}")
        name(wb, f'B_Thr{yr}', f"Brackets!$B${top+3}:${L(1+NB)}${top+2+NP}")
        name(wb, f'B_Step{yr}', f"Brackets!${L(2+2*NB)}${top+3}:${L(1+3*NB)}${top+2+NP}")
    bk.cell(row=4 + 2 * (NP + 6), column=1, value='Unused brackets have a threshold of 1,000,000,000,000 so they never apply.').font = F_S
    widths(bk, [7] + [11] * (3 * NB))

    # ------------------------------------------------------------------ Setup
    su = wb.create_sheet('Setup', 1)
    title(su, 'Setup', 'Fill in the yellow cells once. Everything else adapts to your answers.')
    q = [
        ('Business name', 'Your business name', None, None),
        ('Province or territory', 'Ontario', 'L_Prov', 'Where your business is based (where you live, for most sole proprietors).'),
        ('Business structure', 'Sole proprietor', 'L_Struct', None),
        ('Tax year', 2027, 'L_Year', None),
        ('First day of your fiscal year', dt.date(2027, 1, 1), None, 'Use the 1st day of a month. Sole proprietors normally use January 1.'),
        ('Registered for GST/HST?', 'Yes', 'L_YN', 'You must register once taxable sales pass $30,000 in four quarters in a row.'),
        ('GST/HST filing frequency', 'Quarterly', 'L_Freq', None),
        ('Registered for PST, RST or QST?', 'No', 'L_YN', 'Only BC, Manitoba, Saskatchewan and Quebec have a separate provincial sales tax.'),
        ('Other income this year (job, pension, etc.)', 0, None, 'Used only for the income tax estimate. Leave 0 if none.'),
        ('Employment earnings where CPP/QPP was already deducted', 0, None, 'From your T4 / RL-1 box for pensionable earnings. Leave 0 if none.'),
        ('Cash in the bank on the first day of the year', 0, None, 'Starting point for the Cash Flow Planner.'),
    ]
    names_q = ['S_Business', 'S_Prov', 'S_Struct', 'S_Year', 'S_FYStart', 'S_GSTReg', 'S_Freq', 'S_PSTReg', 'S_OtherInc', 'S_EmpPens', 'S_OpenCash']
    for i, (lab, default, lst, note) in enumerate(q):
        r = 4 + i
        su.cell(row=r, column=1, value=lab).font = F_B
        c = su.cell(row=r, column=2, value=default); c.fill = FILL_IN; c.border = BOX
        if lst: dv_list(su, f'={lst}', f'B{r}')
        if note: su.cell(row=r, column=3, value=note).font = F_S
        name(wb, names_q[i], f"Setup!$B${r}")
    su['B8'].number_format = DATE
    su['B12'].number_format = MONEY; su['B13'].number_format = MONEY; su['B14'].number_format = MONEY
    dvd = DataValidation(type='custom', formula1='DAY(B8)=1', allow_blank=False)
    dvd.error = 'Please use the first day of a month, for example 2027-01-01.'; dvd.showErrorMessage = True
    su.add_data_validation(dvd); dvd.add('B8')
    su['A17'] = 'Your settings, worked out for you'; su['A17'].font = Font(name='Arial', size=12, bold=True, color=INK)
    derived = [
        ('Province code', '=INDEX(R_Code,MATCH(S_Prov,R_Name,0))', None, 'S_Code'),
        ('Row in rate tables', '=MATCH(S_Prov,R_Name,0)', '0', 'S_Row'),
        ('Year column (1 = 2026, 2 = 2027)', '=IF(S_Year=2026,1,2)', '0', 'S_YCol'),
        ('Federal sales tax', '=INDEX(R_Type,S_Row)', None, 'S_Type'),
        ('GST/HST rate you charge', '=IF(S_GSTReg="Yes",INDEX(R_GST,S_Row),0)', PCT, 'S_GSTRate'),
        ('Provincial sales tax name', '=INDEX(R_PSTName,S_Row)', None, 'S_PSTName'),
        ('Provincial sales tax rate you charge', '=IF(AND(S_PSTReg="Yes",INDEX(R_PST,S_Row)>0),INDEX(R_PST,S_Row),0)', PCT, 'S_PSTRate'),
        ('Provincial sales tax recoverable on purchases?', '=IF(AND(S_PSTReg="Yes",INDEX(R_PSTRecov,S_Row)="Yes"),"Yes","No")', None, 'S_PSTRecov'),
        ('Pension plan', '=INDEX(R_Pension,S_Row)', None, 'S_Pension'),
        ('Fiscal year ends', '=EDATE(S_FYStart,12)-1', DATE, 'S_FYEnd'),
        ('Sole proprietor fiscal year check', '=IF(AND(S_Struct<>"Corporation (CCPC)",DAY(S_FYStart)&MONTH(S_FYStart)<>"11"),"Check with your accountant: most sole proprietors must use a January 1 to December 31 year.","OK")', None, 'S_FYCheck'),
        ('PST check', '=IF(AND(S_PSTReg="Yes",INDEX(R_PST,S_Row)=0),"Your province has no separate provincial sales tax. Set this to No.","OK")', None, 'S_PSTCheck'),
    ]
    for i, (lab, f, fmt, n) in enumerate(derived):
        r = 18 + i
        su.cell(row=r, column=1, value=lab)
        c = su.cell(row=r, column=2, value=f); c.fill = FILL_CALC; c.border = BOX
        if fmt: c.number_format = fmt
        name(wb, n, f"Setup!$B${r}")
    widths(su, [58, 30, 80])

    # ------------------------------------------------------------------ Income
    inc = wb.create_sheet('Income', 2)
    title(inc, 'Income', 'One row per invoice or payment received. Type in the yellow columns; the grey columns calculate. The file only adds the sales taxes you said Yes to on Setup. HST provinces: one tax only. BC, Saskatchewan, Manitoba and Quebec: GST plus the provincial tax, if you are registered for both. HST is never added together with PST or QST.')
    header(inc, 4, ['Date', 'Customer', 'Description', 'Category', 'Sales tax code', 'Amount before tax',
                    'GST/HST override (optional)', 'PST/QST override (optional)', 'GST/HST charged', 'PST/QST charged',
                    'Total received', 'Fiscal month', 'Business income?'])
    a, b = 5, 4 + NROWS
    for r in range(a, b + 1):
        inc[f'I{r}'] = f'=IF(F{r}="","",IF(G{r}<>"",G{r},IF(E{r}="No sales tax (zero-rated or exempt)",0,ROUND(F{r}*S_GSTRate,2))))'
        inc[f'J{r}'] = f'=IF(F{r}="","",IF(H{r}<>"",H{r},IF(E{r}="Taxable: all my sales taxes",ROUND(F{r}*S_PSTRate,2),0)))'
        inc[f'K{r}'] = f'=IF(F{r}="","",F{r}+I{r}+J{r})'
        inc[f'L{r}'] = f'=IF(A{r}="","",IF(OR(A{r}<S_FYStart,A{r}>S_FYEnd),"Outside year",(YEAR(A{r})-YEAR(S_FYStart))*12+MONTH(A{r})-MONTH(S_FYStart)+1))'
        inc[f'M{r}'] = f'=IF(D{r}="","",IFERROR(INDEX(L_IncBiz,MATCH(D{r},L_IncCat,0)),"Yes"))'
    style_range(inc, f'A{a}:H{b}', fill=FILL_IN, border=BOX)
    style_range(inc, f'I{a}:M{b}', fill=FILL_CALC, border=BOX)
    style_range(inc, f'A{a}:A{b}', fmt=DATE); style_range(inc, f'F{a}:K{b}', fmt=MONEY)
    dv_list(inc, '=L_IncCat', f'D{a}:D{b}'); dv_list(inc, '=L_TaxCode', f'E{a}:E{b}')
    dvdate = DataValidation(type='date', operator='greaterThan', formula1='36526', allow_blank=True)
    dvdate.error = 'Please enter a date, for example 2027-03-15.'; dvdate.showErrorMessage = True
    inc.add_data_validation(dvdate); dvdate.add(f'A{a}:A{b}')
    inc['O4'] = 'Tips'; inc['O4'].font = F_B
    for i, t in enumerate(['Leave the override columns empty unless the tax on your invoice is different,',
                           'for example a customer in another province (charge their rate) or a mixed invoice.',
                           'Record the amount you invoice. Money you put in yourself or a loan goes under',
                           '"Not business income" so it is not counted as sales.']):
        inc.cell(row=5 + i, column=15, value=t).font = F_S
    widths(inc, [12, 22, 28, 30, 36, 14, 13, 13, 13, 13, 14, 9, 10, 4, 70])
    inc.freeze_panes = 'A5'
    name(wb, 'I_Amt', f'Income!$F${a}:$F${b}'); name(wb, 'I_GST', f'Income!$I${a}:$I${b}')
    name(wb, 'I_PST', f'Income!$J${a}:$J${b}'); name(wb, 'I_Tot', f'Income!$K${a}:$K${b}')
    name(wb, 'I_Mon', f'Income!$L${a}:$L${b}'); name(wb, 'I_Biz', f'Income!$M${a}:$M${b}')
    name(wb, 'I_Cat', f'Income!$D${a}:$D${b}')

    # ------------------------------------------------------------------ Expenses
    ex = wb.create_sheet('Expenses', 3)
    title(ex, 'Expenses', 'One row per receipt. Enter the total you paid and the taxes shown on the receipt. Do NOT enter bills for your home here (rent, hydro, water, heat, home internet): they go on the Home Office tab only, or they are counted twice.')
    header(ex, 4, ['Date', 'Vendor', 'Description', 'Category', 'Total paid (with tax)', 'GST/HST on receipt',
                   'PST/QST on receipt', 'Business use % (blank = 100%)', 'Input tax credit (GST/HST)',
                   'QST refund (Quebec)', 'Deductible expense', 'Fiscal month', 'T2125 line'])
    for r in range(a, b + 1):
        ex[f'I{r}'] = (f'=IF(E{r}="","",IF(S_GSTReg="Yes",ROUND(F{r}*IF(H{r}="",1,H{r})*IFERROR(INDEX(L_ExpITC,MATCH(D{r},L_ExpCat,0)),1),2),0))')
        ex[f'J{r}'] = (f'=IF(E{r}="","",IF(S_PSTRecov="Yes",ROUND(G{r}*IF(H{r}="",1,H{r})*IFERROR(INDEX(L_ExpITC,MATCH(D{r},L_ExpCat,0)),1),2),0))')
        ex[f'K{r}'] = (f'=IF(E{r}="","",ROUND(MAX(0,E{r}*IF(H{r}="",1,H{r})-I{r}-J{r})*IFERROR(INDEX(L_ExpDed,MATCH(D{r},L_ExpCat,0)),1),2))')
        ex[f'L{r}'] = f'=IF(A{r}="","",IF(OR(A{r}<S_FYStart,A{r}>S_FYEnd),"Outside year",(YEAR(A{r})-YEAR(S_FYStart))*12+MONTH(A{r})-MONTH(S_FYStart)+1))'
        ex[f'M{r}'] = f'=IF(D{r}="","",IFERROR(INDEX(L_ExpLine,MATCH(D{r},L_ExpCat,0)),""))'
    style_range(ex, f'A{a}:H{b}', fill=FILL_IN, border=BOX)
    style_range(ex, f'I{a}:M{b}', fill=FILL_CALC, border=BOX)
    style_range(ex, f'A{a}:A{b}', fmt=DATE); style_range(ex, f'E{a}:G{b}', fmt=MONEY)
    style_range(ex, f'H{a}:H{b}', fmt='0%'); style_range(ex, f'I{a}:K{b}', fmt=MONEY)
    dv_list(ex, '=L_ExpCat', f'D{a}:D{b}')
    dvp = DataValidation(type='decimal', operator='between', formula1='0', formula2='1', allow_blank=True)
    dvp.error = 'Enter a percentage between 0% and 100%.'; dvp.showErrorMessage = True
    ex.add_data_validation(dvp); dvp.add(f'H{a}:H{b}')
    dvdate2 = DataValidation(type='date', operator='greaterThan', formula1='36526', allow_blank=True)
    ex.add_data_validation(dvdate2); dvdate2.add(f'A{a}:A{b}')
    ex['O4'] = 'Tips'; ex['O4'].font = F_B
    for i, t in enumerate(['Meals and entertainment: only 50% is deductible. The sheet does this for you.',
                           'Phone or internet used partly for personal use: enter the business % in column H.',
                           'Vehicle costs go on the Vehicle Log. Home costs go on Home Office.',
                           'Equipment over a few hundred dollars is usually claimed over several years (CCA).',
                           'PST in BC, Manitoba and Saskatchewan cannot be recovered: it stays part of the expense.']):
        ex.cell(row=5 + i, column=15, value=t).font = F_S
    widths(ex, [12, 22, 28, 34, 14, 13, 13, 13, 13, 13, 14, 9, 9, 4, 72])
    ex.freeze_panes = 'A5'
    name(wb, 'E_Tot', f'Expenses!$E${a}:$E${b}'); name(wb, 'E_ITC', f'Expenses!$I${a}:$I${b}')
    name(wb, 'E_QST', f'Expenses!$J${a}:$J${b}'); name(wb, 'E_Ded', f'Expenses!$K${a}:$K${b}')
    name(wb, 'E_Mon', f'Expenses!$L${a}:$L${b}'); name(wb, 'E_Cat', f'Expenses!$D${a}:$D${b}')

    # ------------------------------------------------------------------ Vehicle Log
    ve = wb.create_sheet('Vehicle Log', 4)
    title(ve, 'Vehicle Log', 'CRA expects a logbook: date, destination, purpose and kilometres for each business trip.')
    ve['A4'] = 'Odometer on the first day of the year'; ve['B4'] = 0
    ve['A5'] = 'Odometer on the last day of the year'; ve['B5'] = 0
    ve['A6'] = 'Total km driven'; ve['B6'] = '=MAX(0,B5-B4)'
    ve['A7'] = 'Business km (from trip log)'; ve['B7'] = f'=SUM(D13:D{12+300})'
    ve['A8'] = 'Business use %'; ve['B8'] = '=IF(B6=0,0,MIN(1,B7/B6))'
    for c in ('B4', 'B5'): ve[c].fill = FILL_IN; ve[c].number_format = '#,##0'
    for c in ('B6', 'B7'): ve[c].fill = FILL_CALC; ve[c].number_format = '#,##0'
    ve['B8'].fill = FILL_CALC; ve['B8'].number_format = '0.0%'
    for r in range(4, 9): ve[f'A{r}'].font = F_B; ve[f'B{r}'].border = BOX
    name(wb, 'V_Pct', "'Vehicle Log'!$B$8")
    ve['A11'] = 'Trip log'; ve['A11'].font = F_B
    header(ve, 12, ['Date', 'From / to', 'Business purpose', 'Km'])
    style_range(ve, 'A13:D312', fill=FILL_IN, border=BOX); style_range(ve, 'A13:A312', fmt=DATE)
    ve['G11'] = 'Vehicle costs'; ve['G11'].font = F_B
    header(ve, 12, ['Date', 'Type of cost', 'Total paid (with tax)', 'GST/HST on receipt', 'PST/QST on receipt',
                    'Input tax credit', 'QST refund', 'Deductible (business share)', 'Fiscal month'], col=7)
    for r in range(13, 313):
        ve[f'L{r}'] = f'=IF(I{r}="","",IF(S_GSTReg="Yes",ROUND(J{r}*V_Pct,2),0))'
        ve[f'M{r}'] = f'=IF(I{r}="","",IF(S_PSTRecov="Yes",ROUND(K{r}*V_Pct,2),0))'
        ve[f'N{r}'] = f'=IF(I{r}="","",ROUND(MAX(0,I{r}*V_Pct-L{r}-M{r}),2))'
        ve[f'O{r}'] = f'=IF(G{r}="","",IF(OR(G{r}<S_FYStart,G{r}>S_FYEnd),"Outside year",(YEAR(G{r})-YEAR(S_FYStart))*12+MONTH(G{r})-MONTH(S_FYStart)+1))'
    style_range(ve, 'G13:K312', fill=FILL_IN, border=BOX); style_range(ve, 'L13:O312', fill=FILL_CALC, border=BOX)
    style_range(ve, 'G13:G312', fmt=DATE); style_range(ve, 'I13:N312', fmt=MONEY)
    dv_list(ve, '=L_Veh', 'H13:H312')
    ve['Q4'] = 'Notes'; ve['Q4'].font = F_B
    for i, t in enumerate(['Parking for a business trip is 100% business: put it on the Expenses tab under Travel.',
                           'CRA limits car loan interest and lease costs for passenger vehicles each year. Your accountant applies them.',
                           'The vehicle purchase itself is claimed as CCA by your accountant, not here.',
                           'Total km must include personal driving, or the business % will be wrong.']):
        ve.cell(row=5 + i, column=17, value=t).font = F_S
    widths(ve, [12, 26, 30, 9, 3, 3, 12, 24, 14, 13, 13, 12, 12, 14, 9, 3, 80])
    ve.column_dimensions['A'].width = 38
    name(wb, 'V_Ded', "'Vehicle Log'!$N$13:$N$312"); name(wb, 'V_ITC', "'Vehicle Log'!$L$13:$L$312")
    name(wb, 'V_QST', "'Vehicle Log'!$M$13:$M$312"); name(wb, 'V_Mon', "'Vehicle Log'!$O$13:$O$312")
    name(wb, 'V_Tot', "'Vehicle Log'!$I$13:$I$312")

    # ------------------------------------------------------------------ Home Office
    ho = wb.create_sheet('Home Office', 5)
    title(ho, 'Home Office (business use of home)', 'For sole proprietors and partners. Fill in once a year with your annual totals.')
    ho['A3'] = 'Important: enter each home bill here ONLY. If the same bill is also on the Expenses tab, it is counted twice. Bills for a separate shop, studio or office go on Expenses.'
    ho['A3'].font = Font(name='Arial', size=10, bold=True, color='C00000')
    ho['A4'] = 'Area of your workspace (sq ft)'; ho['B4'] = 0
    ho['A5'] = 'Total finished area of your home (sq ft)'; ho['B5'] = 0
    ho['A6'] = 'Business use % of home'; ho['B6'] = '=IF(B5=0,0,MIN(1,B4/B5))'
    ho['A7'] = 'Is it your main place of business, or used only for business and to meet clients?'; ho['B7'] = 'Yes'
    dv_list(ho, '=L_YN', 'B7')
    for c in ('B4', 'B5', 'B7'): ho[c].fill = FILL_IN; ho[c].border = BOX
    ho['B6'].fill = FILL_CALC; ho['B6'].number_format = '0.0%'
    header(ho, 9, ['Home cost (whole year)', 'Annual total', 'Business share'])
    hcosts = ['Rent', 'Mortgage interest (not principal)', 'Property taxes', 'Home insurance', 'Electricity',
              'Heat (gas, oil)', 'Water', 'Internet (home share)', 'Maintenance and minor repairs', 'Condo fees', 'Other']
    for i, h in enumerate(hcosts):
        r = 10 + i
        ho.cell(row=r, column=1, value=h).border = BOX
        c = ho.cell(row=r, column=2, value=0); c.fill = FILL_IN; c.number_format = MONEY; c.border = BOX
        d = ho.cell(row=r, column=3, value=f'=IF($B$7="Yes",ROUND(B{r}*$B$6,2),0)'); d.fill = FILL_CALC; d.number_format = MONEY; d.border = BOX
    rt = 10 + len(hcosts)
    ho.cell(row=rt, column=1, value='Total business-use-of-home (T2125 line 9945)').font = F_B
    c = ho.cell(row=rt, column=3, value=f'=SUM(C10:C{rt-1})'); c.font = F_B; c.number_format = MONEY; c.fill = FILL_CALC
    name(wb, 'H_Total', f"'Home Office'!$C${rt}")
    ho.cell(row=rt + 2, column=1, value='Home office costs cannot create or increase a business loss. Any unused amount carries forward to next year. The Dashboard applies this limit.').font = F_S
    ho.cell(row=rt + 3, column=1, value='Corporations: the company usually reimburses or rents the space instead. Ask your accountant.').font = F_S
    widths(ho, [70, 16, 16])

    # ------------------------------------------------------------------ Dashboard
    db = wb.create_sheet('Dashboard', 1)
    title(db, 'Dashboard', None)
    db['A2'] = '=S_Business&" | "&S_Prov&" | "&S_Struct&" | Fiscal year "&TEXT(S_FYStart,"yyyy-mm-dd")&" to "&TEXT(S_FYEnd,"yyyy-mm-dd")'
    db['A2'].font = F_S
    header(db, 4, ['Month', 'Fiscal month', 'Income (before tax)', 'Expenses (deductible)', 'Vehicle (deductible)',
                   'Profit before home office', 'Profit so far this year', 'GST/HST collected', 'Input tax credits',
                   'GST/HST to set aside', 'PST/QST collected', 'QST refunds', 'PST/QST to set aside'])
    for m in range(1, 13):
        r = 4 + m
        db[f'A{r}'] = f'=EDATE(S_FYStart,{m-1})'; db[f'A{r}'].number_format = 'mmm yyyy'
        db[f'B{r}'] = m
        db[f'C{r}'] = f'=SUMIFS(I_Amt,I_Mon,B{r},I_Biz,"Yes")'
        db[f'D{r}'] = f'=SUMIFS(E_Ded,E_Mon,B{r})'
        db[f'E{r}'] = f'=SUMIFS(V_Ded,V_Mon,B{r})'
        db[f'F{r}'] = f'=C{r}-D{r}-E{r}'
        db[f'G{r}'] = f'=SUM($F$5:F{r})'
        db[f'H{r}'] = f'=SUMIFS(I_GST,I_Mon,B{r})'
        db[f'I{r}'] = f'=SUMIFS(E_ITC,E_Mon,B{r})+SUMIFS(V_ITC,V_Mon,B{r})'
        db[f'J{r}'] = f'=H{r}-I{r}'
        db[f'K{r}'] = f'=SUMIFS(I_PST,I_Mon,B{r})'
        db[f'L{r}'] = f'=SUMIFS(E_QST,E_Mon,B{r})+SUMIFS(V_QST,V_Mon,B{r})'
        db[f'M{r}'] = f'=K{r}-L{r}'
    style_range(db, 'A5:M16', border=BOX); style_range(db, 'C5:M16', fmt=MONEY0)
    db['A17'] = 'Total'; db['A17'].font = F_B
    for col in 'CDEFHIJKLM':
        db[f'{col}17'] = f'=SUM({col}5:{col}16)'; db[f'{col}17'].font = F_B; db[f'{col}17'].number_format = MONEY0
        db[f'{col}17'].fill = FILL_GOLD
    db['G17'] = '=F17'; db['G17'].number_format = MONEY0; db['G17'].fill = FILL_GOLD; db['G17'].font = F_B
    db['A20'] = 'Year so far'; db['A20'].font = Font(name='Arial', size=12, bold=True, color=INK)
    kp = [
        ('Profit before home office', '=F17'),
        ('Home office deduction (limited so it does not create a loss)', '=IF(S_Struct="Corporation (CCPC)",0,MAX(0,MIN(H_Total,F17)))'),
        ('Net business profit for tax', '=B21-B22'),
        ('Estimated income tax + CPP/QPP to set aside', "='Tax Estimate'!B44"),
        ('Suggested % of each month\'s profit to set aside', '=IF(B23<=0,0,B24/B23)'),
        ('GST/HST to set aside (this year)', '=J17'),
        ('PST/QST to set aside (this year)', '=M17'),
        ('Income items outside your fiscal year (check dates)', '=COUNTIF(I_Mon,"Outside year")'),
        ('Expense items outside your fiscal year (check dates)', '=COUNTIF(E_Mon,"Outside year")'),
        ('Expenses with no category', f'=SUMPRODUCT((E_Tot<>"")*(E_Cat=""))'),
    ]
    for i, (lab, f) in enumerate(kp):
        r = 21 + i
        db.cell(row=r, column=1, value=lab)
        c = db.cell(row=r, column=2, value=f); c.number_format = MONEY0; c.fill = FILL_GOLD; c.border = BOX; c.font = F_B
    db['B25'].number_format = '0.0%'
    for c in ('B28', 'B29', 'B30'): db[c].number_format = '0'
    db.conditional_formatting.add('B28:B30', FormulaRule(formula=['B28>0'], fill=PatternFill('solid', fgColor='F4CCCC')))
    db.conditional_formatting.add('F5:G16', FormulaRule(formula=['F5<0'], font=Font(color='C00000')))
    db['A33'] = 'Sales tax and income tax set-aside are estimates. They help you avoid surprises; your accountant confirms the final amounts.'
    db['A33'].font = F_S; db['A33'].alignment = Alignment(wrap_text=True, vertical='top'); db.merge_cells('A33:B34'); db.row_dimensions[33].height = 30
    widths(db, [56, 16, 14, 14, 13, 14, 14, 13, 13, 13, 13, 12, 13])
    db.freeze_panes = 'A5'
    # charts: real Excel charts that update with the entries
    cats = Reference(db, min_col=1, min_row=5, max_row=16)
    ch1 = BarChart(); ch1.type = 'col'; ch1.title = 'Profit by month'
    ch1.add_data(Reference(db, min_col=6, min_row=4, max_row=16), titles_from_data=True)
    ch1.set_categories(cats); ch1.legend = None
    ch1.y_axis.numFmt = '$#,##0'; ch1.y_axis.majorGridlines = None
    ch1.x_axis.number_format = 'mmm'; ch1.x_axis.delete = False; ch1.y_axis.delete = False
    ch1.series[0].graphicalProperties.solidFill = 'D9B86F'; ch1.series[0].graphicalProperties.line.solidFill = 'D9B86F'
    ch1.width = 18; ch1.height = 8.5
    db.add_chart(ch1, 'D20')
    ch2 = BarChart(); ch2.type = 'col'; ch2.grouping = 'clustered'; ch2.title = 'Income and expenses by month'
    ch2.add_data(Reference(db, min_col=3, min_row=4, max_row=16), titles_from_data=True)
    ch2.add_data(Reference(db, min_col=4, min_row=4, max_row=16), titles_from_data=True)
    ch2.set_categories(cats); ch2.legend.position = 'b'
    ch2.y_axis.numFmt = '$#,##0'; ch2.x_axis.number_format = 'mmm'; ch2.x_axis.delete = False; ch2.y_axis.delete = False
    ch2.series[0].graphicalProperties.solidFill = '111A22'; ch2.series[1].graphicalProperties.solidFill = 'C9C2B2'
    ch2.width = 18; ch2.height = 8.5
    db.add_chart(ch2, 'D38')

    # ------------------------------------------------------------------ Tax Estimate
    te = wb.create_sheet('Tax Estimate', 2)
    title(te, 'Income tax set-aside estimate', 'How much of your profit to keep aside for income tax and CPP/QPP. Calculated, nothing to type.')
    y = 'S_YCol'
    rows = [
        (4, 'Province', '=S_Code', None),
        (5, 'Structure', '=S_Struct', None),
        (6, 'Tax year', '=S_Year', '0'),
        (7, 'Net business profit (from Dashboard)', '=MAX(0,Dashboard!B23)', MONEY0),
        (8, 'Other income', '=S_OtherInc', MONEY0),
        (9, 'Employment earnings already in CPP/QPP', '=S_EmpPens', MONEY0),
        (11, 'CPP/QPP (self-employed, both shares)', None, None),
        (12, 'Employee rate in use', f'=IF(S_Pension="QPP",INDEX(P_QPPRate,{y}),INDEX(P_CPPRate,{y}))', PCT),
        (13, 'Enhancement part of rate', f'=IF(S_Pension="QPP",INDEX(P_QPPEnh,{y}),INDEX(P_CPPEnh,{y}))', PCT),
        (14, 'Base contribution (first ceiling)', f'=IF(S_Struct="Corporation (CCPC)",0,2*B12*MAX(0,MIN(B9+B7,INDEX(P_YMPE,{y}))-MAX(B9,INDEX(P_Exempt,{y}))))', MONEY),
        (15, 'Second contribution (CPP2/QPP2)', f'=IF(S_Struct="Corporation (CCPC)",0,2*INDEX(P_CPP2,{y})*MAX(0,MIN(B9+B7,INDEX(P_YAMPE,{y}))-MAX(B9,INDEX(P_YMPE,{y}))))', MONEY),
        (16, 'QPIP (Quebec only)', f'=IF(AND(S_Pension="QPP",S_Struct<>"Corporation (CCPC)"),ROUND(INDEX(P_QPIP,{y})*MIN(B7,INDEX(P_QPIPMax,{y})),2),0)', MONEY),
        (17, 'Total CPP/QPP and QPIP', '=B14+B15+B16', MONEY),
        (18, 'Deduction: employer half + enhanced part', '=B14/2+B14/2*IF(B12=0,0,B13/B12)+B15/2+B16*0.4378', MONEY),
        (19, 'Credit base: rest of employee half', '=B14/2*IF(B12=0,0,1-B13/B12)', MONEY),
        (21, 'Income tax', None, None),
        (22, 'Taxable income with the business', '=MAX(0,B8+B7-B18)', MONEY0),
        (23, 'Taxable income without the business', '=B8', MONEY0),
        (24, 'Federal tax before credits, with business', '=SUMPRODUCT((B22>B48:I48)*(B22-B48:I48)*B49:I49)', MONEY),
        (25, 'Federal tax before credits, without business', '=SUMPRODUCT((B23>B48:I48)*(B23-B48:I48)*B49:I49)', MONEY),
        (26, 'Provincial tax before credits, with business', '=SUMPRODUCT((B22>B50:I50)*(B22-B50:I50)*B51:I51)', MONEY),
        (27, 'Provincial tax before credits, without business', '=SUMPRODUCT((B23>B50:I50)*(B23-B50:I50)*B51:I51)', MONEY),
        (28, 'Federal tax after basic personal and CPP/QPP credits, with business',
         f'=MAX(0,B24-(INDEX(P_FedBPA,{y})+B19)*INDEX(P_FedLow,{y}))*IF(S_Code="QC",1-INDEX(P_QCAbate,{y}),1)', MONEY),
        (29, 'Federal tax after credits, without business',
         f'=MAX(0,B25-INDEX(P_FedBPA,{y})*INDEX(P_FedLow,{y}))*IF(S_Code="QC",1-INDEX(P_QCAbate,{y}),1)', MONEY),
        (30, 'Provincial tax after credits, with business',
         '=MAX(0,B26-(IF(S_YCol=1,INDEX(R_BPA26,S_Row),INDEX(R_BPA27,S_Row))+B19)*INDEX(R_Low,S_Row))', MONEY),
        (31, 'Provincial tax after credits, without business',
         '=MAX(0,B27-IF(S_YCol=1,INDEX(R_BPA26,S_Row),INDEX(R_BPA27,S_Row))*INDEX(R_Low,S_Row))', MONEY),
        (32, 'Ontario surtax and Health Premium, with business',
         f'=IF(S_Code="ON",0.2*MAX(0,B30-INDEX(P_ONS1,{y}))+0.36*MAX(0,B30-INDEX(P_ONS2,{y}))+{{OHP22}},0)', MONEY),
        (33, 'Ontario surtax and Health Premium, without business',
         f'=IF(S_Code="ON",0.2*MAX(0,B31-INDEX(P_ONS1,{y}))+0.36*MAX(0,B31-INDEX(P_ONS2,{y}))+{{OHP23}},0)', MONEY),
        (34, 'Income tax with business', '=B28+B30+B32', MONEY),
        (35, 'Income tax without business', '=B29+B31+B33', MONEY),
        (36, 'Extra income tax because of the business', '=IF(S_Struct="Corporation (CCPC)",0,MAX(0,B34-B35))', MONEY),
        (38, 'Corporation (CCPC)', None, None),
        (39, 'Small business rate (federal + provincial)', f'=INDEX(P_FedSBD,{y})+INDEX(R_SBD,S_Row)', PCT),
        (40, 'Corporate tax on profit (up to $500,000)', '=IF(S_Struct="Corporation (CCPC)",ROUND(MIN(B7,500000)*B39,2),0)', MONEY),
        (41, 'Profit over $500,000 (taxed at the general rate; ask your accountant)', '=IF(S_Struct="Corporation (CCPC)",MAX(0,B7-500000),0)', MONEY0),
        (43, 'Summary', None, None),
        (44, 'Total to set aside for the year', '=ROUND(B36+B17+B40,0)', MONEY0),
        (45, 'As a % of profit', '=IF(B7=0,0,B44/B7)', '0.0%'),
    ]
    def ohp(x):
        return (f'IF({x}<=20000,0,IF({x}<=25000,({x}-20000)*0.06,IF({x}<=36000,300,IF({x}<=38500,300+({x}-36000)*0.06,'
                f'IF({x}<=48000,450,IF({x}<=48600,450+({x}-48000)*0.25,IF({x}<=72000,600,IF({x}<=72600,600+({x}-72000)*0.25,'
                f'IF({x}<=200000,750,IF({x}<=200600,750+({x}-200000)*0.25,900))))))))))')
    for r, lab, f, fmt in rows:
        c = te.cell(row=r, column=1, value=lab)
        if f is None:
            c.font = Font(name='Arial', size=12, bold=True, color=INK); continue
        f = f.replace('{OHP22}', ohp('B22')).replace('{OHP23}', ohp('B23'))
        v = te.cell(row=r, column=2, value=f); v.fill = FILL_CALC; v.border = BOX
        if fmt: v.number_format = fmt
    te['B44'].fill = FILL_GOLD; te['B44'].font = F_B; te['A44'].font = F_B
    te['A18'].comment = Comment('Self-employed people deduct the employer half and the enhanced part of the employee half, and claim a credit on the rest. QPIP: the self-employed deduct the part above the employee rate (about 43.78%).', 'Metarithmika')
    te['A47'] = 'Brackets in use (from the Brackets tab)'; te['A47'].font = F_B
    te['A48'] = 'Federal: starts at'; te['A49'] = 'Federal: step in rate'
    te['A50'] = 'Provincial: starts at'; te['A51'] = 'Provincial: step in rate'
    for k in range(8):
        for rr, nm, fmt, prov in ((48, 'B_FThr', MONEY0, False), (49, 'B_FStep', PCT, False), (50, 'B_Thr', MONEY0, True), (51, 'B_Step', PCT, True)):
            idx = f'S_Row,{k+1}' if prov else f'1,{k+1}'
            c = te.cell(row=rr, column=2 + k, value=f'=IF(S_YCol=1,INDEX({nm}2026,{idx}),INDEX({nm}2027,{idx}))')
            c.number_format = fmt; c.fill = FILL_CALC
    te['A53'] = ('Not included: other credits (RRSP, dependants, tuition, medical), the federal basic personal amount reduction above about $181,000, '
                 'provincial low-income tax reductions, and instalment interest.')
    te['A53'].font = F_S; te['A53'].alignment = Alignment(wrap_text=True)
    widths(te, [62, 16] + [12] * 11)

    # ------------------------------------------------------------------ Sales Tax
    st = wb.create_sheet('Sales Tax', 3)
    title(st, 'Sales tax returns', 'GST/HST by filing period, and your provincial sales tax. Amounts come from Income, Expenses and Vehicle Log.')
    header(st, 4, ['Period', 'Period starts', 'Period ends', 'GST/HST collected', 'Input tax credits', 'Net GST/HST to pay (refund if negative)',
                   'Return and payment due', 'PST/QST collected', 'QST refunds', 'Net PST/QST to remit', 'PST/QST due', 'Note'])
    for p in range(1, 13):
        r = 4 + p
        months_per = 'IF(S_Freq="Monthly",1,IF(S_Freq="Quarterly",3,12))'
        st[f'A{r}'] = f'=IF({p}>12/{months_per},"",{p})'
        st[f'B{r}'] = f'=IF(A{r}="","",EDATE(S_FYStart,(A{r}-1)*{months_per}))'
        st[f'C{r}'] = f'=IF(A{r}="","",EDATE(B{r},{months_per})-1)'
        lo, hi = f'(A{r}-1)*{months_per}+1', f'A{r}*{months_per}'
        st[f'D{r}'] = f'=IF(A{r}="","",SUMIFS(Dashboard!$H$5:$H$16,Dashboard!$B$5:$B$16,">="&{lo},Dashboard!$B$5:$B$16,"<="&{hi}))'
        st[f'E{r}'] = f'=IF(A{r}="","",SUMIFS(Dashboard!$I$5:$I$16,Dashboard!$B$5:$B$16,">="&{lo},Dashboard!$B$5:$B$16,"<="&{hi}))'
        st[f'F{r}'] = f'=IF(A{r}="","",D{r}-E{r})'
        st[f'G{r}'] = (f'=IF(A{r}="","",IF(S_Freq="Annual",IF(AND(S_Struct<>"Corporation (CCPC)",MONTH(C{r})=12),'
                       f'"Pay by "&TEXT(DATE(YEAR(C{r})+1,4,30),"yyyy-mm-dd")&", file by "&TEXT(DATE(YEAR(C{r})+1,6,15),"yyyy-mm-dd"),'
                       f'TEXT(EOMONTH(C{r},3),"yyyy-mm-dd")),TEXT(EOMONTH(C{r},1),"yyyy-mm-dd")))')
        st[f'H{r}'] = f'=IF(A{r}="","",SUMIFS(Dashboard!$K$5:$K$16,Dashboard!$B$5:$B$16,">="&{lo},Dashboard!$B$5:$B$16,"<="&{hi}))'
        st[f'I{r}'] = f'=IF(A{r}="","",SUMIFS(Dashboard!$L$5:$L$16,Dashboard!$B$5:$B$16,">="&{lo},Dashboard!$B$5:$B$16,"<="&{hi}))'
        st[f'J{r}'] = f'=IF(A{r}="","",H{r}-I{r})'
        st[f'K{r}'] = (f'=IF(OR(A{r}="",S_PSTRate=0),"",IF(S_Code="QC",G{r},IF(INDEX(R_PSTDue,S_Row)="20th of month after the period",'
                       f'TEXT(DATE(YEAR(C{r}),MONTH(C{r})+1,20),"yyyy-mm-dd"),TEXT(EOMONTH(C{r},1),"yyyy-mm-dd"))))')
        st[f'L{r}'] = f'=IF(OR(A{r}="",S_PSTRate=0,S_Code="QC"),"","Your province may set a different PST filing period. Check your PST account.")'
    style_range(st, 'A5:L16', fill=FILL_CALC, border=BOX)
    style_range(st, 'B5:C16', fmt=DATE); style_range(st, 'D5:F16', fmt=MONEY); style_range(st, 'H5:J16', fmt=MONEY)
    st['A18'] = 'Total'; st['A18'].font = F_B
    for col in 'DEFHIJ':
        st[f'{col}18'] = f'=SUM({col}5:{col}16)'; st[f'{col}18'].number_format = MONEY; st[f'{col}18'].font = F_B; st[f'{col}18'].fill = FILL_GOLD
    st['A20'] = ('Due dates: monthly and quarterly filers file and pay one month after the period ends. Annual filers: three months after year end; '
                 'sole proprietors with a December 31 year end pay by April 30 and file by June 15. Quebec: file QST with Revenu Québec on the same schedule.')
    st['A20'].font = F_S; st['A20'].alignment = Alignment(wrap_text=True); st.row_dimensions[20].height = 40
    st.merge_cells('A20:L20')
    widths(st, [8, 12, 12, 14, 14, 18, 34, 14, 12, 14, 12, 60])
    st.freeze_panes = 'A5'

    # ------------------------------------------------------------------ Deadlines
    dl = wb.create_sheet('Deadlines', 4)
    title(dl, 'Deadline calendar', 'Rows that apply to your province and structure are marked Yes. Dates follow the tax year on Setup.')
    header(dl, 4, ['Date', 'What is due', 'Who', 'Province', 'Applies to you?', 'Source'])
    Y = 'S_Year'
    dls = [
        (f'=DATE({Y},3,15)', 'Income tax instalment 1 (if you owed over $3,000; $1,800 in Quebec)', 'Unincorporated', 'ALL', 'canada.ca/taxes-instalments'),
        (f'=DATE({Y},6,15)', 'Income tax instalment 2', 'Unincorporated', 'ALL', 'canada.ca/taxes-instalments'),
        (f'=DATE({Y},9,15)', 'Income tax instalment 3', 'Unincorporated', 'ALL', 'canada.ca/taxes-instalments'),
        (f'=DATE({Y},12,15)', 'Income tax instalment 4', 'Unincorporated', 'ALL', 'canada.ca/taxes-instalments'),
        (f'=DATE({Y}+1,1,0)+60', 'RRSP contribution deadline for this tax year', 'Unincorporated', 'ALL', 'canada.ca/rrsp'),
        (f'=EOMONTH(DATE({Y}+1,2,1),0)', 'T4, T4A and T5018 slips to employees/contractors and CRA', 'Everyone with payroll or contractors', 'ALL', 'canada.ca/payroll'),
        (f'=EOMONTH(DATE({Y}+1,2,1),0)', 'RL-1 slips (Quebec payroll) to employees and Revenu Québec', 'Everyone with payroll', 'QC', 'revenuquebec.ca'),
        (f'=DATE({Y}+1,4,30)', 'Pay your personal income tax balance (and annual GST/HST if a sole proprietor)', 'Unincorporated', 'ALL', 'canada.ca/taxes'),
        (f'=DATE({Y}+1,4,30)', 'Quebec: pay TP-1 balance to Revenu Québec', 'Unincorporated', 'QC', 'revenuquebec.ca'),
        (f'=DATE({Y}+1,6,15)', 'File your T1 return with T2125 (self-employed)', 'Unincorporated', 'ALL', 'canada.ca/taxes'),
        (f'=DATE({Y}+1,6,15)', 'Quebec: file TP-1 return (self-employed)', 'Unincorporated', 'QC', 'revenuquebec.ca'),
        ('=EOMONTH(S_FYEnd,3)', 'Corporation: pay corporate tax balance (CCPC with the small business deduction)', 'Corporation', 'ALL', 'canada.ca/corporation-tax'),
        ('=EOMONTH(S_FYEnd,6)', 'Corporation: file T2 return (and CO-17 in Quebec, AT1 in Alberta)', 'Corporation', 'ALL', 'canada.ca/corporation-tax'),
        (f'=DATE({Y}+1,3,15)', 'Ontario Employer Health Tax annual return (only if payroll is over $1 million)', 'Everyone with payroll', 'ON', 'ontario.ca/eht'),
        (f'=DATE({Y}+1,3,31)', 'BC Employer Health Tax annual return (if payroll is over the exemption)', 'Everyone with payroll', 'BC', 'gov.bc.ca/eht'),
        (f'=DATE({Y}+1,3,31)', 'Manitoba Health and Post-Secondary Education Tax Levy annual return (if over the exemption)', 'Everyone with payroll', 'MB', 'gov.mb.ca/finance'),
        (f'=DATE({Y}+1,3,31)', 'Newfoundland and Labrador Health and Post-Secondary Education Tax annual return (if over the exemption)', 'Everyone with payroll', 'NL', 'gov.nl.ca/fin'),
        (f'=EOMONTH(DATE({Y}+1,2,1),0)', 'NWT payroll tax annual return', 'Everyone with payroll', 'NT', 'fin.gov.nt.ca'),
        (f'=EOMONTH(DATE({Y}+1,2,1),0)', 'Nunavut payroll tax annual return', 'Everyone with payroll', 'NU', 'gov.nu.ca/finance'),
        ('Monthly, 15th', 'Payroll source deductions (CPP/QPP, EI, income tax) for the previous month', 'Everyone with payroll', 'ALL', 'canada.ca/payroll'),
        ('Each period', 'GST/HST return: see the Sales Tax tab', 'GST/HST registrants', 'ALL', 'canada.ca/gst-hst'),
        ('Each period', 'PST / RST / QST return: see the Sales Tax tab', 'PST/QST registrants', 'BC MB SK QC', 'Provincial finance ministry'),
        ('Each year', 'Workers\' compensation annual report (WSIB, WorkSafeBC, WCB, CNESST...)', 'Everyone with workers', 'ALL', 'Your provincial board'),
    ]
    for i, (d, what, who, prov, srcx) in enumerate(dls):
        r = 5 + i
        c = dl.cell(row=r, column=1, value=d); c.number_format = DATE
        dl.cell(row=r, column=2, value=what); dl.cell(row=r, column=3, value=who)
        dl.cell(row=r, column=4, value=prov); dl.cell(row=r, column=6, value=srcx).font = F_S
        dl.cell(row=r, column=5, value=(f'=IF(OR(D{r}="ALL",ISNUMBER(SEARCH(S_Code,D{r}))),'
                                         f'IF(C{r}="Unincorporated",IF(S_Struct="Corporation (CCPC)","No","Yes"),'
                                         f'IF(C{r}="Corporation",IF(S_Struct="Corporation (CCPC)","Yes","No"),"If it applies")),"No")'))
    end = 4 + len(dls)
    style_range(dl, f'A5:F{end}', border=BOX)
    style_range(dl, f'A5:B{end}', align=Alignment(wrap_text=True, vertical='top'))
    dl.conditional_formatting.add(f'A5:F{end}', FormulaRule(formula=['$E5="No"'], font=Font(color='AAAAAA')))
    dl.conditional_formatting.add(f'A5:F{end}', FormulaRule(formula=['$E5="Yes"'], fill=PatternFill('solid', fgColor='E2F0D9')))
    dl.cell(row=end + 2, column=1, value='If a date falls on a weekend or holiday, CRA accepts it the next business day. Always confirm on canada.ca.').font = F_S
    widths(dl, [14, 70, 26, 12, 14, 30])

    # ------------------------------------------------------------------ Year-End Pack
    ye = wb.create_sheet('Year-End Pack', 5)
    title(ye, 'Year-End Pack for your accountant', None)
    ye['A2'] = '=S_Business&" | "&S_Prov&" | "&S_Struct&" | "&TEXT(S_FYStart,"yyyy-mm-dd")&" to "&TEXT(S_FYEnd,"yyyy-mm-dd")'
    ye['A2'].font = F_S
    header(ye, 4, ['Item', 'T2125 line', 'Amount'])
    r = 5
    for n, l, _ in INCOME_CATS[:-1]:
        ye.cell(row=r, column=1, value=n); ye.cell(row=r, column=2, value=l)
        ye.cell(row=r, column=3, value=f'=SUMIFS(I_Amt,I_Cat,A{r},I_Mon,">=1")').number_format = MONEY
        r += 1
    ye.cell(row=r, column=1, value='Gross business income').font = F_B
    gi = r
    ye.cell(row=r, column=3, value=f'=SUM(C5:C{r-1})').number_format = MONEY; ye.cell(row=r, column=3).font = F_B
    r += 2
    es = r
    for n, l, d, t in EXP_CATS:
        ye.cell(row=r, column=1, value=n); ye.cell(row=r, column=2, value=l)
        ye.cell(row=r, column=3, value=f'=SUMIFS(E_Ded,E_Cat,A{r},E_Mon,">=1")').number_format = MONEY
        r += 1
    ye.cell(row=r, column=1, value='Motor vehicle expenses (business share, before CCA)'); ye.cell(row=r, column=2, value='9281')
    ye.cell(row=r, column=3, value='=Dashboard!E17').number_format = MONEY; r += 1
    ye.cell(row=r, column=1, value='Business-use-of-home expenses (after limit)'); ye.cell(row=r, column=2, value='9945')
    ye.cell(row=r, column=3, value='=Dashboard!B22').number_format = MONEY; r += 1
    ye.cell(row=r, column=1, value='Total deductible expenses').font = F_B
    ye.cell(row=r, column=3, value=f'=SUM(C{es}:C{r-1})').number_format = MONEY; ye.cell(row=r, column=3).font = F_B
    te_r = r; r += 1
    ye.cell(row=r, column=1, value='Net business income (before CCA)').font = F_B
    ye.cell(row=r, column=3, value=f'=C{gi}-C{te_r}').number_format = MONEY; ye.cell(row=r, column=3).fill = FILL_GOLD
    ye.cell(row=r, column=3).font = F_B; r += 1
    ye.cell(row=r, column=1, value='Check: matches the Dashboard').font = F_S
    ye.cell(row=r, column=3, value=f'=IF(ABS(C{r-1}-Dashboard!B23)<0.01,"OK","Check entries")').font = F_S
    r += 2
    ye.cell(row=r, column=1, value='Sales tax summary').font = F_B; r += 1
    for lab, f in [('GST/HST collected', "='Sales Tax'!D18"), ('Input tax credits', "='Sales Tax'!E18"),
                   ('Net GST/HST for the year', "='Sales Tax'!F18"), ('PST/QST collected', "='Sales Tax'!H18"),
                   ('QST refunds', "='Sales Tax'!I18")]:
        ye.cell(row=r, column=1, value=lab); ye.cell(row=r, column=3, value=f).number_format = MONEY; r += 1
    r += 1
    ye.cell(row=r, column=1, value='Checklist: send these with this file').font = F_B; r += 1
    for t in ['Bank and credit card statements for every month of the year', 'Receipts for expenses over $50 (photos are fine)',
              'Vehicle logbook and odometer readings', 'Equipment bought or sold this year (date, price)',
              'T4, T4A or RL slips you received', 'Instalments you paid this year', 'GST/HST and PST/QST returns you filed',
              'Loans: year-end balance and interest paid', 'Inventory count at year end (if you sell products)']:
        ye.cell(row=r, column=1, value='☐ ' + t); r += 1
    style_range(ye, f'A5:C{te_r+1}', border=BOX)
    widths(ye, [60, 14, 16])

    # ------------------------------------------------------------------ Cash Flow Planner
    cf = wb.create_sheet('Cash Flow', 6)
    title(cf, '12-month Cash Flow Planner', 'Type your forecast in yellow. Actuals fill in from your records. Watch the lowest month.')
    header(cf, 4, ['Month', 'Fiscal month', 'Cash in: forecast', 'Cash out: forecast', 'Cash in: actual', 'Cash out: actual',
                   'Use actual?', 'Opening cash', 'Closing cash', 'Warning'])
    cf['L4'] = 'Low cash warning below'; cf['L4'].font = F_B
    cf['M4'] = 2000; cf['M4'].fill = FILL_IN; cf['M4'].number_format = MONEY0
    for m in range(1, 13):
        r = 4 + m
        cf[f'A{r}'] = f'=EDATE(S_FYStart,{m-1})'; cf[f'A{r}'].number_format = 'mmm yyyy'
        cf[f'B{r}'] = m
        cf[f'E{r}'] = f'=SUMIFS(I_Tot,I_Mon,B{r})'
        cf[f'F{r}'] = f'=SUMIFS(E_Tot,E_Mon,B{r})+SUMIFS(V_Tot,V_Mon,B{r})'
        cf[f'G{r}'] = f'=IF(OR(E{r}<>0,F{r}<>0),"Yes","No")'
        cf[f'H{r}'] = '=S_OpenCash' if m == 1 else f'=I{r-1}'
        cf[f'I{r}'] = f'=H{r}+IF(G{r}="Yes",E{r}-F{r},C{r}-D{r})'
        cf[f'J{r}'] = f'=IF(I{r}<$M$4,"Low cash: plan ahead","")'
        for col in 'CD': cf[f'{col}{r}'] = 0
    style_range(cf, 'C5:D16', fill=FILL_IN); style_range(cf, 'E5:J16', fill=FILL_CALC)
    style_range(cf, 'A5:J16', border=BOX); style_range(cf, 'C5:F16', fmt=MONEY0); style_range(cf, 'H5:I16', fmt=MONEY0)
    cf['A18'] = 'Lowest closing cash'; cf['A18'].font = F_B
    cf['B18'] = '=MIN(I5:I16)'; cf['B18'].number_format = MONEY0; cf['B18'].fill = FILL_GOLD
    cf['A19'] = 'In month'; cf['B19'] = '=INDEX(A5:A16,MATCH(B18,I5:I16,0))'; cf['B19'].number_format = 'mmm yyyy'
    cf['A21'] = 'Actuals include sales tax collected and paid, because that is real cash. Remember to keep it aside for your returns.'
    cf['A21'].font = F_S
    cf.conditional_formatting.add('I5:I16', FormulaRule(formula=['I5<$M$4'], fill=PatternFill('solid', fgColor='F4CCCC')))
    widths(cf, [22, 10, 14, 14, 14, 14, 10, 14, 14, 22, 3, 22, 12])

    # sheet order
    order = ['Start Here', 'Setup', 'Dashboard', 'Income', 'Expenses', 'Vehicle Log', 'Home Office', 'Sales Tax',
             'Tax Estimate', 'Cash Flow', 'Deadlines', 'Year-End Pack', 'Rates', 'Brackets', 'Lists']
    wb._sheets = [wb[n] for n in order]
    for s in wb.worksheets:
        s.sheet_properties.tabColor = GOLD if s.title in ('Setup', 'Income', 'Expenses', 'Vehicle Log', 'Home Office', 'Cash Flow') else INK
    wb.active = 0

    if example:
        example(wb)
    wb.save(path)


if __name__ == '__main__':
    build(sys.argv[1])
