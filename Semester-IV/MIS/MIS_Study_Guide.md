::: {.cover}
# MANAGEMENT INFORMATION SYSTEMS
## Study and practical reference guide

**Course:** BCE24EM01 · S.Y. B.Tech Computer Engineering  
**Institution / regulation:** PCCOE · Regulation 2023 · syllabus context 2026–27  
**Semester context:** IV (the supplied syllabus header says III; discrepancy retained)  
**Credits / hours:** 2 credits · 30 teaching hours  
**Assessment:** FA 20 + SA 30 = 50 marks  
**Audience:** Second-year undergraduate Computer Engineering  
**Version:** 1.0 · **Prepared:** 20 December 2026  
**Build pipeline:** Path A · Pandoc 3.1.11.1 · Chromium 144.0.7559.96 · PyMuPDF 1.26.7  
**Tested on:** Python 3.13.5, pandas 2.2.3, Matplotlib 3.10.8, SQLite (Python stdlib)  
**Data status:** synthetic retail example; Python and SQLite exercises executed

**Purpose:** concise, exam-focused notes for information systems, data resources, decision support, AI in business, and enterprise applications.
:::

> **Source note.** The guide follows the four-unit syllabus and topic wording in the supplied MIS prompt and Semester IV context. The original university syllabus PDF was not uploaded. The header discrepancy (“Semester III” inside the Semester IV pages) is recorded rather than silently changed.

## Course map and study strategy

| Unit | Hours | Main outcome | Study focus |
|---|---:|---|---|
| I — Foundations of Information Systems | 7 | Explain systems, IS resources/activities, system types and e-business | Memorize components, TPS/MIS/DSS/EIS comparisons, examples |
| II — Data Resource Management | 7 | Explain databases, DBMS approach, data planning, warehousing and mining | OLTP vs OLAP, data lifecycle, ETL, data-mining process |
| III — Decision Making | 8 | Explain DSS, EIS, portals and AI in business | Decision stages, DSS components, AI use cases and risks |
| IV — Business Applications | 8 | Explain functional systems and CRM/ERP/SCM/e-commerce/e-payments | Compare CRM/ERP/SCM; learn one end-to-end process |

**Assessment context:** written Semester Assessment (SA) = 30 marks; FA1 = 10; FA2 = 10; total = 50. No TW/OR/PR is specified in the supplied MIS prompt. Unit hours add to 30.

**Four-phase study plan:** Phase 1 = Unit I (one-page system taxonomy + examples); Phase 2 = Unit II (database/warehouse comparisons + SQLite task); Phase 3 = Unit III (decision models + AI use-case analysis); Phase 4 = Unit IV (functional systems + CRM/ERP/SCM + Odoo workflow). Finish each phase with the five unit practice questions in Section 23; then complete all 20 in mixed revision.

## Syllabus coverage matrix

| Syllabus item | Planned section | Diagram / example | Verification |
|---|---|---|---|
| **Unit I:** systems concepts; components, resources and activities of IS | 1–2 | Input-process-output-storage-control; IS resource diagram | Definitions and component mapping |
| Role of e-business; trends; types of IS | 3–4 | TPS/MIS/DSS/EIS hierarchy; e-business model table | Comparisons and examples |
| Managerial challenges of IT; self-study case for each IS type | 5 | Challenge / mitigation matrix; mini cases | Scope and example audit |
| **Unit II:** database concepts and types; DB management approach | 6 | Database vs DBMS; DBMS architecture | Terminology audit |
| Implementing data resource management; challenges; accessing databases | 7 | Data governance lifecycle | Process audit |
| Database development; data planning and DB design | 8 | Database development lifecycle | Design sequence |
| Data warehouses; data mining; self-study database tool | 9–10 | ETL pipeline; OLTP/OLAP; SQLite exercise | Python/SQLite execution |
| **Unit III:** business and decision support; decision-support trends | 11 | Simon decision cycle | Stage mapping |
| DSS; EIS; enterprise portals | 12–13 | DSS components; DSS vs EIS vs portal | Comparison table |
| Overview of AI technologies in business | 14 | Business AI use-case matrix and risk cycle | NIST AI RMF reference |
| Self-study data analytical tool | 15 | Python/pandas retail analysis | Executed script and assertions |
| **Unit IV:** e-business systems; functional systems; IT in business | 16–17 | Functional system map | Business-process mapping |
| Marketing, manufacturing, HR, accounting and finance systems | 17 | Department-to-information mapping | Example validation |
| CRM, ERP and SCM | 18 | CRM/ERP/SCM comparison | Official product documentation |
| E-commerce and electronic payment processes | 19 | Order-to-cash and UPI payment flow | NPCI/RBI sources |
| Real-world case study; self-study MIS tool | 20–21 | Integrated retail case; Odoo 19 workflow | Odoo official documentation |
| Exam preparation | 22–23 | Model answers, questions and revision sheet | Unit coverage audit |

---

# UNIT I — Foundations of Information Systems

## 1. Systems concepts

**System:** a set of interrelated components that work together to achieve a goal by accepting inputs, processing them and producing outputs.

| System concept | Meaning | Business example |
|---|---|---|
| Input | Data/resources entering the system | Customer order, payment request |
| Processing | Transforming input into useful form | Validate order, calculate tax |
| Output | Result produced | Invoice, dispatch list, sales report |
| Feedback | Output information used to adjust the system | Reorder stock after low-inventory alert |
| Control | Rules that compare actual performance with target | Approval limit, fraud rule |
| Boundary | Defines what is inside the system | A retailer's order-management system |
| Environment | External entities affecting the system | Suppliers, banks, customers, regulators |
| Interface | Point where systems exchange information | Payment gateway API |

### Open-loop vs closed-loop system

- **Open loop:** executes without using feedback to adjust its operation.
- **Closed loop:** monitors output and uses feedback/control to correct or improve performance.

![Figure 1. Components and activities of an information system](diagrams/is_framework.svg){width=95%}

## 2. Information systems: components, resources and activities

**Information System (IS):** an organized combination of people, procedures, hardware, software, data and networks that collects, processes, stores and distributes information to support operations and decisions.

### IS resources

