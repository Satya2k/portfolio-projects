# Interview Prep — HR Analytics Dashboard (Pay & Experience Disparity)

## 30-second pitch
"I built a Power BI dashboard analyzing pay equity and experience-linked
compensation across departments and roles for ~400 employees. I used DAX
measures to calculate role-level and department-level pay gaps dynamically,
so instead of a static report, HR could slice by department, location, or
gender and immediately see where compensation review was needed. It
surfaced three concrete findings: a gender pay gap, an inconsistent
pay-for-experience curve across departments, and attrition risk
concentrated in a few specific roles."

## Walkthrough (step by step)
1. **Defined the questions first**, not the dashboard: "are we paying
   fairly," "is pay tracking experience consistently," "where is attrition
   risk." A dashboard without a question just becomes decoration.
2. **Cleaned the raw HR export**: standardized role names, checked for
   missing/duplicate employee IDs, fixed data types (experience as decimal
   years, not text).
3. **Built DAX measures**, not just visuals — e.g. `Gender Pay Gap % =
   DIVIDE([Avg CTC - Male] - [Avg CTC - Female], [Avg CTC - Male])`. DAX
   measures recalculate live as filters/slicers change, versus a static
   pivot table you'd have to manually refresh.
4. **Multi-panel layout**: one page for pay equity (role × gender), one for
   department/attrition, with synced slicers so filtering by department
   updates every visual at once.
5. **Validated the numbers** against simple pivot checks in Excel before
   trusting the DAX output — cross-checking is non-negotiable with pay
   data, since a wrong number here has real consequences.
6. **Turned it into 3 insights**, not 10 charts — leadership doesn't want a
   wall of visuals, they want the 3 things to act on.

## Likely interview questions & how to answer

**Q: How is a DAX measure different from a regular Excel formula?**
A: An Excel formula is evaluated in a fixed cell against fixed ranges. A DAX
measure is evaluated in the *current filter context* — so the same measure
(`Avg CTC (Lakhs)`) automatically recalculates differently depending on
which slicers (department, gender, location) are active, without me writing
separate formulas for each view. That's what makes cross-filtering possible.

**Q: How did you calculate the gender pay gap — raw average, or controlled
for role/experience?**
A: I looked at both. A raw average gap is the headline number, but it can
be explained partly by role mix (e.g., more men in senior roles). So I also
built the role-level cut (`Avg CTC by Role & Gender`) — if the gap persists
*within* the same role, that's a stronger, harder-to-explain-away signal
than the raw company-wide number.

**Q: What would you do next with this dashboard?**
A: Add a regression-adjusted pay gap (controlling for role, tenure,
performance rating, location simultaneously) rather than one cut at a time
— that's the standard way compensation teams validate whether a gap is
"explained" or "unexplained." I'd also connect it to a live HRIS instead of
a CSV extract so it refreshes automatically.

**Q: Why build both an Excel and a Power BI version?**
A: Different audiences need different formats — some stakeholders just want
to open a file and see a pivot without installing anything; Power BI is
better when you need interactive cross-filtering and to publish/share a
live report. Building both also forced me to validate the DAX logic against
independent Excel formulas.

**Q: What data quality issues did you have to handle?**
A: Inconsistent role naming across departments, missing performance
ratings for some new joiners, and CTC entered in different units. I
standardized role labels, decided a rule for missing ratings (exclude from
performance-linked cuts rather than impute), and normalized CTC to a single
"lakhs per annum" unit before any calculation.

## Numbers to have ready
- 420 employees, 7 departments, ~20 roles, 5 locations
- 3 headline insights: gender pay gap, pay-for-experience inconsistency by
  department, attrition risk concentration
- DAX measures built: Avg CTC, Headcount, Avg Experience, Gender Pay Gap %,
  CTC per Year of Experience, High Attrition Risk %, Avg Performance Rating
