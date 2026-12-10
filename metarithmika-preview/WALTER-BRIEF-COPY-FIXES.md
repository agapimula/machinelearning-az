# Brief for Walter: copy fixes for metarithmika.ca (brand review, Dec 2026)

Change **only the words listed below**. Keep the design, layout, motion, links, images and every page exactly as they are. Each change shows the current text and the replacement text. Apply them on the English pages, and make the same change on the Spanish pages (`/es/...`) in Spanish.

Some items are marked **Owner to confirm**. Apply the suggested text unless Metarithmika tells you otherwise.

---

## 1. Use the same facts on every page

Apply these site-wide, wherever the old wording appears.

| Topic | Replace this (any version) | With this, everywhere |
|---|---|---|
| Experience | "15+ years of experience", "15+ years of combined experience", "15+ years of experience on the team", "A virtual accounting team with 15+ years of experience", "a Finance Director with 15 years of experience" | **"Led by a Finance Director with 15+ years of experience"** (in stat rows, write the figure `15+` with the label **"years of experience, Finance Director"**) |
| Cancellation | "Change or cancel any month with 10 days' notice", "Change or cancel any month with 10 days' written notice", "You can change or cancel your monthly plan at any time" | **"No contract. Change or cancel any month with 10 days' written notice before your next billing date."** |
| Monthly close | "Books closed by the 15th each month" / "with your books closed by the 15th of every month" | **"Books closed by the 15th each month (documents in by the 5th)"** |
| Free call name | "free clarity call", "Free Financial Clarity Call", "free financial clarity call", "Financial Clarity Call" | **"free Clarity Call"** in sentences. Buttons: **"Book a free Clarity Call"**. Footer link: **"Free Clarity Call"**. |
| Languages | "EN · ES · GR" | **"EN · ES · EL"**, or better, write it out: **"English, Spanish and Greek"** |
| Spelling | "nonprofits" | **"non-profits"** |
| Spelling | "Clean set-up" | **"Clean setup"** (noun is "setup", verb is "set up") |

### Guarantee names: use these three names on every page
1. **Accuracy Assurance**: our mistakes, fixed free
2. **Flexible Engagement**: no contracts
3. **Satisfaction Guarantee**: your first month back

"**Your books stay yours**" is a separate promise, not a fourth guarantee.

---

## 2. Home page (`/`)

**Guarantees section heading.** It currently says "three" but shows four cards.
- Old: `OUR THREE KEY GUARANTEES` / `Support built around your business`
- New: **`OUR GUARANTEES`** / **`Accuracy, flexibility and a risk-free start`**
- Card titles, in this order:
  1. **"Accuracy Assurance: our mistakes, fixed free"**
  2. **"Flexible Engagement: no contracts"**
  3. **"Satisfaction Guarantee: your first month back"**
- Show "Your books stay yours" as a fourth card, styled as a plain promise without the guarantee styling (no number or badge), or as a single line under the three cards.
- Accuracy card body:
  - Old: "If we make an error in your books, we correct it at no cost to you."
  - New: **"If we make an error in your books, we correct it at no cost to you. Conditions apply."**

**Plan cards.** These must match the Pricing page.

- **Standard**
  - Old subtitle: "Reliable monthly bookkeeping essentials."
  - New subtitle: **"Monthly bookkeeping essentials."**
  - Bullets:
    - Assigned bookkeeper
    - Books closed by the 15th each month (documents in by the 5th)
    - **Monthly bookkeeping (up to 20 transactions)**
    - Monthly reconciliation and sales tax filing
    - Quarterly financial statements
- **Premium**
  - Bullets:
    - **Assigned accounting team** (was "Assigned bookkeeper")
    - Books closed by the 15th each month (documents in by the 5th)
    - Monthly financial statements
    - Accounts payable and receivable support
    - **Payroll for up to 2 employees, plus admin support**
- Under the cards: **"Prices in Canadian dollars, plus HST. No contract. Change or cancel any month with 10 days' written notice before your next billing date."**

**"Most chosen" badge on Premium.** *Owner to confirm.* Keep it only if most clients really choose Premium. Otherwise change it to **"Recommended"**.