| Resource | Includes | Example |
|---|---|---|
| People | End users, managers, analysts, IT staff | Store operator, data analyst |
| Hardware | Physical computing and communication devices | POS terminal, server, scanner |
| Software | System and application programs | ERP, browser, operating system |
| Data | Facts stored and processed | Orders, products, payroll records |
| Networks | Communication infrastructure and services | LAN, Internet, Wi-Fi |
| Procedures | Rules and methods for operating the system | Approval workflow, backup procedure |

### IS activities

| Activity | What happens | Example |
|---|---|---|
| Input | Capture data | Scan barcode |
| Processing | Validate, calculate, classify, summarize | Calculate order total |
| Output | Deliver information | Receipt / dashboard |
| Storage | Retain data for future use | Save order record |
| Control and feedback | Protect system and detect deviations | Reconcile cash; flag stock shortage |

**Mnemonic:** `P-H-S-D-N-P` = People, Hardware, Software, Data, Networks, Procedures. Activities: `I-P-O-S-C` = Input, Process, Output, Storage, Control.

## 3. Types of Information Systems

Information systems support different organizational levels. The categories can overlap in real products; classify them by their primary purpose.

![Figure 2. Information systems by organizational support](diagrams/is_types.svg){width=95%}

| System | Main purpose | Primary users | Typical information | Example |
|---|---|---|---|---|
| TPS — Transaction Processing System | Capture and process routine, high-volume transactions | Operational staff | Detailed, current records | Retail billing / ticket booking |
| OAS — Office Automation System | Support office communication and productivity | All office roles | Documents, messages, calendars | Email, word processing |
| KWS/KMS — Knowledge Work / Knowledge Management System | Create, store and share organizational knowledge | Specialists and knowledge workers | Designs, reports, expertise | Engineering knowledge base |
| MIS — Management Information System | Convert operational data into routine managerial information | Middle managers | Periodic, summarized, exception reports | Monthly sales by region |
| DSS — Decision Support System | Help analyze semi-structured decisions using data and models | Managers/analysts | Interactive scenarios and forecasts | What-if inventory planning |
| EIS/ESS — Executive Information/Support System | Support strategic monitoring and executive decisions | Senior executives | Highly summarized KPIs and trends | Executive performance dashboard |
| Enterprise systems | Integrate processes across departments | Multiple functions | Shared cross-functional data | ERP, CRM, SCM |

### TPS vs MIS vs DSS vs EIS/ESS vs Enterprise System

| Dimension | TPS | MIS | DSS | EIS/ESS | Enterprise System |
|---|---|---|---|---|---|
| Focus | Record transactions | Routine control/reporting | Analyze alternatives | Strategic overview | Integrate processes |
| Decision type | Structured / operational | Mostly structured | Semi-structured | Unstructured / strategic | Supports multiple levels |
| Time horizon | Immediate | Daily / weekly / monthly | Current + future scenarios | Long-term trends | End-to-end operations |
| Output | Receipts, transaction records | Periodic reports | Models, scenarios | Dashboards, scorecards | Shared records/workflows |
| Data | Detailed and current | Summarized TPS data | Internal + external | Highly aggregated | Shared operational data |

**Knowledge Work Systems (KWS)** help specialists create new knowledge/designs; **Knowledge Management Systems (KMS)** capture, organize and share existing organizational knowledge. **Important distinction:** ERP is not another name for MIS. ERP is an integrated enterprise application suite. MIS is the broader management-information discipline and may use reports and data supplied by ERP/TPS systems.

### Mini case studies for each type (self-study)

| Type | Case | Why it fits |
|---|---|---|
| TPS | A bank ATM records cash withdrawal and balance inquiry transactions | Captures routine transactions accurately |
| OAS | HR team uses mail, calendar and shared documents | Automates office work and communication |
| KMS | Engineering team stores incident fixes and design standards | Preserves reusable organizational knowledge |
| MIS | Branch manager receives weekly region-wise revenue and stock report | Summarizes operations for control |
| DSS | Planner compares demand forecasts under three reorder policies | Supports what-if analysis |
| EIS | CEO dashboard shows revenue, margin, cash and customer-retention KPIs | High-level strategic monitoring |
| Enterprise system | A Tata-style manufacturer links procurement, production, stock and finance (illustrative only) | Shares data across functions |

## 4. E-business: role, scope and trends

**E-business:** use of digital networks and information systems to perform and coordinate business processes, including internal operations and relationships with customers, suppliers and partners.

**E-commerce** is narrower: buying and selling goods/services electronically. E-business includes e-commerce plus procurement, supply-chain coordination, HR, customer service, collaboration and internal workflows.

| E-business model | Parties | Example |
|---|---|---|
| B2B | Business to business | Manufacturer sells to distributor |
| B2C | Business to consumer | Online retailer sells to an individual |
| C2C | Consumer to consumer | Marketplace connects individual sellers/buyers |
| C2B | Consumer to business | Creator licenses content to a company |
| B2G / G2B | Business and government | E-procurement portal |

**Business value:** wider reach, 24×7 self-service, faster transactions, lower search/coordination cost, personalization and better visibility of demand. **Risks:** cyberattacks, privacy misuse, fraud, platform dependence, outages, logistics failures and digital exclusion.

### Common digital-business trends

- Mobile commerce and omnichannel customer journeys.
- Cloud applications and API-based integration.
- Data analytics, personalization and recommender systems.
- AI-assisted customer service, forecasting and document processing.
- Automation and digital workflows.
- Digital payments and embedded finance.
- Cybersecurity, privacy and responsible data use.

## 5. Managerial challenges of IT

| Challenge | Management question | Practical response |
|---|---|---|
| Strategic alignment | Does IT solve a real business problem? | Define measurable objectives and KPIs |
| Cost and value | Is total cost justified? | Evaluate lifecycle cost, ROI and process impact |
| Integration | Can old and new systems exchange correct data? | Standards, APIs, master-data governance |
| Cybersecurity | Can data/services be disrupted or stolen? | Access controls, monitoring, backups, incident response |
| Privacy and compliance | Is personal data collected and used appropriately? | Data minimization, retention rules, consent/legal review |
| Data quality | Can managers trust the reports? | Validation, ownership, lineage and reconciliation |
| Change management | Will staff adopt the system? | Training, communication and process redesign |
| Vendor dependence | Can the business migrate or operate if a vendor changes? | Portability, contracts, exit plan, open standards |
| AI risk | Are outputs accurate, fair, explainable and monitored? | Human review, testing, governance and escalation |

