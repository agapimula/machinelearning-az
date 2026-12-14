"""Independent re-computation of the kit's results, across provinces / structures / years."""
import json, random, subprocess, sys, datetime as dt, os, shutil, itertools
from openpyxl import load_workbook
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_sb as B

SK = '/root/.claude/skills/synced/3d694636-194f-4998-be90-f1dcc71f9bc8_afb0051c-e978-4cbe-89c6-1b699da55c74/xlsx/scripts/recalc.py'
BR = B.BR
P = {p[0]: p for p in B.PROV}
NAMES = {p[0]: p[1] for p in B.PROV}
EXP = {e[0]: e for e in B.EXP_CATS}


def brk(x, table):
    t = 0
    for i, (th, rt) in enumerate(table):
        nxt = table[i + 1][0] if i + 1 < len(table) else 1e18
        if x > th: t += (min(x, nxt) - th) * rt
    return t


def indep_tax(x, code, yr, cb=0):
    fedBPA = 16452 if yr == '2026' else 16879
    fed = max(0, brk(x, BR['FED'][yr]) - .14 * (fedBPA + cb))
    if code == 'QC': fed *= (1 - .165)
    p = P[code]; bpa = p[9] if yr == '2026' else p[10]
    basic = max(0, brk(x, BR[code][yr]['prov']) - p[11] * (bpa + cb))
    if code == 'ON':
        # surtax thresholds implied by TaxTips: surtax starts at 94,907/111,814 (2026), 96,892/114,166 (2027)
        s1, s2 = (94907, 111814) if yr == '2026' else (96892, 114166)
        t1 = brk(s1, BR['ON'][yr]['prov']) - p[11] * bpa
        t2 = brk(s2, BR['ON'][yr]['prov']) - p[11] * bpa
        basic += .20 * max(0, basic - t1) + .36 * max(0, basic - t2)
    return fed + basic


def ohp(x):
    for lo, hi, base, rate in [(0, 20000, 0, 0), (20000, 25000, 0, .06), (25000, 36000, 300, 0), (36000, 38500, 300, .06),
                               (38500, 48000, 450, 0), (48000, 48600, 450, .25), (48600, 72000, 600, 0), (72000, 72600, 600, .25),
                               (72600, 200000, 750, 0), (200000, 200600, 750, .25)]:
        if x <= hi: return base + (x - lo) * rate
    return 900


def scenario(seed, code, struct, yr, freq, gstreg, pstreg, fymonth):
    rnd = random.Random(seed)
    fy = dt.date(int(yr), fymonth, 1)
    def rdate():
        return fy + dt.timedelta(days=rnd.randint(0, 364))
    inc = []
    for _ in range(rnd.randint(15, 60)):
        inc.append((rdate(), 'Client', 'Work', rnd.choice([c[0] for c in B.INCOME_CATS]),
                    rnd.choice(B.TAX_CODES), round(rnd.uniform(200, 6000), 2),
                    round(rnd.uniform(5, 50), 2) if rnd.random() < .05 else None))
    exp = []
    for _ in range(rnd.randint(20, 80)):
        cat = rnd.choice(list(EXP))
        tot = round(rnd.uniform(10, 2500), 2)
        gst = round(tot * rnd.choice([0, .05, .13, .15]) / 1.15, 2)
        pst = round(tot * rnd.choice([0, 0, .07, .09975]) / 1.15, 2)
        pct = rnd.choice([None, None, None, .5, .8, 1])
        exp.append((rdate(), 'Vendor', 'Thing', cat, tot, gst, pst, pct))
    veh_odo = (10000, 10000 + rnd.randint(5000, 30000))
    trips = [(rdate(), 'A-B', 'Client', rnd.randint(5, 300)) for _ in range(rnd.randint(0, 30))]
    vcost = [(rdate(), rnd.choice(B.VEH_TYPES), round(rnd.uniform(20, 900), 2), 0, 0) for _ in range(rnd.randint(0, 15))]
    vcost = [(d, t, x, round(x * .05, 2), 0) for d, t, x, _, _ in vcost]
    home = (rnd.choice([0, 120, 200]), 1200, [rnd.choice([0, 1500, 18000]), 0, 0, 900, 1100, 800, 300, 960, 0, 0, 0])
    other = rnd.choice([0, 0, 25000, 60000]); emp = other if rnd.random() < .7 else 0
    return dict(code=code, struct=struct, yr=yr, freq=freq, gstreg=gstreg, pstreg=pstreg, fy=fy, inc=inc, exp=exp,
                odo=veh_odo, trips=trips, vcost=vcost, home=home, other=other, emp=emp, cash=rnd.choice([0, 5000]))


