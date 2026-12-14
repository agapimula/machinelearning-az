import random, datetime as dt, sys
import build_sb as B

def fill(wb):
    rnd = random.Random(7)
    su = wb['Setup']
    su['B4'] = 'Coastline Ceramics (example)'; su['B5'] = 'British Columbia'; su['B6'] = 'Sole proprietor'
    su['B7'] = 2027; su['B8'] = dt.date(2027, 1, 1); su['B9'] = 'Yes'; su['B10'] = 'Quarterly'; su['B11'] = 'Yes'
    su['B12'] = 18000; su['B13'] = 18000; su['B14'] = 6500
    inc = wb['Income']; r = 5
    custs = ['Harbour Gift Shop', 'Online store order', 'Saturday market', 'Island Cafe', 'Wedding order - J. Park']
    for m in range(1, 13):
        for _ in range(rnd.randint(4, 7)):
            d = dt.date(2027, m, rnd.randint(1, 28))
            if rnd.random() < .35:
                row = (d, 'Class students', 'Wheel-throwing class (4 weeks)', 'Sales, fees or commissions', 'Taxable: GST/HST only (no PST/QST)', rnd.choice([480, 640, 960]))
            else:
                row = (d, rnd.choice(custs), 'Handmade mugs and bowls', 'Sales, fees or commissions', 'Taxable: all my sales taxes', round(rnd.uniform(180, 1800), 2))
            for j, v in enumerate(row): inc.cell(row=r, column=1 + j, value=v)
            r += 1
    inc.cell(row=r, column=1, value=dt.date(2027, 3, 10)); inc.cell(row=r, column=2, value='BC Arts Council')
    inc.cell(row=r, column=3, value='Small project grant'); inc.cell(row=r, column=4, value='Grants or subsidies')
    inc.cell(row=r, column=5, value='No sales tax (zero-rated or exempt)'); inc.cell(row=r, column=6, value=2500); r += 1
    inc.cell(row=r, column=1, value=dt.date(2027, 2, 1)); inc.cell(row=r, column=2, value='Owner')
    inc.cell(row=r, column=3, value='Money I put into the business account'); inc.cell(row=r, column=4, value='Not business income (loan, owner deposit, transfer)')
    inc.cell(row=r, column=5, value='No sales tax (zero-rated or exempt)'); inc.cell(row=r, column=6, value=3000)
    ex = wb['Expenses']; r = 5
    def add(d, v, desc, cat, tot, gst, pst, pct=None):
        nonlocal r
        for j, x in enumerate((d, v, desc, cat, tot, gst, pst, pct)):
            if x is not None: ex.cell(row=r, column=1 + j, value=x)
        r += 1
    for m in range(1, 13):
        add(dt.date(2027, m, 1), 'Fernwood Studios', 'Studio rent', 'Rent (business premises)', 950.00, 45.24, 0)
        add(dt.date(2027, m, 5), 'Telus', 'Cell phone', 'Telephone and utilities', 89.60, 4.00, 5.60, .6)
        add(dt.date(2027, m, 8), 'BC Hydro', 'Kiln electricity', 'Telephone and utilities', round(rnd.uniform(110, 190), 2), 0, 0)
        c = round(rnd.uniform(250, 700), 2); add(dt.date(2027, m, 12), 'Clay Supply Co.', 'Clay and glazes', 'Purchases / cost of goods sold', c, round(c / 1.05 * .05, 2), 0)
        add(dt.date(2027, m, 15), 'Shopify', 'Online store plan', 'Software and subscriptions', 52.00, 2.48, 0)
        add(dt.date(2027, m, 20), 'Meta', 'Instagram ads', 'Advertising and marketing', 120.00, 0, 0)
        add(dt.date(2027, m, 28), 'Coast Capital', 'Bank and card fees', 'Interest and bank charges', round(rnd.uniform(25, 60), 2), 0, 0)
    add(dt.date(2027, 3, 3), 'Canada Post', 'Shipping orders', 'Delivery, freight and courier', 310.40, 14.78, 0)
    add(dt.date(2027, 4, 22), 'Pottery Guild of BC', 'Annual membership', 'Business taxes, licences and memberships', 125.00, 0, 0)
    add(dt.date(2027, 5, 14), 'Cafe Fantastico', 'Lunch with gallery owner', 'Meals and entertainment (50%)', 64.40, 2.88, 0)
    add(dt.date(2027, 6, 2), 'Kiln World', 'New electric kiln', 'Equipment or asset purchase (CCA - ask your accountant)', 4816.00, 215.00, 301.00)
    add(dt.date(2027, 8, 19), 'Island Insurance', 'Studio and liability insurance', 'Insurance (business)', 780.00, 0, 0)
    add(dt.date(2027, 11, 9), 'Ceramics Arts Online', 'Glaze chemistry course', 'Training and professional development', 199.00, 9.48, 0)
    add(dt.date(2027, 12, 30), 'Island Accounting', 'Year-end bookkeeping help', 'Professional fees (legal, accounting)', 420.00, 20.00, 0)
    add(dt.date(2027, 7, 6), 'Grocery store', 'Personal groceries (paid with business card)', 'Personal / owner draw (not deductible)', 86.30, 0, 0)
    ve = wb['Vehicle Log']; ve['B4'] = 48210; ve['B5'] = 61930
    trips = [('Studio - Harbour Gift Shop', 'Deliver order', 22), ('Studio - Saturday market', 'Market stall', 18),
             ('Studio - Clay Supply Co.', 'Buy clay', 34), ('Studio - Island Cafe', 'Deliver order', 12)]
    rr = 13
    for m in range(1, 13):
        for t in rnd.sample(trips, 3):
            for j, v in enumerate((dt.date(2027, m, rnd.randint(1, 28)),) + t): ve.cell(row=rr, column=1 + j, value=v)
            rr += 1
    vr = 13
    for m in range(1, 13):
        f = round(rnd.uniform(70, 110), 2)
        for j, v in enumerate((dt.date(2027, m, 10), 'Fuel', f, round(f / 1.05 * .05, 2), 0)): ve.cell(row=vr, column=7 + j, value=v)
        vr += 1
    for j, v in enumerate((dt.date(2027, 3, 1), 'Insurance', 1680, 0, 0)): ve.cell(row=vr, column=7 + j, value=v)
    vr += 1
    for j, v in enumerate((dt.date(2027, 9, 14), 'Maintenance and repairs', 412.50, 18.75, 26.25)): ve.cell(row=vr, column=7 + j, value=v)
    ho = wb['Home Office']; ho['B4'] = 110; ho['B5'] = 950; ho['B7'] = 'Yes'
    for rr, v in zip(range(10, 21), [21600, 0, 0, 420, 0, 0, 0, 900, 0, 0, 0]): ho.cell(row=rr, column=2, value=v)
    cf = wb['Cash Flow']
    for m in range(12):
        cf.cell(row=5 + m, column=3, value=[3200, 3400, 4100, 4300, 5200, 5600, 5800, 5400, 4600, 4800, 6200, 7400][m])
        cf.cell(row=5 + m, column=4, value=[2300, 2300, 2500, 2400, 2600, 7400, 2500, 3300, 2500, 2400, 2700, 2900][m])
    st = wb['Start Here']; st['A3'] = 'EXAMPLE FILE: a fictional pottery studio in Victoria, BC. Change anything to see how the kit reacts. Use the blank file for your own business.'
    st['A3'].font = B.Font(name='Arial', size=11, bold=True, color='C00000')

if __name__ == '__main__':
    B.build(sys.argv[1], example=fill)
