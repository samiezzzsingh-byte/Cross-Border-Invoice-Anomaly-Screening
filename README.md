# Cross-Border Invoice Anomaly Screening

## Project Overview

This project analyses 500 synthetic cross-border invoices to identify potential financial anomalies, unpaid invoice risks and unusual vendor-related patterns.

The project simulates an audit analytics scenario involving an Indian subsidiary and a German parent company, with transactions denominated in INR and EUR.

The objective is to demonstrate how data analytics can support financial audit procedures, risk identification and business decision-making.

## Projektübersicht (Deutsch)

**Cross-Border Invoice Anomaly Screening – Rechnungsdatenanalyse**

Dieses Projekt demonstriert, wie Datenanalyse zur Identifikation potenzieller Unregelmäßigkeiten in grenzüberschreitenden Rechnungsdaten eingesetzt werden kann.

Der Datensatz umfasst 500 synthetische Rechnungen in EUR und INR und simuliert ein Geschäftsszenario zwischen einer indischen Tochtergesellschaft und einer deutschen Muttergesellschaft.

Für die Analyse wurden folgende Technologien eingesetzt:

- Python und Pandas für Datenbereinigung und Datenaufbereitung
- PostgreSQL und SQL für Datenanalyse und Risikobewertung
- Microsoft Excel für Berichte und Pivot-Analysen
- Microsoft Power BI für interaktive Dashboards

Das Projekt umfasst sieben analytische Kontrollbereiche, darunter Duplikaterkennung, potenzielle Rechnungsaufteilung, Steuerberechnungsabweichungen, Wechselkursabweichungen und Funktionstrennung.

**Ergebnis:** 13 potenzielle Auffälligkeiten wurden identifiziert. Alle Ergebnisse basieren auf synthetischen Daten und erfordern eine weitere fachliche Prüfung.

*Hinweis: Dieses Projekt ist eine Portfolio-Demonstration und keine formelle Wirtschaftsprüfung, Steuerberatung oder rechtliche Compliance-Bestätigung.*

## Business Objectives

- Identify duplicate and near-duplicate invoices.
- Detect potential invoice splitting.
- Identify tax calculation mismatches.
- Examine foreign exchange rate deviations.
- Identify potential financial year-end cut-off issues.
- Highlight segregation of duties conflicts.
- Analyse unpaid invoices and vendor exposure.
- Prioritise transactions for further investigation.

## Tools and Technologies

- Python
- Pandas
- PostgreSQL
- SQL
- Microsoft Excel
- Microsoft Power BI
- GitHub

## Project Scope

The project covers invoice data preparation, audit testing, SQL-based analysis, Excel reporting and Power BI dashboard development.

**Important:** The dataset is synthetic and the identified findings are illustrative. They are not evidence of actual fraud or misconduct.

## Project Structure

```text
Cross_Border_Invoice_Anomaly_Screening/
│
├── 01_Project_Documents/
├── 02_Data/
├── 03_Python/
├── 04_SQL/
├── 05_Excel/
├── 06_PowerBI/
├── 07_Reports/
└── README.md
```



## Key Audit Tests

| Control | Audit Test |
|---|---|
| R1 | Duplicate Invoice Detection |
| R2 | Near-Duplicate Invoice Detection |
| R3 | Invoice Splitting Detection |
| R6 | Tax Calculation Mismatch |
| R8 | Foreign Exchange Deviation |
| R9 | Financial Year-End Cut-off |
| R11 | Segregation of Duties |

## Key Analysis Results

- Total invoices analysed: 500
- Unpaid invoices: 179
- Paid invoices: 172
- Pending invoices: 149
- High-priority unpaid invoices: 63 (Power BI snapshot as of 1 January 2027)
- Medium-priority unpaid invoices: 38 (Power BI snapshot as of 1 January 2027)
- Low-priority unpaid invoices: 78 (Power BI snapshot as of 1 January 2027)
- Potential audit findings identified: 13

### Important Observations

- SAP showed the highest unpaid exposure in both INR and EUR.
- HCL Technologies (INR) had the highest unpaid percentage at 56%.
- Invoice splitting was the most frequent category in the audit findings.
- All identified findings require further human review.

## Limitations & Disclaimer

- The dataset contains 500 synthetic invoices, not actual company transactions.
- Risk thresholds are illustrative and require business validation.
- Invoice ageing is calculated using invoice dates because due-date information is unavailable.
- INR and EUR exposures are analysed separately.
- Potential anomalies do not automatically indicate fraud.
- Findings require human investigation and supporting documentation.
- Production implementation would require verified financial records and validated business rules.

## Project Workflow

1. Business problem identification and project planning.
2. Synthetic invoice dataset creation.
3. Data cleaning and preparation using Python and Pandas.
4. Audit testing and anomaly detection using Python.
5. SQL analysis using PostgreSQL.
6. Data validation and quality checks.
7. Excel reporting and dashboard preparation.
8. Interactive dashboard development using Power BI.
9. Final audit insights and business recommendations.

## Skills Demonstrated

- Data cleaning and preprocessing
- Exploratory data analysis
- Python and Pandas
- SQL queries and window functions (LAG, LEAD, RANK, DENSE_RANK)
- Financial data analysis
- Audit analytics and risk identification
- Data visualisation
- Business reporting
- Dashboard development
- Analytical problem-solving

## Data and Analysis Notes

The 500-invoice dataset was used for SQL analysis, data validation, and Power BI reporting. The 13 potential audit findings were generated through separate Python-based audit testing scripts, including controlled test scenarios. These findings are illustrative and require further investigation.

Unpaid invoice priority categories use invoice age as of the query refresh date (`CURRENT_DATE`). The saved Day 20 priority CSV records 60 High, 39 Medium and 80 Low, while the Power BI snapshot dated 1 January 2027 records 63 High, 38 Medium and 78 Low. Both totals cover 179 unpaid invoices; the distribution changes as invoice age increases.

## Project Screenshots

### Power BI Dashboard
![Power BI Dashboard](PowerBI_Dashboard.png)

### Excel Audit Report — Overview
![Excel Report Top](Excel_Audit_Report.png.PNG)

### Excel Audit Report — Analysis
![Excel Report Middle](Excel_Audit_Report_Middle.png.PNG)

### Excel Audit Report — Final Insights
![Excel Report Bottom](Excel_Audit_Report_Bottom.png.PNG)
