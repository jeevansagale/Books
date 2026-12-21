# MIS --- Unit I: Foundations of Information Systems

**Course:** BCE24EM01 · S.Y. B.Tech Computer Engineering · Sem IV\
**Purpose:** Fast exam revision + important diagrams and comparison
tables

------------------------------------------------------------------------

## 1. One-page revision summary

### System

A **system** is a set of interconnected components working together to
achieve a common objective.

**Basic model:** Input → Processing → Output, supported by Feedback and
Control.

-   **Input:** Raw data/resources enter the system.
-   **Processing:** Input is transformed.
-   **Output:** Results are produced.
-   **Feedback:** Information about system performance.
-   **Control:** Monitoring and corrective action.

**Characteristics:** Organization, Interaction, Interdependence,
Integration, Common objective.

### Information System (IS)

An **Information System** is an organized combination of people and
technology that collects, processes, stores and distributes information
to support operations and decision-making.

**Five components/resources --- H-S-D-P-N:** 1. **Hardware:** Physical
devices --- computers, servers, scanners. 2. **Software:** Programs and
procedures --- operating systems, applications, ERP. 3. **Data:** Facts
and records --- customer details, orders, sales. 4. **People:** End
users and IT specialists --- employees, managers, developers. 5.
**Networks:** Communication resources --- internet, LAN, routers.

**IS activities --- I-P-O-S-C:** - **Input:** Capture data. -
**Processing:** Calculate, classify, sort or transform data. -
**Output:** Present useful information. - **Storage:** Save data for
future use. - **Control:** Check accuracy, security and reliability.

**Data vs Information:** Data is raw facts; information is processed,
organized data that has meaning and supports decisions.

### E-Business

**E-Business** is the use of internet and digital technologies to
conduct and manage business activities. It includes e-commerce as well
as internal and supporting operations.

**Importance:** Global reach, lower operating costs, 24/7 availability,
faster transactions, improved customer service, better communication,
automation and data-driven decisions.

**Types:** B2B (business--business), B2C (business--consumer), C2C
(consumer--consumer), C2B (consumer--business), B2G
(business--government).

### Trends in Information Systems

-   **Cloud computing:** Computing resources delivered over the
    internet.
-   **AI:** Systems performing tasks that normally require human
    intelligence.
-   **Big data analytics:** Analysing large/complex datasets for
    patterns and insights.
-   **IoT:** Connected physical devices that collect and exchange data.
-   **Mobile computing:** Accessing systems through mobile devices.
-   **Blockchain:** Distributed ledger with tamper-resistant records.
-   **Cybersecurity:** Protecting systems, networks and data.
-   **Automation:** Technology performing tasks with reduced manual
    effort.

### Types of Information Systems

-   **TPS:** Records routine transactions; e.g., ATM or sales
    transaction.
-   **MIS:** Produces routine summaries/reports for managers; e.g.,
    monthly sales report.
-   **DSS:** Analyses data/models to support semi-structured decisions;
    e.g., demand forecasting.
-   **EIS:** Gives executives highly summarized strategic information;
    e.g., CEO dashboard.
-   **ES:** Uses a knowledge base and inference rules to provide expert
    recommendations.
-   **OAS:** Supports office work and communication; e.g., documents and
    email.
-   **KMS:** Captures, stores and shares organizational knowledge.

**Management levels:** Operational → TPS; Middle management → MIS/DSS;
Strategic/top management → EIS. (DSS can support different managerial
levels depending on the decision.)

### Managerial Challenges of IT

Security threats, privacy, high implementation/maintenance costs, rapid
technological change, system integration, employee resistance, skill
shortages, reliability/downtime and legal compliance.

**Management responses:** Security controls, privacy policies, IT
budgeting, staff training, change management, integration standards,
backups, disaster recovery and compliance processes.

**Useful examples:** Amazon --- online orders, inventory and
recommendations; banks --- transaction processing, mobile banking,
security and regulatory compliance; Zomato --- order capture, payment
validation and delivery tracking.

------------------------------------------------------------------------

## 2. Important diagrams

### A. Basic system model

``` text
             FEEDBACK
          ┌─────────────┐
          │             ▼
INPUT ──► PROCESSING ──► OUTPUT
          │
          ▼
       CONTROL
```

### B. Information System components

``` text
       INFORMATION SYSTEM
                │
    ┌───────────┼───────────┐
    │           │           │
 HARDWARE    SOFTWARE      DATA
    │           │           │
    └───────────┼───────────┘
                │
          PEOPLE + NETWORKS
```

### C. Information System activities

``` text
INPUT ──► PROCESSING ──► OUTPUT
  │                         │
  └────────► STORAGE ◄──────┘

CONTROL monitors the activities and protects
accuracy, security and reliability.
```

### D. Information Systems by management level

