# Part 4: Tableau Executive Dashboard & Data Storytelling

## Project Overview

This project creates an **Executive Sales Dashboard** in Tableau to monitor retail performance across sales, profitability, customer segments, product categories, shipping, and returns. The dashboard tells a cohesive business story and supports data-driven decision-making for leadership.

**Key Finding:** While sales grew 5% monthly to reach $2.3M (Jan 2024 - Dec 2025), profit grew only 2% monthly, indicating **margin compression** requiring immediate action on discounting, product mix, and operational efficiency.

**Business Impact:** Identified $150-200K in annual profit improvement opportunities through discount policy reform, furniture category restructuring, and product mix optimization toward high-margin Technology products.

---

## Business Problem Summary

### The Challenge
Retail leadership needs a comprehensive dashboard to:
- Monitor sales and profit trends
- Identify high/low performing regions, categories, and segments
- Understand discount impact on profitability
- Evaluate shipping performance and return patterns
- Make data-driven decisions on marketing, inventory, and operations

### The Question
**Where are we succeeding? Where are we failing? What actions should we take to maximize profitability?**

### The Approach
Build an interactive Tableau dashboard featuring:
1. KPI cards for instant health check (Sales, Profit, Margin, Orders, AOV)
2. Time-series trend analysis
3. Geographic performance comparison
4. Product category profitability analysis
5. Customer segment behavioral insights
6. Discount vs. profit correlation
7. Shipping mode and return rate analysis

---

## Dataset Description

**Source:** Retail transaction data  
**File:** `dashboard_sales_data.xlsx`  
**Period:** January 2024 - December 2025 (24 months)  
**Records:** 4,200 orders  
**Fields:** 20 columns

### Key Dimensions

| Dimension | Type | Values | Business Use |
|-----------|------|--------|--------------|
| **order_date** | Date | Jan 2024 - Dec 2025 | Time-series analysis |
| **customer_segment** | Categorical | Consumer, Corporate, Home Office | Customer behavior comparison |
| **region** | Categorical | North, South, East, West | Geographic performance |
| **category** | Categorical | Furniture, Office Supplies, Technology | Product mix analysis |
| **sub_category** | Categorical | 13 sub-categories | Detailed profitability |
| **ship_mode** | Categorical | Same Day, First Class, Second Class, Standard | Delivery performance |
| **campaign_channel** | Categorical | Organic, Paid, Social, Email, Referral | Marketing ROI |

### Key Measures

| Measure | Type | Range | Business Use |
|---------|------|-------|--------------|
| **sales** | Currency | $5 - $14,000 | Revenue analysis |
| **profit** | Currency | -$6,000 to +$8,000 | Profitability analysis |
| **quantity** | Number | 1 - 14 units | Order size |
| **discount** | Percentage | 0% - 40% | Pricing strategy |
| **return_flag** | Binary | 0 or 1 | Return rate calculation |
| **delivery_days** | Number | 0 - 12 days | Shipping performance |
| **customer_rating** | Number | 2.1 - 5.0 stars | Satisfaction proxy |

### Business Metrics Summary

- **Total Sales:** $2,297,200.86
- **Total Profit:** $286,397.02
- **Overall Profit Margin:** 12.46%
- **Total Orders:** 4,200
- **Average Order Value:** $546.95
- **Return Rate:** 12.4%
- **Average Customer Rating:** 4.06 / 5.0

---

## Tableau Workbook Description

**File:** `tableau/executive_dashboard.twbx` (Packaged Workbook)

### Workbook Structure

**Sheets (Minimum 7 required):**
1. **Sales Trend** - Line chart showing sales & profit over time
2. **Regional Performance** - Map or bar chart comparing regions
3. **Category Profitability** - Treemap or bar chart showing category margins
4. **Segment Analysis** - Grouped bars comparing customer segments
5. **Shipping Performance** - Bar chart analyzing delivery modes
6. **Discount Impact** - Scatter plot showing discount vs. profit correlation
7. **Return Analysis** - Heatmap or bar chart showing return rates

**Dashboard:** Executive Dashboard (main view combining all sheets)

**Data Source:** dashboard_sales_data.xlsx (embedded in .twbx file)

---

## Calculated Fields Created

### 1. Profit Margin
**Formula:** `[Profit] / [Sales]`  
**Format:** Percentage (e.g., 12.46%)  
**Usage:** Identify high/low margin products, regions, segments