**5-mark answer outline:** define MIS/IS → draw the system model → explain resources and activities → give a business example → state benefits and one limitation.

**Likely questions:**
1. Define an information system and explain its components/resources.
2. Compare TPS, MIS, DSS and EIS with examples.
3. Differentiate e-business and e-commerce; explain e-business models.

---

# UNIT II — MIS in Data Resource Management

## 6. Database concepts and the DBMS approach

**Data:** raw facts (e.g., quantity = 3). **Information:** data organized to answer a question (e.g., total units sold this week). **Database:** organized collection of related data. **DBMS:** software to define, store, query, update, secure and recover a database.

| File-based approach | Database management approach |
|---|---|
| Separate application files | Shared managed database |
| Repeated copies of data | Controlled redundancy and shared definitions |
| Inconsistency risk | Integrity constraints and transactions |
| Program-dependent file formats | Data abstraction and data independence |
| Ad hoc access is difficult | Query language and controlled access |
| Security/recovery duplicated across apps | DBMS provides common security and recovery facilities |

### Database types (classify by different dimensions)

| Classification | Types | Use / distinction |
|---|---|---|
| Data model | Relational, document, key-value, graph, wide-column | How data is represented |
| Workload | Operational / OLTP, analytical / OLAP | Transactions vs analysis |
| Deployment | Centralized, distributed, cloud-managed | Where data is hosted/managed |
| Structure | Structured, semi-structured, unstructured data stores | Shape of stored data |

**DBMS functions:** schema definition, query processing, transaction management, concurrency control, integrity enforcement, authorization, backup/recovery, metadata/catalog management and performance administration.

## 7. Data resource management and implementation challenges

**Data resource management:** organizational practices, roles, processes and technologies used to treat data as a managed business asset throughout its lifecycle.

### Lifecycle

1. **Plan:** identify business purpose, data owners, definitions and quality needs.
2. **Acquire:** collect data from operational systems and authorized sources.
3. **Validate:** check completeness, accuracy, consistency, uniqueness and timeliness.
4. **Store and protect:** define schema, access rights, encryption, backup and retention.
5. **Use and share:** provide controlled access through queries, reports, APIs and analytics.
6. **Archive / dispose:** retain only as required and securely dispose when permitted.

| Governance concept | Meaning |
|---|---|
| Data owner | Accountable business owner for a data domain |
| Data steward | Maintains definitions and quality rules |
| Data custodian | Technical team operating storage, access and protection |
| Metadata | Data about data: meaning, source, format, owner, lineage |
| Master data | Shared core entities such as customer, product, supplier |
| Reference data | Controlled codes/lists such as currency or order status |
| Data lineage | Trace of where data came from and how it changed |
| Data quality | Fitness for purpose across accuracy, completeness, consistency, uniqueness and timeliness |

**Challenges:** siloed data, duplicate records, inconsistent definitions, access bottlenecks, privacy/security, legacy migration, scale/cost, poor ownership, skill gaps and unreliable integrations.

## 8. Database access, planning and database development

**Database planning:** define information needs, business rules, stakeholders, data domains, ownership, security, integration and future growth before selecting technology.

### Database development lifecycle

1. **Requirements analysis:** identify users, processes, reports, data and constraints.
2. **Conceptual design:** draw ER model; define entities and relationships.
3. **Logical design:** convert to relational/document structures; define keys and constraints.
4. **Physical design:** select indexes, partitions, storage and deployment choices.
5. **Implementation and migration:** create schema, load and validate data.
6. **Testing and deployment:** test correctness, access, recovery, performance and user workflows.
7. **Operations:** monitor, back up, tune, audit and evolve the database.

### Access methods

| Method | Example | When useful |
|---|---|---|
| SQL/query interface | `SELECT ... FROM orders` | Ad hoc or application queries |
| Forms / reports | Sales-entry form, monthly report | Business users who do not write queries |
| Application / API | Web app calls service endpoint | Integrated workflows |
| BI / analytics connector | Power BI or Python reads a controlled view | Analysis across datasets |
| ETL / ELT pipeline | Scheduled data extraction and transformation | Warehouse refresh |

### Database design checklist

- Each field has one clear meaning and appropriate type.
- Define primary keys, foreign keys and uniqueness rules.
- Avoid uncontrolled duplication and update anomalies.
- Validate ranges, required fields and relationships.
- Separate transactional and analytical workloads when necessary.
- Define access control, backup, recovery, retention and audit requirements.

## 9. Data warehouses and OLAP

**Data warehouse (DW):** an integrated data store designed primarily for analysis and management decision support, often combining historical data from multiple operational sources. A common process uses ETL or ELT to extract, transform/clean and load data [R6].

![Figure 3. Data resource and analytics pipeline](diagrams/warehouse.svg){width=100%}

### OLTP vs OLAP

| Dimension | OLTP — Online Transaction Processing | OLAP — Online Analytical Processing |
|---|---|---|
| Goal | Run daily operations | Analyze trends and performance |
| Queries | Short, frequent inserts/updates/lookups | Complex scans, joins and aggregations |
| Data | Current, detailed | Historical, integrated, often summarized |
| Users | Cashiers, customers, operational apps | Managers, analysts, executives |
| Design | Often normalized for write consistency | Often dimensional/star models for analytics |
| Example | Record a sale | Compare quarterly sales by product and region |

### Warehouse concepts

- **Fact table:** numeric business measures plus dimension keys (e.g., quantity, sales amount).
- **Dimension table:** descriptive context (e.g., date, product, store, customer).
- **Star schema:** central fact table linked to denormalized dimensions.
- **Data mart:** smaller subject/department-focused analytical store.
- **ETL:** extract → transform → load. **ELT:** extract → load → transform, often inside the destination platform.
- **OLAP operations:** roll-up (summarize), drill-down (detail), slice (one dimension value), dice (subcube), pivot (rotate dimensions).