``` text
       STRATEGIC LEVEL
              EIS
               ▲
       MANAGEMENT LEVEL
           MIS / DSS
               ▲
       OPERATIONAL LEVEL
              TPS
```

*Note: This is a simplified hierarchy for introductory exam answers.*

### E. E-Business order flow

``` text
Customer places order
        │
        ▼
E-business platform
        │
        ├──► Payment processing
        │
        ├──► Inventory / order processing
        │
        ▼
Delivery and customer service
        │
        ▼
Order status, feedback and analytics
```

------------------------------------------------------------------------

## 3. Important comparison tables

### A. Information System vs Information Technology

  -----------------------------------------------------------------------
  Information System (IS)             Information Technology (IT)
  ----------------------------------- -----------------------------------
  Complete arrangement for            Technology infrastructure used to
  collecting, processing and using    handle information
  information                         

  Includes people, processes, data    Includes hardware, software and
  and technology                      networks

  Focuses on organizational           Focuses on technological
  information needs                   capabilities

  Broader concept                     Enables and supports an IS
  -----------------------------------------------------------------------

### B. IS components vs IS activities

  Components/resources: what an IS uses   Activities: what an IS does
  --------------------------------------- -----------------------------
  Hardware                                Input
  Software                                Processing
  Data                                    Output
  People                                  Storage
  Networks                                Control

### C. Data vs Information

  Data                     Information
  ------------------------ -------------------------------
  Raw facts                Processed and organized data
  May lack context         Has meaning and context
  Input to processing      Output of processing
  Example: 500, 300, 200   Example: Total sales = ₹1,000

### D. E-Business vs E-Commerce

  -----------------------------------------------------------------------
  E-Business                          E-Commerce
  ----------------------------------- -----------------------------------
  Broader concept                     Part of e-business

  Covers digital business operations  Focuses on online buying and
  and processes                       selling

  Includes internal and external      Primarily covers commercial
  activities                          transactions

  Example: digital HR, inventory and  Example: placing an online order
  customer operations                 
  -----------------------------------------------------------------------

### E. Types of E-Business

  -----------------------------------------------------------------------
  Type                    Participants            Example
  ----------------------- ----------------------- -----------------------
  B2B                     Business to Business    Manufacturer selling to
                                                  wholesaler

  B2C                     Business to Consumer    Amazon selling to a
                                                  customer

  C2C                     Consumer to Consumer    OLX-style resale

  C2B                     Consumer to Business    Freelancer providing
                                                  services to a company

  B2G                     Business to Government  Supplier bidding for a
                                                  government contract
  -----------------------------------------------------------------------

### F. TPS vs MIS vs DSS vs EIS vs ES

  -------------------------------------------------------------------------
  System            Main purpose      Typical users       Example
  ----------------- ----------------- ------------------- -----------------
  TPS               Process routine   Operational staff   ATM transaction
                    transactions                          

  MIS               Provide routine   Middle managers     Monthly sales
                    management                            report
                    reports                               

  DSS               Support analysis  Managers/analysts   Demand
                    and                                   forecasting
                    semi-structured                       
                    decisions                             

  EIS               Support strategic Senior executives   Executive KPI
                    executive                             dashboard
                    decisions                             

  ES                Provide           Users needing       Rule-based fault
                    recommendations   specialist guidance diagnosis
                    using encoded                         
                    expert knowledge                      
  -------------------------------------------------------------------------

**Quick recall:** - TPS --- What transaction occurred? - MIS --- What is
happening in the business? - DSS --- What options should we evaluate? -
EIS --- How is the organization performing strategically? - ES --- What
recommendation follows from expert rules?

### G. People resources: end users vs IS specialists

  -----------------------------------------------------------------------
  End users                           IS specialists
  ----------------------------------- -----------------------------------
  Use the information system to       Develop, operate or maintain
  perform their work                  information systems

  Examples: customers, sales staff,   Examples: programmers, system
  managers                            analysts, DB administrators
  -----------------------------------------------------------------------

------------------------------------------------------------------------

## 4. Exam-writing checklist

For a **5-mark** answer: 1. Start with a precise definition. 2. Draw a
labelled diagram where relevant. 3. Explain 4--5 key points. 4. Add one
real business example. 5. End with a one-line conclusion.

For an **8-mark** answer: 1. Definition and introduction. 2. Detailed
labelled diagram/table. 3. Explain all relevant types/components/steps.
4. Add examples. 5. Include advantages, importance or challenges where
relevant. 6. Conclude clearly.

**High-priority revision:** Five IS components/resources; five IS
activities; IS vs IT; E-Business vs E-Commerce; B2B/B2C/C2C/C2B; trends;
TPS/MIS/DSS/EIS/ES; managerial challenges.

------------------------------------------------------------------------

**Unit I coverage:** Foundations of Information Systems --- all eight
topics.