def fill(wb, s):
    su = wb['Setup']
    su['B4'] = 'Test'; su['B5'] = NAMES[s['code']]; su['B6'] = s['struct']; su['B7'] = int(s['yr'])
    su['B8'] = s['fy']; su['B9'] = s['gstreg']; su['B10'] = s['freq']; su['B11'] = s['pstreg']
    su['B12'] = s['other']; su['B13'] = s['emp']; su['B14'] = s['cash']
    ws = wb['Income']
    for i, row in enumerate(s['inc']):
        r = 5 + i
        for j, v in enumerate(row[:6]): ws.cell(row=r, column=1 + j, value=v)
        if row[6] is not None: ws.cell(row=r, column=7, value=row[6])
    ws = wb['Expenses']
    for i, row in enumerate(s['exp']):
        for j, v in enumerate(row): ws.cell(row=5 + i, column=1 + j, value=v)
    ws = wb['Vehicle Log']; ws['B4'], ws['B5'] = s['odo']
    for i, row in enumerate(s['trips']):
        for j, v in enumerate(row): ws.cell(row=13 + i, column=1 + j, value=v)
    for i, row in enumerate(s['vcost']):
        for j, v in enumerate(row): ws.cell(row=13 + i, column=7 + j, value=v)
    ws = wb['Home Office']; ws['B4'], ws['B5'] = s['home'][0], s['home'][1]
    for i, v in enumerate(s['home'][2]): ws.cell(row=10 + i, column=2, value=v)


def expected(s):
    p = P[s['code']]; yr = s['yr']; corp = s['struct'].startswith('Corp')
    gstrate = p[3] if s['gstreg'] == 'Yes' else 0
    pstrate = p[4] if (s['pstreg'] == 'Yes' and p[4] > 0) else 0
    precov = s['pstreg'] == 'Yes' and p[6] == 'Yes'
    fy = s['fy']; fye = dt.date(fy.year + 1, fy.month, 1) - dt.timedelta(days=1)
    def mon(d):
        return (d.year - fy.year) * 12 + d.month - fy.month + 1 if fy <= d <= fye else None
    m_inc = [0] * 13; m_gst = [0] * 13; m_pst = [0] * 13; m_ded = [0] * 13; m_itc = [0] * 13; m_qst = [0] * 13; m_veh = [0] * 13
    for d, _, _, cat, code, amt, ovr in s['inc']:
        m = mon(d)
        g = ovr if ovr is not None else (0 if code == 'No sales tax (zero-rated or exempt)' else round(amt * gstrate + 1e-9, 2))
        ps = round(amt * pstrate + 1e-9, 2) if code == 'Taxable: all my sales taxes' else 0
        if m:
            if not cat.startswith('Not business'): m_inc[m] += amt
            m_gst[m] += g; m_pst[m] += ps
    for d, _, _, cat, tot, gst, pst, pct in s['exp']:
        m = mon(d); pc = 1 if pct is None else pct
        _, _, dedp, itcp = EXP[cat]
        itc = round(gst * pc * itcp + 1e-9, 2) if s['gstreg'] == 'Yes' else 0
        q = round(pst * pc * itcp + 1e-9, 2) if precov else 0
        ded = round(max(0, tot * pc - itc - q) * dedp + 1e-9, 2)
        if m: m_ded[m] += ded; m_itc[m] += itc; m_qst[m] += q
    tot_km = s['odo'][1] - s['odo'][0]; bkm = sum(t[3] for t in s['trips'])
    vp = min(1, bkm / tot_km) if tot_km else 0
    for d, _, tot, gst, pst in s['vcost']:
        m = mon(d)
        itc = round(gst * vp + 1e-9, 2) if s['gstreg'] == 'Yes' else 0
        q = round(pst * vp + 1e-9, 2) if precov else 0
        if m: m_veh[m] += round(max(0, tot * vp - itc - q) + 1e-9, 2); m_itc[m] += itc; m_qst[m] += q
    prof0 = sum(m_inc) - sum(m_ded) - sum(m_veh)
    hp = min(1, s['home'][0] / s['home'][1]) if s['home'][1] else 0
    htot = sum(round(v * hp + 1e-9, 2) for v in s['home'][2])
    hded = 0 if corp else max(0, min(htot, prof0))
    net = prof0 - hded
    P7 = max(0, net)
    yi = 0 if yr == '2026' else 1
    ympe = [74600, 76700][yi]; yampe = [85000, 87400][yi]
    qc = s['code'] == 'QC'
    rate = .063 if qc else [.0595, .0575][yi]
    E = s['emp']
    if corp:
        cpp1 = cpp2 = qpip = 0
    else:
        cpp1 = 2 * rate * max(0, min(E + P7, ympe) - max(E, 3500))
        cpp2 = 2 * .04 * max(0, min(E + P7, yampe) - max(E, ympe))
        qpip = round(.00878 * min(P7, 98000), 2) if qc else 0
    ded = cpp1 / 2 + cpp1 / 2 * (.01 / rate) + cpp2 / 2 + qpip * .4378
    cred_base = cpp1 / 2 * (1 - .01 / rate)
    fedlow = .14 * ((1 - .165) if qc else 1)
    x1 = max(0, s['other'] + P7 - ded); x0 = s['other']
    fedBPA = [16452, 16879][yi]; bpa = p[9 + yi]
    def tax_kit_style(x, credit_extra):
        # independent separate-table tax, credits applied inside the separate calculation
        t = indep_tax(x, s['code'], yr)
        return max(0, t - credit_extra)
    t1 = indep_tax(x1, s['code'], yr, cred_base) + (ohp(x1) if s['code'] == 'ON' else 0)
    t0 = indep_tax(x0, s['code'], yr) + (ohp(x0) if s['code'] == 'ON' else 0)
    extra = 0 if corp else max(0, t1 - t0)
    corp_tax = round(min(P7, 500000) * (.09 + p[8]), 2) if corp else 0
    setaside = round(extra + cpp1 + cpp2 + qpip + corp_tax)
    return dict(income=sum(m_inc), ded=sum(m_ded), veh=sum(m_veh), gst=sum(m_gst), itc=sum(m_itc), pst=sum(m_pst),
                qst=sum(m_qst), home=hded, net=net, cpp=cpp1 + cpp2 + qpip, setaside=setaside, x1=x1)