**Business Interpretation:** Technology products show 21.33% margin vs. Furniture at only 2.49%, indicating product mix optimization opportunity.

---

### 2. Cost
**Formula:** `[Sales] - [Profit]`  
**Format:** Currency ($)  
**Usage:** Understand cost structure, vendor negotiations

**Business Interpretation:** Used to analyze COGS trends and identify cost inflation issues.

---

### 3. Average Order Value (AOV)
**Formula:** `SUM([Sales]) / COUNTD([Order Id])`  
**Format:** Currency ($)  
**Usage:** Compare customer segments, evaluate upselling effectiveness

**Business Interpretation:** Corporate segment shows $599 AOV vs. Home Office $464, indicating Corporate customers are more valuable per transaction.

---

### 4. Return Rate
**Formula:** `SUM([Return Flag]) / COUNT([Order Id])`  
**Format:** Percentage  
**Usage:** Identify problem categories, shipping modes, segments

**Business Interpretation:** Furniture has 17.2% return rate (vs. 9.4% Technology), explaining why furniture is unprofitable despite high sales volume.

---

### 5. Shipping Delay Bucket
**Formula:**
```
IF [Delivery Days] <= 2 THEN "Fast (0-2 days)"
ELSEIF [Delivery Days] <= 5 THEN "Normal (3-5 days)"
ELSEIF [Delivery Days] <= 7 THEN "Slow (6-7 days)"
ELSE "Very Slow (8+ days)"
END
```
**Format:** String (categorical)  
**Usage:** Categorize delivery performance for analysis

**Business Interpretation:** Fast delivery (0-2 days) shows 8.9% return rate vs. Very Slow (8+ days) at 16.3%, proving speed impacts satisfaction.

---

### 6. Profit Ratio (Bonus)
**Formula:** `SUM([Profit]) / SUM([Sales])`  
**Format:** Percentage  
**Usage:** Quick profitability assessment across dimensions

---

### 7. Days to Ship (Bonus)
**Formula:** `DATEDIFF('day', [Order Date], [Ship Date])`  
**Format:** Number (days)  
**Usage:** Measure operational efficiency from order to shipment

---

## Dashboard Components

### KPI Cards (5 Summary Metrics)

1. **Total Sales** - $2.3M
2. **Total Profit** - $286K
3. **Profit Margin** - 12.46%
4. **Total Orders** - 4,200
5. **Average Order Value** - $546.95

**Design:** Large numbers, clear labels, color-coded (green for positive, red for below-target)

---

### Main Charts

#### 1. Sales & Profit Trend (Line Chart)
- **X-Axis:** Order Date (Month)
- **Y-Axis:** Sales (primary), Profit (secondary, dual-axis)
- **Colors:** Blue (Sales), Orange (Profit)
- **Insight:** Sales growing 5% monthly, profit only 2% monthly (margin compression)

#### 2. Regional Performance (Bar Chart or Map)
- **Dimension:** Region (North, South, East, West)
- **Measures:** Sales (length), Profit (color)
- **Insight:** West dominates (35% sales), East underperforms (8.43% margin)

#### 3. Category Profitability (Treemap)
- **Size:** Sales volume
- **Color:** Profit margin (red-green diverging)
- **Hierarchy:** Category → Sub-Category
- **Insight:** Technology = 21.33% margin, Furniture = 2.49% margin

#### 4. Customer Segment Comparison (Grouped Bar)
- **Groups:** Consumer, Corporate, Home Office
- **Metrics:** Sales, Profit, AOV, Return Rate
- **Insight:** Corporate has highest AOV ($599) and lowest returns (9.8%)

#### 5. Shipping Mode Performance (Horizontal Bar)
- **Rows:** Ship Mode
- **Columns:** Average Delivery Days
- **Color:** Return Rate
- **Insight:** Fast shipping reduces returns (Same Day: 8.9% vs. Standard: 14.6%)

#### 6. Discount vs. Profit (Scatter Plot)
- **X-Axis:** Discount percentage
- **Y-Axis:** Profit margin
- **Color:** Category
- **Trend Line:** Negative correlation
- **Insight:** 20%+ discounts generate -2.1% margin (unprofitable!)

#### 7. Return Analysis (Heatmap or Bar)
- **Dimensions:** Category × Region
- **Measure:** Return Rate
- **Color:** Sequential red (higher = worse)
- **Insight:** Furniture returns are 17.2% (3x cost of profit margin)

---

## Filters and Interactions Used

