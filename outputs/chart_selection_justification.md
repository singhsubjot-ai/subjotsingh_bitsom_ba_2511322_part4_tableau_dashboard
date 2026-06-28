# Chart Selection Justification
## Visualization Design Decisions for Executive Dashboard

This document explains the rationale behind each chart type used in the Executive Dashboard, including the business question it answers, why the chart type is appropriate, field mappings, design principles applied, and common mistakes avoided.

---

## Chart 1: Sales & Profit Trend Over Time (Line Chart)

### Business Question
**How are sales and profit changing over time? Are we growing? Is profit keeping pace with sales?**

### Chart Type: Dual-Axis Line Chart

**Why This Chart Type?**
- **Line charts show trends:** Time-series data is best visualized with connected lines to show continuity and patterns
- **Dual-axis allows comparison:** Sales and profit have different scales ($2.3M total vs. $286K total), so dual axes let us compare trends without one dominating visually
- **Reveals relationships:** Easy to see if profit grows proportionally with sales or lags behind

### Field Mappings

| Visual Encoding | Field | Reason |
|----------------|-------|--------|
| **X-Axis** | Order Date (Month) | Time progression from Jan 2024 to Dec 2025 |
| **Y-Axis (Left)** | Sales (SUM) | Primary metric - revenue |
| **Y-Axis (Right)** | Profit (SUM) | Secondary metric - profitability |
| **Color** | Blue (Sales), Orange (Profit) | Distinct colors for easy differentiation |
| **Mark Type** | Line with markers | Shows trend + specific monthly values |
| **Label** | Values at key points | Highlight peaks, valleys, recent months |
| **Analytics** | Trend line (optional) | Shows long-term direction |

### Design Principles Applied

1. **Clarity:** Two clearly labeled axes prevent confusion about which line represents which metric
2. **Contrast:** Blue vs. Orange provides high color contrast (colorblind-safe)
3. **Context:** Trend line shows whether growth is consistent or erratic
4. **Minimalism:** No gridlines needed (lines themselves show values clearly)

### Mistakes Avoided