**Example:** a retail fact table stores each sale's quantity and amount. Date, product, region and channel dimensions allow the manager to ask “Which product category grew in the West during March?”

![Figure 4. Retail sales star schema](diagrams/star_schema.svg){width=86%}

**Database vs data warehouse vs data mining**

| Concept | What it is | Main purpose | Example |
|---|---|---|---|
| Database | Organized data store managed by a DBMS | Run and record business operations | Store each order and payment |
| Data warehouse | Integrated historical data store | Analyze trends across time and business areas | Compare quarterly revenue by region |
| Data mining | Analytical process/techniques | Discover patterns, groups, anomalies or predictions | Find products frequently bought together |

## 10. Data mining and the self-study database tool

**Data mining:** applying statistical and computational techniques to find useful patterns, relationships, groups, anomalies or predictive signals in data [R7]. It is not the same as simply querying a database.

### Data mining process (simplified KDD-style view)

Business objective → select data → clean/prepare → explore/model → evaluate → communicate/deploy → monitor.

| Technique | Purpose | Business example |
|---|---|---|
| Classification | Predict a category/label | Fraud / not-fraud flag |
| Regression | Predict numeric value | Demand or revenue forecast |
| Clustering | Group similar records without labels | Customer segments |
| Association rules | Find items/events that co-occur | Products frequently bought together |
| Anomaly detection | Find unusual observations | Abnormal transaction pattern |
| Time-series analysis | Model values across time | Seasonal demand forecasting |

**Caution:** correlation is not automatically causation. Biased, incomplete or leaked data can make a model appear accurate while failing in real use. Evaluate on appropriate held-out data and check business impact.

### Self-study database tool: SQLite + DB Browser / DBeaver

SQLite is a file-based relational database engine suitable for a small local learning dataset. The supplied `database_demo.py` uses Python's built-in `sqlite3` module to create `mis_demo.sqlite`, insert the CSV data and run an operational lookup plus a monthly management report. DB Browser for SQLite or DBeaver can be used as a graphical viewer; exact GUI menus depend on installed version.

**Actual executed output:**

```text
Database: examples/mis_demo.sqlite
Rows inserted: 12
Operational lookup (order 1001): (1001, '2026-01-04', 'Wireless Mouse', 2, 1598.0)
Monthly management report:
  2026-01: orders=4, revenue_INR=6,990
  2026-02: orders=4, revenue_INR=9,986
  2026-03: orders=4, revenue_INR=16,893
Total revenue (INR): 33,869
All assertions: PASS
```

**5-mark answer outline:** define database/DBMS → compare file and DBMS approaches → list DBMS functions → describe data planning/lifecycle → explain warehouse and mining with a business example.

**Likely questions:**
1. Explain data resource management and the database development lifecycle.
2. Compare OLTP and OLAP; explain data warehouse architecture and ETL.
3. Define data mining and explain classification, clustering, association and regression with business examples.

---

# UNIT III — MIS in Supporting Decision Making

## 11. Business decisions and decision-making process

**Decision making:** selecting an action from available alternatives to solve a problem or exploit an opportunity.

| Decision type | Meaning | Example | Information need |
|---|---|---|---|
| Structured | Routine, rules can be specified | Approve an order below a fixed credit limit | Detailed and predictable |
| Semi-structured | Some rules exist, judgment is also needed | Decide next month's stock quantity | Data + model + manager judgment |
| Unstructured | Novel, strategic and judgment-heavy | Enter a new market | Broad internal/external information |

### Simon's decision-making phases

![Figure 5. Decision-making cycle and information support](diagrams/decision.svg){width=90%}

1. **Intelligence:** scan environment, identify and define the problem.
2. **Design:** develop and analyze alternatives/models.
3. **Choice:** compare alternatives and select one.
4. **Implementation:** execute, monitor results and feed back learning.

**Example:** sales fall in one region. Intelligence identifies the decline; design tests pricing, promotion and distribution options; choice selects a campaign; implementation measures weekly sales and revises the plan.

## 12. Decision Support Systems (DSS)

**DSS:** an interactive computer-based system that combines data, analytical models and a user interface to support decisions, especially semi-structured problems.

### Typical DSS components

| Component | Role | Example |
|---|---|---|
| Data management subsystem | Stores/queries internal and external data | Sales history, market prices |
| Model management subsystem | Runs analytical models | Forecasting, optimization, what-if analysis |
| Knowledge subsystem (optional) | Stores rules/knowledge | Reorder policy, expert rules |
| User interface / dialog | Lets user ask questions and inspect results | Dashboard, scenario controls |
| User / decision maker | Interprets results and chooses | Supply-chain planner |

### Types of DSS (common classification)

| Type | Main support | Example |
|---|---|---|
| Data-driven | Explore large data stores | Sales dashboard with drill-down |
| Model-driven | Mathematical/statistical models | Production scheduling optimization |
| Knowledge-driven | Rules or expert knowledge | Fault diagnosis / credit-policy recommendation |
| Document-driven | Search and analyze documents | Contract / policy analysis |
| Communication-driven | Group collaboration | Meeting and group decision platform |

**What-if analysis:** change an input and observe output (e.g., what happens to profit if price drops by 5%?). **Sensitivity analysis:** vary one or more assumptions to see how much the result changes. **Goal-seeking:** determine input values required to reach a target output.

## 13. EIS/ESS and enterprise portals

**EIS/ESS:** executive-oriented information support that presents concise internal/external indicators, trends, exceptions and drill-downs for strategic monitoring.

| DSS | EIS/ESS |
|---|---|
| Supports a specific or semi-structured decision | Supports senior-level strategic oversight |
| More interactive models and scenarios | Highly summarized KPIs, trends and exceptions |
| User often analyst/manager | User often executive |
| Example: compare warehouse locations | Example: enterprise performance dashboard |

**Enterprise portal:** a role-based web gateway that provides users a unified entry point to applications, information, collaboration tools and services. A portal may connect HR, finance, project, document and customer systems; it is not necessarily the database or ERP itself.