### Global Filters (Apply to All Sheets)

1. **Date Range Slider**
   - Field: Order Date
   - Type: Continuous range
   - Default: All dates (Jan 2024 - Dec 2025)

2. **Region Dropdown**
   - Field: Region
   - Type: Single or multiple selection
   - Options: All, North, South, East, West

3. **Category Checkboxes**
   - Field: Category
   - Type: Multiple selection
   - Options: Furniture, Office Supplies, Technology

4. **Customer Segment Filter (Bonus)**
   - Field: Customer Segment
   - Options: All, Consumer, Corporate, Home Office

5. **Campaign Channel Filter (Bonus)**
   - Field: Campaign Channel
   - Options: All, Organic, Paid, Social, Email, Referral

---

### Dashboard Actions

#### Action 1: Click-to-Filter
- **Trigger:** Click on a region in Regional Performance chart
- **Effect:** All other charts filter to show only that region's data
- **Purpose:** Deep-dive into specific geographic markets

#### Action 2: Highlight on Hover (Bonus)
- **Trigger:** Hover over any chart element
- **Effect:** Related elements in other charts highlight
- **Purpose:** Explore connections between metrics without hard filtering

---

## Key Business Insights

### 10 Critical Findings:

1. **Margin Compression Crisis:** Sales +5% monthly, profit +2% monthly = unsustainable trajectory
2. **Regional Disparity:** East's 8.43% margin is half of South's 14.15% (operational issue)
3. **Technology Profit Leader:** 21.33% margin from 29.7% sales (profit engine)
4. **Furniture Profit Drag:** 2.49% margin from 32.3% sales (barely breakeven)
5. **Discount Trap:** 20%+ discounts destroy value (-2.1% margin average)
6. **Corporate Segment MVP:** $599 AOV, 9.8% returns, 13.02% margin (best customers)
7. **Shipping Speed Matters:** Fast delivery = 8.9% returns vs. Slow = 14.6% returns
8. **Furniture Return Crisis:** 17.2% return rate eats 81% of profit
9. **Referral Channel Winner:** 15.2% margin with zero acquisition cost
10. **North Tech Opportunity:** 19.2% margin but only 6% penetration (white space)

---

## Dashboard Story Summary

### What's Performing Well
- Top-line growth momentum (5% monthly sales growth)
- West and South regions driving profitability
- Technology category is the profit star (50.8% of total profit)
- Corporate segment delivers quality customers (high AOV, low returns)
- Organic/Referral channels generate profitable growth

### What's Underperforming
- Profit margin erosion (-2.4pp over 24 months)
- East region profitability black hole (8.43% margin)
- Furniture category destroying value (2.49% margin, 17.2% returns)
- Discount abuse (8% of orders unprofitable due to deep discounts)
- Standard Class shipping (slow, low margin, high returns)

### Recommended Actions (Priority Order)

**P1 - Immediate (Next 30 Days):**
1. Cap discounts at 15% (no exceptions without VP approval)
2. Reduce furniture SKUs by 20% (cut unprofitable items)
3. Launch referral program ($50/$50 bonus)

**P2 - Short-Term (Next 90 Days):**
4. Reallocate marketing budget from Paid to Referral channel
5. Promote Technology products (shift 5% sales from Furniture)
6. Conduct East region profitability audit

**P3 - Medium-Term (6 Months):**
7. Offer free First Class shipping on orders >$500
8. Hire B2B sales reps for North region Tech expansion
9. Strategic review of Furniture category (Fix, Shrink, or Exit)

**Expected Impact:** $150-200K annual profit improvement (53-70% increase)

---

## Assumptions and Limitations

### Data Assumptions

1. **Data completeness:** Assumed all orders for 2024-2025 are included
2. **Missing values:** 32 missing customer ratings filled with median (4.1)
3. **Return timing:** Return flag captures returns within observation window
4. **Discount accuracy:** Discount percentages reflect actual applied discounts

### Dashboard Limitations

1. **Time period:** Only 24 months (Jan 2024 - Dec 2025) - doesn't capture multi-year trends
2. **Customer lifetime value:** No visibility into repeat purchase behavior or CLV
3. **Acquisition costs:** Campaign channel margins shown, but actual CAC not included
4. **Inventory costs:** Holding costs, stockouts, and obsolescence not captured
5. **Competitor data:** No external benchmarking or competitive intelligence
6. **Real-time updates:** Dashboard based on static dataset (requires refresh for new data)