❌ **Bar chart for time series:** Bars imply discrete categories, not continuous time  
❌ **Single axis for both metrics:** Sales would dwarf profit visually  
❌ **Stacked area:** Would imply profit is part of sales (it's not)  
❌ **Too many metrics:** Adding cost, margin, etc. would create clutter  
❌ **Daily or weekly granularity:** Too noisy for executive view (monthly is right level)

### Interpretation Guidance

**What to look for:**
- Upward trend = Growth ✅
- Parallel lines = Profit growing proportionally with sales ✅
- Widening gap = Margin compression ⚠️
- Diverging lines = Profit not keeping pace ⚠️

---

## Chart 2: Regional Performance (Horizontal Bar Chart or Map)

### Business Question
**Which regions are performing best? Which need attention?**

### Chart Type: Horizontal Bar Chart (with profit color encoding)

**Why This Chart Type?**
- **Bars show magnitude:** Easy to compare sales across 4 regions
- **Horizontal orientation:** Easier to read region names (no rotated text)
- **Color encoding:** Adds second dimension (profit) without cluttering

**Alternative:** **Map View**
- **When to use:** If showing state-level detail or geographic patterns matter
- **When to skip:** If only 4 regions, map adds no value over bars

### Field Mappings (Bar Chart)

| Visual Encoding | Field | Reason |
|----------------|-------|--------|
| **Rows** | Region | Categorical dimension (North, South, East, West) |
| **Columns** | Sales (SUM) | Shows magnitude of sales |
| **Color** | Profit (SUM) or Profit Margin | Diverging color scale (red = low, green = high) |
| **Sort** | Descending by Sales | Largest region at top for easy scanning |
| **Label** | Sales value + Profit Margin % | Dual metrics in one view |
| **Tooltip** | Profit, Margin, Order Count | Detailed metrics on hover |

### Field Mappings (Map Alternative)

| Visual Encoding | Field | Reason |
|----------------|-------|--------|
| **Geography** | State | Maps to US state boundaries |
| **Color** | Profit Margin | Heatmap shows profitability |
| **Size** | Sales (SUM) | Bubble size shows revenue importance |
| **Label** | State abbreviation | Identifies each state |

### Design Principles Applied

1. **Sorting:** Descending order lets eyes quickly find top performer
2. **Diverging color scheme:** Red-orange-yellow-green makes problems obvious
3. **Dual encoding:** Sales via length, profit via color = two questions answered
4. **Reference line (optional):** Add line at company-average margin to show above/below

### Mistakes Avoided

❌ **Pie chart:** Hard to compare 4 slices accurately  
❌ **Vertical bars:** Wastes horizontal space, harder to read labels  
❌ **3D effects:** Distorts bar lengths, looks unprofessional  
❌ **Too many colors:** One gradient is enough  
❌ **Alphabetical sort:** Meaningless order (sort by sales instead)

---

## Chart 3: Category & Sub-Category Profitability (Treemap or Horizontal Bar)

### Business Question
**Which product categories and sub-categories drive profit? Which are losing money?**

### Chart Type: Treemap (Preferred) or Nested Horizontal Bar Chart

**Why Treemap?**
- **Hierarchical data:** Shows Category → Sub-Category relationship naturally
- **Size encoding:** Larger rectangles = higher sales (immediately visible)
- **Color encoding:** Red/green profit gradient highlights winners and losers
- **Space-efficient:** Fits 13 sub-categories in compact space

**Why Horizontal Bar (Alternative)?**
- **More precise:** Easier to compare exact values than rectangle sizes
- **Better for small categories:** Treemap hides tiny rectangles
- **Familiar:** Most executives comfortable with bar charts

### Field Mappings (Treemap)

| Visual Encoding | Field | Reason |
|----------------|-------|--------|
| **Size** | Sales (SUM) | Rectangle size = sales volume |
| **Color** | Profit Margin (calculated) | Diverging red-white-green scale |
| **Label** | Category, Sub-Category | Names each rectangle |
| **Nesting** | Category > Sub-Category | Shows hierarchy |
| **Tooltip** | Sales, Profit, Margin, Return Rate | Detailed metrics |

### Field Mappings (Horizontal Bar Alternative)

| Visual Encoding | Field | Reason |
|----------------|-------|--------|
| **Rows** | Category, Sub-Category (nested) | Hierarchical grouping |
| **Columns** | Profit (SUM) | Shows profitability (positive/negative) |
| **Color** | Profit (diverging) | Red = loss, Green = profit |
| **Sort** | By profit within each category | Worst performers at bottom |

### Design Principles Applied

1. **Diverging color scheme:** Negative profit is RED (alert), positive is GREEN (good)
2. **Zero baseline:** Bars extend left (negative) or right (positive) from zero
3. **Hierarchy:** Parent category labels bold/larger than sub-categories
4. **Highlighting:** Technology (profit leader) and Furniture (profit loser) stand out

### Mistakes Avoided

❌ **Stacked bars:** Can't see individual sub-category performance  
❌ **Line chart:** Categories are not continuous  
❌ **Single color:** Wouldn't show profit vs. loss  
❌ **Ignoring hierarchy:** Flat list loses category groupings  
❌ **Small font:** Sub-category names must be readable

---

## Chart 4: Customer Segment Comparison (Grouped Bar Chart)

### Business Question
**How do Consumer, Corporate, and Home Office segments compare in sales, profit, and behavior?**

### Chart Type: Grouped Bar Chart (Multiple Measures)

**Why This Chart Type?**
- **Multiple metrics:** Shows sales, profit, AOV, return rate side-by-side
- **Easy comparison:** Three segments × four metrics = clear visual comparison
- **Familiar format:** Executives comfortable with grouped bars

### Field Mappings

| Visual Encoding | Field | Reason |
|----------------|-------|--------|
| **Columns** | Customer Segment | Three groups (Consumer, Corporate, Home Office) |
| **Rows** | Measure Values (Sales, Profit, AOV, Return Rate) | Multiple metrics stacked |
| **Color** | Measure Names | Different color per metric |
| **Sort** | By total sales (Consumer, Corporate, Home Office) | Largest segment first |
| **Label** | Values on bars | Precise numbers |
| **Dual Axis (optional)** | Sales/Profit (left), AOV/Return Rate (right) | Different scales |

### Design Principles Applied

1. **Grouped bars:** Each segment has 4 bars (one per metric) side-by-side
2. **Consistent color:** Sales always blue, Profit always orange, etc.
3. **Scale normalization:** Return rate (%) and AOV ($) on secondary axis
4. **Annotation:** Highlight that Corporate has highest AOV and lowest returns

### Mistakes Avoided

❌ **Stacked bars:** Would misrepresent totals (Sales + Profit + AOV doesn't mean anything)  
❌ **Pie chart:** Can't show multiple metrics per segment  
❌ **Single metric:** Would miss the full story (need sales AND profit AND behavior)  
❌ **3D:** Distorts comparisons  

---

## Chart 5: Shipping Mode Performance (Horizontal Bar with AVG Delivery Days)

### Business Question
**Which shipping modes deliver fastest? How does speed relate to sales and returns?**

### Chart Type: Horizontal Bar Chart with Annotations

### Field Mappings

| Visual Encoding | Field | Reason |
|----------------|-------|--------|
| **Rows** | Ship Mode | Four modes (Same Day, First, Second, Standard) |
| **Columns** | Delivery Days (AVG) | Primary metric - speed |
| **Size** | Sales (SUM) | Circle size shows revenue importance |
| **Color** | Return Rate | Diverging color (high returns = red) |
| **Sort** | By delivery days (ascending) | Fastest at top |
| **Reference Line** | 5 days (target SLA) | Shows performance vs. goal |
| **Label** | Days + Return rate % | Key metrics visible |

### Design Principles Applied

1. **Multi-encoding:** Length (days), size (sales), color (returns) = three questions in one chart
2. **Reference line:** Visual threshold for "acceptable" delivery
3. **Intuitive sort:** Fastest shipping at top (positive framing)

### Mistakes Avoided

❌ **Vertical bars:** Wastes space, labels hard to read  
❌ **Pie chart:** Can't show delivery days  
❌ **Too many metrics:** Adding cost would overcomplicate  

---

## Chart 6: Discount vs. Profit Margin (Scatter Plot with Trend Line)

### Business Question
**Is there a relationship between discount level and profitability? Are we over-discounting?**

### Chart Type: Scatter Plot with Regression Trend Line

**Why This Chart Type?**
- **Scatter plots show correlation:** Each point is an order; pattern reveals relationship
- **Trend line quantifies:** Slope shows how much discount hurts margin
- **Outlier detection:** Points far from trend line are anomalies to investigate

### Field Mappings

| Visual Encoding | Field | Reason |
|----------------|-------|--------|
| **X-Axis** | Discount (%) | Independent variable |
| **Y-Axis** | Profit Margin (%) | Dependent variable |
| **Mark Type** | Circle | Each order is a point |
| **Color** | Category | Show if pattern varies by product type |
| **Size** | Sales (optional) | Larger orders more important |
| **Trend Line** | Linear regression | Shows negative correlation |
| **Opacity** | 60% | Prevents overplotting with 4,200 points |

### Design Principles Applied

1. **Correlation visualization:** Downward-sloping trend line proves "more discount = less profit"
2. **Color by category:** Reveals if Furniture, Tech, or Office Supplies react differently to discounts
3. **Quadrant analysis:** Add reference lines at 10% discount and 12% margin to create four quadrants
4. **Annotation:** Label the danger zone (>20% discount, <0% margin)

### Mistakes Avoided

❌ **Bar chart:** Can't show individual order-level relationships  
❌ **Line chart:** Discount is not time-series  
❌ **No trend line:** Pattern less obvious without regression line  
❌ **100% opacity:** Overplotting hides density  
❌ **Ignoring outliers:** Extreme discounts should be flagged

---

## Chart 7: Return Analysis by Category & Region (Heatmap or Bar Chart)

### Business Question
**Which categories and regions have highest return rates? Where's the problem?**

### Chart Type: Heatmap (Category × Region) or Horizontal Bar

### Field Mappings (Heatmap)

| Visual Encoding | Field | Reason |
|----------------|-------|--------|
| **Rows** | Category | Furniture, Office Supplies, Technology |
| **Columns** | Region | North, South, East, West |
| **Color** | Return Rate (%) | Heatmap gradient (white = low, red = high) |
| **Label** | Return rate % | Precise values |
| **Size (optional)** | Order Count | Show sample size |

### Field Mappings (Bar Chart Alternative)

| Visual Encoding | Field | Reason |
|----------------|-------|--------|
| **Rows** | Category | Three categories |
| **Columns** | Return Rate (%) | Shows magnitude |
| **Color** | Region | Grouped bars by region |
| **Reference Line** | 12% (company average) | Above/below threshold |

### Design Principles Applied

1. **Sequential color:** White → Red gradient (higher = worse)
2. **Threshold highlighting:** >15% return rate highlighted in dark red
3. **Cross-dimensional analysis:** Category AND region reveal patterns (e.g., "Furniture in East is worst")

### Mistakes Avoided

❌ **Pie chart:** Can't show two dimensions (category + region)  
❌ **Line chart:** Categories/regions are not continuous  
❌ **Diverging color:** Return rate is sequential (more = worse), not diverging  
❌ **Green for high:** Red = bad is universal convention

---

## Dashboard Layout Design Principles

### 1. Visual Hierarchy (Most Important First)

**KPIs at top:** Total Sales, Profit, Margin, Orders, AOV = instant business health check  
**Sales Trend prominent:** Time-series is usually most important for executives  
**Supporting charts below:** Regional, category, segment analysis in middle  
**Detail charts bottom:** Discount, returns, shipping = diagnostic depth

### 2. Grouping Related Information

**Performance cluster:** Sales trend + Regional + Category (what happened?)  
**Customer cluster:** Segment + Returns (who bought? who's unhappy?)  
**Operations cluster:** Shipping + Discount (how we operate?)  

### 3. Color Consistency

- **Sales:** Always BLUE
- **Profit:** Always ORANGE
- **Negative/Bad:** Always RED
- **Positive/Good:** Always GREEN
- **Neutral:** Gray

### 4. Whitespace and Padding

- 10-15px padding between charts
- Avoid cramming (better to scroll than squint)
- Balance: Don't waste space, but don't overcrowd

### 5. Typography Hierarchy

- **Dashboard title:** 18-20pt, bold
- **Chart titles:** 14-16pt, bold
- **Axis labels:** 10-12pt, regular
- **Tooltips:** 9-10pt
- **KPI values:** Large (24-36pt for impact)

---

## Interactivity Design

### Filter Design

1. **Global Filters (Apply to All):**
   - Date Range: Slider (easy to adjust)
   - Region: Dropdown (4 options, not too many)
   - Category: Checkboxes (can select multiple)

2. **Filter Placement:** Right sidebar or top (not scattered)

3. **Filter State:** Show what's currently filtered (avoid confusion)

### Dashboard Actions

1. **Click-to-Filter:**
   - Click on a region in map → All other charts filter to that region
   - Click on a category in treemap → Show only that category everywhere

2. **Hover-to-Highlight:**
   - Hover over bar → Related bars in other charts highlight
   - Less aggressive than click-to-filter, good for exploration

3. **Clear Filters:** One-click "Reset All" button

---

## Accessibility Considerations

### Color Blindness

- **Use colorblind-safe palettes:** Blue-orange diverging (not red-green alone)
- **Don't rely on color alone:** Use labels, size, position as well
- **Test with simulator:** Tableau has built-in colorblind preview

### Screen Readers

- **Alt text:** Describe charts for accessibility tools
- **Logical tab order:** Keyboard navigation flows naturally

### Mobile/Small Screens

- **Responsive layout:** Auto-size or device-specific layouts
- **Simplified mobile view:** Fewer charts, larger text on small screens

---

## What Good Dashboard Design Looks Like

✅ **Clear purpose:** Each chart answers a specific business question  
✅ **Appropriate chart type:** Line for trends, bars for comparison, scatter for correlation  
✅ **Minimal clutter:** No 3D, no chartjunk, no unnecessary decoration  
✅ **Consistent style:** Same colors, fonts, spacing throughout  
✅ **Actionable insights:** Not just data display, but decision support  
✅ **Interactive:** Filters and actions let users explore  
✅ **Performance:** Loads quickly even with 4,200 rows  

---

## What Bad Dashboard Design Looks Like

❌ **Random chart selection:** "I used a donut chart because it looks cool"  
❌ **Too many metrics:** 20 charts crammed on one screen  
❌ **Misleading visuals:** Y-axis doesn't start at zero, truncated scales  
❌ **Inconsistent colors:** Sales is blue in one chart, red in another  
❌ **No story:** Just a collection of unrelated charts  
❌ **Static:** No filters, no interactivity, just images  
❌ **Ugly:** Default colors, no formatting, misaligned elements  

---

## Summary Table: Chart Selection Logic

| Business Question | Chart Type | Why? | Key Field Encodings |
|------------------|------------|------|-------------------|
| How are we trending over time? | Line Chart | Shows continuity | X=Date, Y=Sales/Profit, Color=Metric |
| Which region is best? | Bar or Map | Compares categories | X/Y=Sales, Color=Profit, Rows=Region |
| Which category is profitable? | Treemap or Bar | Shows hierarchy + size | Size=Sales, Color=Profit, Nest=Category>Sub |
| How do segments compare? | Grouped Bar | Multiple metrics per group | Columns=Segment, Rows=Metrics |
| Is discount hurting margin? | Scatter Plot | Shows correlation | X=Discount, Y=Margin, Trend=Regression |
| Which mode ships fast? | Horizontal Bar | Compares magnitude | Rows=Mode, Columns=Days, Color=Returns |
| Where are returns high? | Heatmap or Bar | Cross-dimensional | Rows=Category, Columns=Region, Color=Return % |

---

**Prepared by:** Subjot Singh  
**Date:** June 27, 2026  
**Design Philosophy:** Clarity > Creativity. Insight > Decoration. Action > Display.