def run(s, path):
    B.build(path, example=lambda wb: fill(wb, s))
    out = subprocess.run(['python3', SK, path, '120'], capture_output=True, text=True).stdout
    res = json.loads(out)
    wb = load_workbook(path, data_only=True)
    db = wb['Dashboard']; te = wb['Tax Estimate']; st = wb['Sales Tax']; ye = wb['Year-End Pack']
    got = dict(income=db['C17'].value, ded=db['D17'].value, veh=db['E17'].value, gst=db['H17'].value, itc=db['I17'].value,
               pst=db['K17'].value, qst=db['L17'].value, home=db['B22'].value, net=db['B23'].value,
               cpp=te['B17'].value, setaside=te['B44'].value, x1=te['B22'].value)
    # sales tax periods must add to the year
    extra = dict(st_gst=st['D18'].value, st_pst=st['H18'].value,
                 ye_check=[c.value for c in ye['C'] if isinstance(c.value, str) and c.value in ('OK', 'Check entries')])
    return res, got, extra


if __name__ == '__main__':
    tmp = sys.argv[1]; os.makedirs(tmp, exist_ok=True)
    structs = ['Sole proprietor', 'Partnership', 'Corporation (CCPC)']
    cases = []
    seed = 1
    for code in P:
        for yr in ('2026', '2027'):
            for struct in (structs if yr == '2027' else structs[:1]):
                for freq in (['Monthly', 'Quarterly', 'Annual'][seed % 3],):
                    pst = 'Yes' if P[code][4] > 0 and seed % 2 == 0 else 'No'
                    fym = 1 if not struct.startswith('Corp') else [1, 4, 7, 10][seed % 4]
                    cases.append(scenario(seed, code, struct, yr, freq, 'Yes' if seed % 5 else 'No', pst, fym)); seed += 1
    fails = 0; worst = 0
    for i, s in enumerate(cases):
        res, got, ex = run(s, f'{tmp}/t{i}.xlsx')
        exp = expected(s)
        bad = []
        if res.get('status') != 'success': bad.append(('recalc', res))
        for k in exp:
            tol = 3.0 if k == 'setaside' else 0.02
            if got[k] is None or abs(got[k] - exp[k]) > tol: bad.append((k, got[k], round(exp[k], 2)))
            if k == 'setaside' and got[k] is not None: worst = max(worst, abs(got[k] - exp[k]))
        if abs((ex['st_gst'] or 0) - got['gst']) > .01: bad.append(('salestax periods', ex['st_gst'], got['gst']))
        if ex['ye_check'] != ['OK']: bad.append(('yearend', ex['ye_check']))
        tag = f"{s['code']} {s['yr']} {s['struct'][:5]} {s['freq'][:3]} GST={s['gstreg']} PST={s['pstreg']} FY={s['fy']}"
        print(('FAIL ' if bad else 'ok   ') + tag, f"net={got['net']:.0f} setaside={got['setaside']} exp={exp['setaside']}", bad if bad else '')
        fails += bool(bad)
    print(f'\n{len(cases)} cases, {fails} failed, worst set-aside gap ${worst:.2f}')