**YouTube tool card.**
- Old: "30-second answers on CRA deadlines, HST, payroll and grants. Subscribe for a new Short every day."
- New: **"Short answers on CRA deadlines, HST, payroll and taxes. New Shorts every week."** (*Owner to confirm:* keep "every day" only if a Short really goes out daily.)

**Price counters (technical).** The animated numbers currently reset to **0** when the page loads and only count up once they scroll into view. Anyone who screenshots the page or scrolls fast sees "From $0 a month".
- Fix: leave the real number (250, 750) in the HTML until the counter starts.
- When the number enters the screen, count from 0 to the value in the same moment.
- If the visitor prefers reduced motion, don't count at all: just show the number.

---

## 3. Pricing (`/pricing`)

- Footnote:
  - Old: "Prices and package details reflect the current plan information provided by Metarithmika. Custom plan pricing is determined by scope and business needs. Tax filing discounts are subject to applicable terms."
  - New: **"Prices are in Canadian dollars, plus HST. Custom plans are quoted after your free Clarity Call, based on your scope. Tax-filing discounts are subject to their terms."**
- Standard bullet:
  - Old: "Unlimited communication support"
  - New: **"Support by email, phone and video call, with replies within one business day"**
- Standard bullet:
  - Old: "Monthly bookkeeping (20 transactions)"
  - New: **"Monthly bookkeeping (up to 20 transactions)"**
- Premium bullet:
  - Old: "Payroll services (2 employees)"
  - New: **"Payroll services (up to 2 employees)"**
- "MOST CHOSEN" badge: same rule as on the home page.
- Meta description:
  - Old: "Explore Metarithmika's flexible monthly accounting plans, with custom options tailored to business size and transaction volume."
  - New: **"Bookkeeping plans for Ottawa and Ontario small businesses and non-profits: Standard from $250/month, Premium from $750/month, or a custom quote. No contract."**

---

## 4. Client Guarantee (`/client-guarantee`)

**Move "Your books stay yours" out of guarantee 3.** It currently sits between the first-month refund and the refund's conditions, so those conditions look as if they apply to your books.

New order:
1. Accuracy Assurance, followed by its conditions.
2. Flexible Engagement, followed by its conditions.
3. Satisfaction Guarantee, followed by "First-month refund…", then its conditions.
4. Then a separate section titled **"Also: your books stay yours"**, with the text "Your books are kept in your own QuickBooks Online or Sage 50 file. If you ever leave, you keep everything."