| Portal capability | Example |
|---|---|
| Personalization | Employee sees their approvals and tasks |
| Single sign-on / access | One entry point to authorized systems |
| Search and aggregation | Find policies and reports from multiple sources |
| Collaboration | Team discussions and shared documents |
| Workflow | Submit leave request or purchase approval |

## 14. AI technologies in business

| Technology | What it does | Business use case | Key control |
|---|---|---|---|
| Machine learning | Learns patterns from data | Demand forecasting, churn prediction | Data quality, drift and bias checks |
| Natural language processing | Processes/generates human language | Support-ticket routing, document extraction | Privacy, accuracy and human review |
| Computer vision | Interprets images/video | Defect inspection, shelf monitoring | Error thresholds and review |
| Recommendation systems | Rank relevant items/content | Product recommendations | Relevance, fairness, manipulation checks |
| RPA | Automates repetitive UI/workflow tasks | Invoice data entry | Exception handling and audit trail |
| Expert systems | Applies encoded rules/knowledge | Eligibility or troubleshooting rules | Rule maintenance and traceability |
| Generative AI | Produces text, code, images or summaries | Drafting, summarizing, knowledge assistance | Verify output; prevent data leakage |
| Optimization | Finds good decisions under constraints | Routing, staffing, production planning | Validate assumptions and constraints |

**AI in MIS:** AI can improve forecasting, personalization, anomaly detection and automation, but it does not remove the need for accountable management decisions.

### Responsible AI / risk management

NIST's AI Risk Management Framework organizes risk work into four functions: **Govern, Map, Measure and Manage** [R8]. It is a voluntary risk-management framework, not an Indian statute or a guarantee of safety.

- **Govern:** define accountability, policies and oversight.
- **Map:** understand purpose, context, affected people and risks.
- **Measure:** test performance, validity, reliability, bias, security and impact.
- **Manage:** prioritize, mitigate, monitor and respond to risks.

**Example:** an AI resume-screening tool should be tested for job relevance and disparate impact, provide meaningful human oversight, protect applicant data, and allow a review/appeal process.

## 15. Self-study analytics tool: Python + pandas

The accompanying dataset `examples/retail_orders.csv` is **synthetic teaching data** (12 fictional orders from Jan–Mar 2026). It is not sourced from Amazon, Flipkart or any real business.

The script `examples/analyze_retail.py` calculates:

- Revenue = `quantity × unit_price`.
- Cost = `quantity × unit_cost`.
- Gross profit = `revenue − cost` (not net profit; operating expenses and tax are excluded).
- Monthly and category/region summaries.

![Figure 6. Revenue by month for the synthetic retail dataset](examples/monthly_revenue.png){width=85%}

**Actual executed output:**

```text
Rows analyzed: 12
Total revenue (INR): 33,869
Gross profit (INR): 15,619

Monthly summary:
  month  orders revenue_inr gross_profit_inr
2026-01       4       6,990            3,420
2026-02       4       9,986            5,166
2026-03       4      16,893            7,033

Revenue by category:
Electronics      14,288            6,478
Home             11,187            4,967
Apparel           8,394            4,174

Revenue by region:
West              10,592
South              9,093
North              7,991
East               6,193

All assertions: PASS
```

**Interpretation:** revenue rises month to month in this small sample; Electronics has the highest category revenue and West the highest regional revenue. This describes only the synthetic sample and does not establish a real market trend.

**5-mark answer outline:** define decision making → explain structured/semi-structured/unstructured decisions → draw Simon's phases → explain DSS components → differentiate DSS and EIS with examples.

**Likely questions:**
1. Explain DSS architecture/components and its role in decision making.
2. Differentiate DSS and EIS/ESS; explain enterprise portals.
3. Explain applications and risks of AI technologies in business.

---

# UNIT IV — MIS in Business Applications

## 16. E-business systems and IT in business

**Business information system:** a system designed to support one or more organizational processes using data, software, people and procedures.

IT contributes to business through:

- **Operational excellence:** automate transactions, reduce errors and improve throughput.
- **New business models:** digital storefronts, subscriptions, marketplaces and platforms.
- **Customer/supplier intimacy:** integrated order, service and supplier information.
- **Improved decision making:** analytics, dashboards and forecasting.
- **Competitive advantage:** differentiated service, speed, reach or cost structure.
- **Business continuity:** resilient infrastructure, backup, incident response and recovery.

## 17. Functional business information systems

| Function | Typical system / data | Decisions supported | Example KPI / report |
|---|---|---|---|
| Marketing | Campaign, leads, segments, customer interactions | Segment choice, campaign allocation, retention | Conversion rate, customer acquisition cost |
| Sales | Leads, quotes, orders, pipeline | Forecast and territory planning | Pipeline value, win rate |
| Manufacturing / operations | BOM, work orders, machines, quality, capacity | Scheduling, quality and capacity planning | Yield, cycle time, defect rate |
| Human resources | Employee, attendance, payroll, recruitment, learning | Hiring, staffing, training and retention | Time to hire, attrition, payroll accuracy |
| Accounting | General ledger, AP, AR, tax, assets | Financial reporting and control | Receivables aging, closing time |
| Financial management | Cash, budgets, capital, risk, forecasts | Funding, investment, cash and risk decisions | Cash flow, liquidity, budget variance |
| Procurement | Vendors, purchase orders, contracts | Supplier selection and sourcing | Purchase price variance, supplier lead time |
| Customer service | Cases, complaints, service history | Resolution and retention | First response time, resolution rate |

### Functional silos vs integrated systems

A functional system optimizes one department. An integrated enterprise system shares data and workflows across functions. Integration reduces repeated entry and enables end-to-end visibility, but requires common data definitions, access control, process ownership and change management.

## 18. CRM, ERP and SCM

### CRM — Customer Relationship Management

**CRM:** strategy and supporting systems for managing customer/prospect interactions across marketing, sales, commerce and service. CRM centralizes customer context and interaction history [R1].

- Operational CRM: sales automation, campaign execution, service cases.
- Analytical CRM: customer analysis, segmentation, churn/CLV insights.
- Collaborative CRM: information sharing across channels and teams.

### ERP — Enterprise Resource Planning