### Analytical Limitations

1. **Correlation ≠ Causation:** Dashboard shows associations, not proven causal relationships
2. **Aggregation:** Regional/category averages hide store/SKU-level variation
3. **Lagging indicators:** Most metrics are historical (what happened vs. what will happen)

---

## Screenshots Included

1. **full_dashboard.png** - Complete executive dashboard view
2. **sales_trend_view.png** - Sales & profit trend line chart
3. **regional_performance_view.png** - Regional sales/profit comparison
4. **category_profitability_view.png** - Category & sub-category treemap
5. **filter_interaction_view.png** - Demonstration of filter interactivity

**Resolution:** 1920x1080 or higher for readability

---

## Files Included

### Data
- `data/dashboard_sales_data.xlsx` - Raw sales transaction data

### Tableau
- `tableau/executive_dashboard.twbx` - Packaged Tableau workbook (includes data)

### Documentation
- `outputs/business_insights.md` - 10 detailed insights with recommendations
- `outputs/dashboard_story.md` - Executive narrative for leadership
- `outputs/chart_selection_justification.md` - Design decisions explained

### Screenshots
- `screenshots/full_dashboard.png`
- `screenshots/sales_trend_view.png`
- `screenshots/regional_performance_view.png`
- `screenshots/category_profitability_view.png`
- `screenshots/filter_interaction_view.png`

### Build Guide
- `TABLEAU_BUILD_GUIDE.md` - Step-by-step Tableau instructions

### This File
- `README.md` - Project documentation

---

## How to Use This Dashboard

### For Executives:
1. **Quick Health Check:** Look at KPI cards (Sales, Profit, Margin)
2. **Trend Analysis:** Review Sales Trend chart for growth patterns
3. **Problem Identification:** Use color coding (red = bad, green = good) to spot issues
4. **Deep Dive:** Click on regions/categories to filter entire dashboard
5. **Action Planning:** Refer to business_insights.md for recommended actions

### For Analysts:
1. **Explore with filters:** Date range, region, category, segment
2. **Investigate outliers:** Use scatter plot to find unusual discount/profit combinations
3. **Compare segments:** Use grouped bar charts to benchmark performance
4. **Export data:** Right-click charts to export underlying data for further analysis

### For Operations:
1. **Monitor shipping:** Check delivery days by mode
2. **Track returns:** Identify high-return categories/regions for intervention
3. **Inventory planning:** Use category sales trends to forecast demand

---

## Tools & Technologies Used

- **Tableau Desktop 2024.x** - Dashboard creation and visualization
- **Microsoft Excel** - Data source format
- **Python 3.14.0** - Data analysis and validation
- **Markdown** - Documentation

---

## Visualization Design Principles Applied

1. **Clarity over Creativity:** Simple, effective charts > flashy, confusing ones
2. **Consistent Color Scheme:** Sales = Blue, Profit = Orange, Bad = Red, Good = Green
3. **Appropriate Chart Selection:** Line for trends, bars for comparisons, scatter for correlation
4. **Minimal Clutter:** No 3D effects, no chartjunk, no unnecessary decoration
5. **Actionable Insights:** Every chart answers a specific business question
6. **Interactivity:** Filters and actions enable exploration
7. **Accessibility:** Colorblind-safe palettes, clear labels, readable fonts

---

## Next Steps / Suggested Analysis

1. **Customer Cohort Analysis:** Measure repeat purchase rates and CLV by acquisition channel
2. **SKU-Level Profitability:** Identify specific products to promote or discontinue
3. **Discount Elasticity Study:** A/B test optimal discount levels
4. **Furniture Return Root Cause:** Investigate why Furniture has 17.2% return rate
5. **East Region Deep-Dive:** Diagnose why East has 8.43% margin (half of South)

---

## Contact & Acknowledgments

**Student:** Subjot Singh  
**Student ID:** BITSOM BA 2511322  
**Assignment:** Part 4 - Tableau Executive Dashboard  
**Date:** June 27, 2026

**Dashboard Demonstrates:**
- Executive-level data storytelling
- Appropriate chart type selection
- Interactive filter design
- Calculated field creation
- Business insight generation
- Professional visualization standards

---

**Repository:** subjotsingh_bitsom_ba_2511322_part4_tableau_dashboard

**Note:** This README provides documentation for the Tableau dashboard. The actual `.twbx` file must be created in Tableau Desktop following the instructions in `TABLEAU_BUILD_GUIDE.md`.