Two more changes:
- Flexible Engagement:
  - Old: "You can change or cancel your monthly plan at any time."
  - New: **"You can change or cancel your monthly plan any month."** (The conditions below it already explain the 10 days' notice.)
- Intro:
  - Old: "Your peace of mind, our promise. Three commitments we make to every client — with clear, fair conditions."
  - New: **"Your peace of mind, our promise. Three guarantees we make to every client, with clear, fair conditions."**

---

## 5. About (`/about`)

- Who we work with:
  - Old: "We work with small businesses, startups, enterprises, nonprofits, charities and self-employed professionals looking for reliable remote back-office support."
  - New: **"We work with small businesses, startups, non-profits, charities and self-employed professionals across Ontario who want reliable back-office support."**
- "Dedicated team" card:
  - Old: "A virtual accounting team with 15+ years of experience."
  - New: **"A virtual accounting team led by a Finance Director with 15+ years of experience."**
- "Meet your support team." *Owner to provide.* Add the Finance Director's name, photo and a two-line bio, plus team roles. Until then, change the heading to **"Your support team"** so it doesn't promise faces that aren't on the page.
- Guarantee line:
  - Old: "Our three client guarantees are Satisfaction Guarantee, Flexible Engagement and Accuracy Assurance. Conditions apply."
  - New: **"Our three client guarantees are Accuracy Assurance, Flexible Engagement and the Satisfaction Guarantee. Conditions apply."** Link "Conditions apply" to `/client-guarantee`.

---

## 6. Services (`/services`)

- Payroll bullet:
  - Old: "Coordination with your payroll provider and negotiation of group benefits rates on your behalf"
  - New: **"Coordination with your payroll provider and your benefits provider or broker"**
  - Reason: in Ontario, negotiating insurance-based benefits is licensed work.
- Fractional CFO, "How it works":
  - Old: "…led by a Finance Director with 15 years of experience."
  - New: **"…led by a Finance Director with 15+ years of experience."**
- Meta description:
  - Old: "Explore Metarithmika's accounting, bookkeeping, payroll and virtual administrative services for growing businesses."
  - New: **"Bookkeeping, payroll, GST/HST, catch-up books and fractional CFO support for Ottawa and Ontario small businesses and non-profits."**

---

## 7. Clarity Call (`/clarity-call`)

**Hero paragraph.** Add the conditions link.
- Old: "…One assigned bookkeeper, replies within one business day, and if we make a mistake, we fix it free. No long-term contract."
- New: **"…One assigned bookkeeper, replies within one business day, and if we make a mistake, we fix it free ([conditions apply](/client-guarantee)). No long-term contract."**

**Plain-language rewrites.** These lines currently sound generic.

| Old | New |
|---|---|
| "A LITTLE BREATHING ROOM" | **"BACK IN CONTROL"** |
| "A free bookkeeping consultation in Ottawa is a simple first step toward clearer records, better monthly visibility and dependable support." | **"In 20 minutes we look at where your books stand and tell you exactly what it would take to get them current."** |
| "Backlogged transactions can obscure your current financial picture." | **"When the books are months behind, you can't see how much cash you really have."** |
| "Without clear monthly information, important choices can feel like guesswork." | **"Without monthly numbers, hiring, pricing and spending decisions are guesses."** |
| "Bookkeeping demands can take time away from your team's core work." | **"Evenings and weekends go to receipts instead of your business."** |
| "Re-explaining your business every time. With us, you have one assigned bookkeeper who stays on your file." | **"Re-explaining your business every time. With us, you work with the same assigned bookkeeper month after month."** |
| "Payroll: Manage payroll processing and employee disbursements." | **"Payroll: Pay runs, CRA remittances, T4s and ROEs, done on time."** |
| "HST & EHT filing: Coordinate tax filing support for your organization." | **"HST & EHT: Returns prepared and filed with the CRA on time."** |
| "Fractional CFO: Discuss budgeting, forecasting and cash-flow guidance." | **"Fractional CFO: Budgets, cash flow forecasts and board-ready reports."** |
| "Financial reporting: Use clear monthly information to understand performance." | **"Financial reporting: Clear monthly statements you can actually read."** |
| "Accounts payable & receivable: Support the flow of incoming invoices and outgoing payments." | **"Accounts payable & receivable: Bills paid on time, invoices sent and followed up."** |
| "We discuss setup and clean-up needs, then organize a practical way to keep records moving." | **"We set up or tidy your software and bank feeds, and catch up anything overdue."** |

---

## 8. Non-profits (`/nonprofits`) and Bookkeeping in Ottawa (`/bookkeeping-services-ottawa`)

- Stat line:
  - Old: "15+ years of combined experience"
  - New: **"Led by a Finance Director with 15+ years of experience"**
- Non-profits, step 02:
  - Old: "Clean set-up"
  - New: **"Clean setup"**
- Bookkeeping in Ottawa, "Why Ottawa businesses work with Metarithmika":
  - Old: "We know Ontario's rules: HST, EHT, WSIB, T4s and CRA deadlines."
  - New: **"We know Ontario's rules: HST, EHT, T4s, ROEs and CRA deadlines."** WSIB isn't listed as a service. Keep it only if WSIB filings are offered, and then add them to the Payroll service too.

---

## 9. Blog (`/blog`)

- Sort the article list by date, newest first. "October 31, 2026" currently sits above "November 2, 2026".

---

## 10. Spanish pages

- Make every change above on the matching `/es/` page, in Spanish, using the same numbers and conditions.

---

## Checklist when done

- [ ] No page says "combined experience", "three key guarantees", "enterprises", "unlimited", "negotiation of group benefits" or "GR".
- [ ] Every price shown also shows its limit (20 transactions; 2 employees) and "plus HST" appears on Pricing.
- [ ] The guarantee names are the same on Home, About, Client Guarantee and Clarity Call.
- [ ] Loading the home page and taking a screenshot without scrolling never shows "$0".
- [ ] The Spanish pages match the English changes.