**ERP:** integrated applications/modules for core business processes such as finance, HR, procurement, sales, manufacturing and supply chain, usually sharing a common data model/database [R2].

Typical modules: finance/accounting, procurement, inventory, manufacturing, sales, HR, project management and reporting.

### SCM — Supply Chain Management

**SCM:** planning and coordinating the flow of materials, information and products across sourcing, production, inventory, logistics, delivery and returns [R3].

### CRM vs ERP vs SCM

| Dimension | CRM | ERP | SCM |
|---|---|---|---|
| Main question | How do we acquire, serve and retain customers? | How do we coordinate internal resources/processes? | How do we plan and move supply to meet demand? |
| Primary focus | Customer-facing interactions | Enterprise-wide operations and records | Supplier-to-customer flow |
| Typical data | Leads, accounts, contacts, cases | Orders, accounts, payroll, stock, invoices | Suppliers, demand, inventory, shipments |
| Example process | Lead → opportunity → service case | Order → inventory → invoice → ledger | Forecast → source → make → deliver → return |
| KPI | Conversion, retention, case resolution | Close time, inventory accuracy, cost | On-time delivery, lead time, fill rate |

**Memory hook:** CRM = customer; ERP = resources/processes; SCM = supply flow. In an integrated business, these systems exchange data; one product suite may provide all three capabilities, while another organization uses separate applications.

## 19. E-commerce and electronic payment processes

### E-commerce process

1. Customer discovers product and views details.
2. Adds item to cart and confirms quantity/address.
3. System calculates price, tax, shipping and discounts.
4. Inventory availability is checked/reserved.
5. Customer chooses payment method and authorizes payment.
6. Order confirmation is created; warehouse fulfils and dispatches.
7. Invoice/receipt is issued; payment and order are reconciled.
8. Delivery, returns, refund and customer support are handled.

### Electronic payment process (high-level)

Customer selects payment method → merchant checkout sends payment request to payment service/provider → payment network/banks authenticate and authorize according to the method → response returns to merchant → order status is updated → settlement/reconciliation follows. Exact routing differs among UPI, cards, net banking and wallets.

**UPI (India):** NPCI describes UPI as an instant payment system built over IMPS infrastructure that allows transfer between bank accounts using mobile platforms [R9]. A UPI PIN authorizes a bank transaction; it must not be shared with anyone. Do not store the PIN in an MIS application or ask a customer to disclose it.

The RBI's published payment-system overview identifies UPI and IMPS as real-time retail payment systems, NEFT as deferred net settlement, and RTGS as real-time gross settlement [R10].

| Payment method | Basic characteristic | Business consideration |
|---|---|---|
| UPI | Instant account-to-account payment system | Confirmation, reconciliation, refunds and failure handling |
| Card | Card issuer/network authorization | Chargebacks, fraud controls and tokenization |
| Net banking | Payment through bank interface | Redirect/status confirmation |
| Wallet / PPI | Stored-value/payment instrument, depending on issuer | Balance, KYC and issuer rules |
| Cash on delivery | Collection at delivery | Cash handling, failed delivery and reconciliation |

**Payment controls:** secure checkout, TLS, least-privilege access, tokenization where applicable, transaction IDs, idempotent status updates, reconciliation, fraud monitoring and careful protection of authentication secrets. Do not treat a browser success screen alone as proof of settlement.

## 20. Integrated case study: illustrative online retailer

**Case:** “Sahyadri Retail” is a fictional retailer selling home, apparel and electronics products online and through stores. A Zomato-like food-delivery marketplace would have analogous customer, order, restaurant/merchant, delivery and payment workflows. These are teaching analogies; neither describes a named company’s internal architecture.

![Figure 7. Integrated order-to-cash flow](diagrams/enterprise_flow.svg){width=100%}

| Step | Business event | System role | Example data |
|---|---|---|---|
| 1 | Customer visits / asks for product | CRM / commerce captures customer and interaction | Customer ID, product interest |
| 2 | Quote/order is accepted | CRM/Sales captures commercial commitment; ERP creates order | Order ID, price, address |
| 3 | Stock check / replenishment | ERP inventory + SCM checks availability and supplier demand | SKU, stock, reorder level |
| 4 | Pick, pack and ship | ERP/WMS/SCM coordinates warehouse and carrier steps | Pick list, shipment, tracking ID |
| 5 | Invoice is issued | ERP finance records receivable and tax details | Invoice ID, amount, due date |
| 6 | Customer pays | Payment provider/bank processes payment; ERP reconciles receipt | Payment reference, status |
| 7 | Service / return | CRM records case; ERP/SCM update refund and reverse logistics | Case ID, return, credit note |
| 8 | Management report | MIS/BI aggregates transactions for decisions | Revenue, margin, delivery KPI |

**Where does MIS fit?** It turns the transactional data generated by these systems into useful information: daily sales report, stock-out exception, monthly gross-margin dashboard, supplier delay report and customer-retention analysis.

## 21. Self-study MIS tool: Odoo 19 workflow

Odoo's official documentation describes a sales flow from quotation to sales order, delivery, invoice and payment [R4]. Its Inventory documentation explains warehouses, locations and stock routes [R5, R6]. Menu names and feature availability can vary by edition, configuration and deployment.

### Suggested mini-task: record one order from lead to payment

1. Use an available Odoo 19 demo/training database or a local Community deployment. Do not enter personal or payment-card data.
2. Create one fictional customer and one product with a price and stock quantity.
3. In Sales, create a quotation; confirm it into a sales order.
4. In Inventory, inspect the delivery/stock movement generated for the order. Record the product, quantity and status.
5. Create/inspect the customer invoice. Use a manual/demo payment workflow only; do not connect a real payment provider for this exercise.
6. Record the invoice/payment state and stock effect.
7. Capture screenshots of the quotation/order, delivery and invoice screens for the learning journal.

| Evidence to record | What it demonstrates |
|---|---|
| Quotation / sales order | CRM/sales process and order commitment |
| Delivery order / stock move | Inventory and logistics integration |
| Invoice | Accounting and receivable process |
| Payment state | Settlement and reconciliation status |
| One report | Management visibility over transactions |

**Alternative:** Salesforce Trailhead's “Get Started with Salesforce CRM” unit introduces CRM and the Salesforce data model using objects and records [R11]. Use it when you specifically want to explore CRM concepts rather than an integrated sales-inventory-invoice flow.

**5-mark answer outline:** define functional business systems → explain any four functions (marketing, manufacturing, HR, accounting/finance) → define CRM, ERP and SCM → compare their focus → give an integrated order example.

**Likely questions:**
1. Explain functional business information systems with examples.
2. Differentiate CRM, ERP and SCM with suitable diagrams/examples.
3. Explain e-commerce and electronic payment processes, with UPI as an example.

---

# EXAM REVISION

## 22. Model long-answer structures (5–8 marks)

### Q1. Explain components and resources of an information system.

**Definition:** An information system is an organized combination of people, hardware, software, data, networks and procedures that captures, processes, stores and distributes information.

**Diagram:** draw Input → Processing → Output, with Storage connected to Processing and Control/Feedback returning from Output to Input. Add the six resources around the process.

**Explanation:** people operate and manage the system; hardware provides devices; software gives instructions; data is the material processed; networks connect users/systems; procedures govern operation. Activities are input, processing, output, storage and control.

**Example:** a POS system scans products, reads prices, calculates totals, records payment, updates inventory and produces a receipt. A low-stock alert is feedback/control.

**Conclusion:** all resources and activities must work together; hardware or software alone is not a complete IS.

### Q2. Compare TPS, MIS, DSS and EIS.

**Definition:** these systems support different levels and decision needs in an organization. TPS captures routine operations; MIS summarizes operational data for managers; DSS analyzes alternatives for semi-structured decisions; EIS/ESS presents strategic indicators to executives.

**Comparison:**

| TPS | MIS | DSS | EIS/ESS |
|---|---|---|---|
| Detailed transaction | Periodic summary | Interactive models | Executive KPIs |
| Operational users | Middle managers | Managers/analysts | Senior executives |
| Daily sale | Weekly region report | Demand what-if analysis | Strategic margin dashboard |

**Example:** one retail sale enters TPS; daily store totals feed MIS; DSS simulates reorder quantity; EIS shows enterprise revenue/margin trend.

**Conclusion:** they are complementary, not competing names for the same tool.

### Q3. Explain data warehousing and OLAP.

**Definition:** a data warehouse integrates data from multiple sources for historical analysis and decision support. OLAP is the analytical processing of multidimensional data.

**Diagram:** Sources → ETL/ELT → Warehouse → Data mart/semantic model → Reports/OLAP/mining.

**Explanation:** operational systems are optimized for transactions; warehouse structures support complex queries and trend analysis. Dimensions provide context; facts store measures. OLAP operations include roll-up, drill-down, slice, dice and pivot.

**Example:** an Amazon/Flipkart-style retail manager aggregates sales by month, region and category to identify product/region patterns. This is a teaching scenario, not a claim about either company’s internal data architecture.

**Conclusion:** warehouse and OLAP separate analytical workload from daily transaction processing and improve management visibility.

### Q4. Explain DSS and EIS.

**Definition:** DSS combines data, models and a user interface for analyzing decisions; EIS/ESS gives executives summarized strategic information.

**Components:** data management, model management, interface and sometimes knowledge subsystem. Explain Simon's phases: Intelligence, Design, Choice and Implementation.

**Difference:** DSS is more analytical and scenario-driven; EIS is more summarized and KPI-oriented. An enterprise portal is a unified access gateway, not a substitute for either decision model.

**Example:** a DSS compares production plans; an EIS shows overall revenue, margin and risk indicators.

**Conclusion:** these tools improve information access but management remains accountable for decisions.

### Q5. Explain CRM, ERP and SCM.

**Definition:** CRM manages customer interactions; ERP integrates core internal processes/resources; SCM coordinates sourcing, production, inventory, logistics and delivery across the supply network.

**Diagram:** CRM captures demand/order → ERP coordinates order, stock, invoice and finance → SCM coordinates sourcing, warehouse and delivery; systems exchange shared data.

**Example:** an online order begins in a customer-facing channel, triggers ERP stock/order records, requires SCM delivery, and returns to CRM for service/retention.

**Conclusion:** they have different primary scopes but are most useful when integrated and governed consistently.

### Q6. Explain electronic payment processing and UPI.

**Definition:** electronic payment is the transfer/settlement of funds through a digital payment instrument/network rather than physical cash.

**Flow:** customer checkout → payment request → bank/network authorization according to selected method → status response → order update → settlement/reconciliation.

**UPI:** NPCI describes UPI as an instant payment system built on IMPS infrastructure; it supports account-to-account transfers using mobile platforms. A UPI PIN authorizes a transaction and must remain secret.

**Controls:** secure communication, authentication, transaction reference, idempotent status handling, fraud monitoring and reconciliation.

**Conclusion:** the payment status must be verified and reconciled; a UI message alone is not a financial ledger entry.

## 23. Quick revision sheet and practice questions

### One-line definitions

| Term | Recall |
|---|---|
| IS | People + process + technology + data producing useful information |
| TPS | Captures routine transactions |
| MIS | Produces routine managerial information |
| DSS | Supports analysis of decision alternatives |
| EIS/ESS | Executive-level strategic information |
| E-business | Digital coordination of internal and external business processes |
| DBMS | Software to define, store, query, secure and recover databases |
| Data governance | Decision rights, ownership, policies and controls for data |
| Data warehouse | Integrated data store for analysis and decision support |
| OLTP | Online transaction processing |
| OLAP | Online analytical processing |
| Data mining | Discover patterns/predictive signals from data |
| DSS | Data + models + interface + decision maker |
| Enterprise portal | Unified, role-based access to information and services |
| CRM | Manage customer/prospect relationships and interactions |
| ERP | Integrate core enterprise processes and shared data |
| SCM | Coordinate supply from sourcing to delivery/returns |
| E-commerce | Electronic buying/selling of goods/services |

### Comparisons to memorize

| Pair | Core distinction |
|---|---|
| Data vs information | Raw facts vs organized, contextual meaning |
| File processing vs DBMS | Isolated files vs managed shared data |
| OLTP vs OLAP | Run the business vs analyze the business |
| Database vs data warehouse | Current operational records vs integrated historical analysis |
| Data warehouse vs data mining | Data repository vs pattern-discovery process |
| MIS vs DSS | Routine periodic reports vs interactive decision analysis |
| DSS vs EIS | Analytical alternatives vs executive summary/KPIs |
| E-business vs e-commerce | Broad digital business processes vs electronic buying/selling |
| CRM vs ERP vs SCM | Customer interactions vs enterprise resources vs supply flow |

### Practice questions (20)

**Unit I**
1. Define a system and explain input, process, output, feedback and control.
2. Explain IS resources and activities with a business example.
3. Compare TPS, MIS, DSS, EIS and enterprise systems.
4. Differentiate e-business and e-commerce; explain B2B, B2C, C2C and C2B.
5. Discuss managerial challenges of IT and suitable controls.

**Unit II**
6. Compare file processing and the DBMS approach.
7. Explain data resource management, governance and data quality.
8. Describe database planning and the database development lifecycle.
9. Compare OLTP and OLAP; explain warehouse, data mart and ETL.
10. Explain data-mining tasks with examples.

**Unit III**
11. Differentiate structured, semi-structured and unstructured decisions.
12. Explain Simon's decision-making phases.
13. Explain the components and types of DSS.
14. Differentiate DSS, EIS/ESS and enterprise portal.
15. Discuss AI applications and risks in business.

**Unit IV**
16. Explain marketing, manufacturing, HR, accounting and financial information systems.
17. Differentiate CRM, ERP and SCM.
18. Explain an integrated order-to-cash business process.
19. Describe e-commerce and electronic payment flow with UPI.
20. Explain how an ERP tool can connect sales, inventory, invoice and payment steps.

### Last-day 30-minute revision

| Time | Revise |
|---:|---|
| 0–5 min | IS components/resources; TPS vs MIS vs DSS vs EIS |
| 5–11 min | DBMS approach; data lifecycle; OLTP vs OLAP; ETL and mining |
| 11–17 min | Simon phases; DSS components; EIS and portals; AI risks |
| 17–24 min | Functional systems; CRM vs ERP vs SCM; order-to-cash |
| 24–30 min | E-commerce/UPI flow; model answers; 20 practice questions |

## Changelog

| Version / date | Changes |
|---|---|
| 1.0 · 20 Dec 2026 | First MIS pilot; mapped all four units and 30 hours; added seven diagrams; created synthetic retail dataset, SQLite database exercise and pandas analysis; added model answers, business examples, Odoo 19 workflow and references. |

## Discrepancy and execution register

| Item | Status |
|---|---|
| Original PCCOE syllabus PDF | Not uploaded. Used supplied MIS prompt and Context_1 transcription. |
| Semester label | MIS heading in source shows “Semester III”; surrounding course context is Semester IV. Guide uses Semester IV context and preserves the discrepancy. |
| Assessment | FA 20 + SA 30 = 50 marks, as stated in supplied MIS prompt. |
| Synthetic dataset | 12 fictional retail orders; not real company data. Revenue and gross profit are computed; gross profit excludes operating expenses/tax. |
| Python/pandas analysis | Executed; assertions passed. |
| SQLite database exercise | Executed; schema, 12 inserts and two report queries verified. |
| Odoo / Salesforce UI workflow | Not executed in a live tenant; steps are based on current official documentation and should be treated as a guided exercise. |
| Visual / PDF QA | All pages rendered and inspected; text, headings, bookmarks, links and marker checks performed. |

## References — sources actually used

**Official product / institutional documentation**

- [R1] Salesforce Trailhead, *Get Started with Salesforce CRM* — CRM purpose and beginner overview. <https://trailhead.salesforce.com/content/learn/modules/lex_implementation_basics/lex_implementation_basics_welcome>
- [R2] SAP, *What is ERP?* — integrated enterprise modules and shared business data. <https://www.sap.com/products/erp/what-is-erp.html>
- [R3] IBM, *What is Supply Chain Management?* — sourcing-to-delivery flow and SCM activities. <https://www.ibm.com/think/topics/supply-chain-management>
- [R4] Odoo 19.0 Documentation, *Sales* and *Sales Quotations* — quotation-to-order-to-delivery/invoice/payment flow. <https://www.odoo.com/documentation/19.0/applications/sales/sales.html> · <https://www.odoo.com/documentation/19.0/applications/sales/sales/sales_quotations.html>
- [R5] Odoo 19.0 Documentation, *Inventory Management* — warehouse and location concepts. <https://www.odoo.com/documentation/19.0/applications/inventory_and_mrp/inventory/warehouses_storage/inventory_management.html>
- [R6] IBM, *What is a Data Warehouse?* — data integration and ETL/ELT concepts. <https://www.ibm.com/think/topics/data-warehouse>
- [R7] IBM, *What is Data Mining?* — pattern discovery and business analytics. <https://www.ibm.com/think/topics/data-mining>
- [R8] NIST, *Artificial Intelligence Risk Management Framework (AI RMF 1.0)* — Govern, Map, Measure and Manage functions. <https://www.nist.gov/itl/ai-risk-management-framework>
- [R9] NPCI, *UPI Frequently Asked Questions* — UPI overview and UPI PIN security. <https://www.npci.org.in/what-we-do/upi/faqs>
- [R10] Reserve Bank of India, *Payment Systems in India* — high-level classification of RTGS, NEFT, IMPS and UPI. <https://rbi.org.in/scripts/PublicationsView.aspx?Id=24094>
- [R11] Salesforce Trailhead, *Introduction to the Salesforce Customer Success Platform* — CRM data concepts and objects/records. <https://trailhead.salesforce.com/content/learn/modules/lex_salesforce_basics/lex_salesforce_basics_welcome>

**Course texts listed in the supplied prompt (recommended further reading; not separately used to verify current product behavior):** James A. O'Brien, *Management Information Systems*, 6th edition; W. S. Jawadekar, *Management Information Systems*, 4th edition; Kenneth C. Laudon and Jane P. Laudon, *Managing the Digital Firm*; Haag and Cummings, *Management Information Systems for the Information Age*.
