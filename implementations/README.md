# Supply Chain Implementations

Curated collection of open-source implementations, GitHub repositories, and practical examples for supply chain management.

## Table of Contents

- [General Supply Chain](#general-supply-chain)
- [Demand Forecasting](#demand-forecasting)
- [Inventory Management](#inventory-management)
- [Route Optimization](#route-optimization)
- [Warehouse Management](#warehouse-management)
- [Network Design](#network-design)
- [Simulation](#simulation)
- [Data Science Projects](#data-science-projects)
- [Full Systems](#full-systems)

## General Supply Chain

### fmc-541-check (maximusrufus)

**Description**: Screens US ocean detention & demurrage invoices against 46 CFR part 541 — the 20 required invoice elements (541.6), the 30-day issuance clock (541.7), NVOCC re-billing — with every rule quoted verbatim from the eCFR with retrieval dates; drafts 46 CFR 541.8 mitigation requests. Runs in the browser (nothing uploaded) or from the CLI; optional local OCR for scanned invoices. Not legal advice.
- **GitHub**: https://github.com/maximusrufus/fmc-541-check
- **Topics**:
  - Ocean freight detention & demurrage
  - Invoice compliance (FMC / OSRA 2022)
  - Dispute letter drafting
- **Technologies**: Python (stdlib + pypdf), Pyodide (in-browser), rapidocr (optional)
- **Hosted**: https://check.trilatic.com

### supply-chain-optimization (samirsaci)

**Description**: Comprehensive supply chain optimization examples in Python
- **GitHub**: https://github.com/samirsaci/supply-chain-optimization
- **Topics**:
  - Inventory optimization
  - Route optimization
  - Demand forecasting
  - Network design
  - Distribution planning
- **Technologies**: Python, PuLP, pandas, matplotlib
- **Blog**: https://samirsaci.com

### supplychainpy

**Description**: Python library for supply chain analysis with example implementations
- **GitHub**: https://github.com/KevinFasusi/supplychainpy
- **Features**:
  - Inventory analysis
  - ABC/XYZ classification
  - Economic order quantity
  - Reorder point calculations
  - Safety stock optimization
- **Documentation**: Comprehensive tutorials and examples

### Awesome China Sourcing (assassinationss)

**Description**: Open-source supplier verification, negotiation, and payment-safety toolkit for importing from China
- **GitHub**: https://github.com/assassinationss/awesome-china-sourcing
- **Topics**:
  - Supplier verification (six-step VERIFY system)
  - Landed cost calculation
  - CNY / Golden Week order deadline planning
  - Negotiation and quality-inspection templates
- **Technologies**: Markdown guides, client-side JavaScript tools

### ansi-x12-edi-sample-files (laozhang713)

**Description**: Retail and supply chain ANSI X12 EDI sample files (850, 855, 856, 810, 820, 824, 846, 997) modeled on Walmart, Target, Amazon Vendor, Home Depot, Costco and Kroger trading partner requirements, with segment-by-segment annotations. Useful as test fixtures for EDI parsers and for learning purchase order, ship notice and invoice flows.
- **GitHub**: https://github.com/laozhang713/ansi-x12-edi-sample-files
- **Topics**:
  - EDI purchase orders, ship notices and invoices
  - Retailer compliance test data
  - GS1-128 / SSCC-18 shipping labels
- **Technologies**: ANSI X12 (plain text)
- **Hosted**: https://ediparse.com/tools/edi-viewer-inspector (browser-based X12 viewer; files are parsed locally)
### customs-exchange-rates (AllRates-Today)

**Description**: Node.js/TypeScript client for the official exchange rates customs authorities set for customs valuation, looked up by clearance country and declaration date, so the customs value behind duty and import VAT uses the rate the authority fixed rather than a market rate. Data comes from the AllRatesToday API (API key required; past declaration dates need a paid plan).
- **GitHub**: https://github.com/AllRates-Today/customs-exchange-rates
- **Topics**:
  - Customs valuation and landed cost
  - Duty and import VAT currency conversion
  - Customs rate tables by clearance country (66 countries, 53 authorities)
- **Technologies**: TypeScript, Node.js
### PlushSource (quickman924)

**Description**: Open directory and MCP server for searching custom plush manufacturers by country, with MOQ, lead times, OEM/ODM options, and certifications
- **GitHub**: https://github.com/quickman924/plushsource-mcp
- **Topics**:
  - Custom plush manufacturer directory
  - MOQ, lead times, and certifications
  - MCP search of a public factory list
- **Technologies**: TypeScript, MCP (stdio), npm (`plushsource-mcp`)
- **Hosted**: https://plushsource.com

### ldm-calculator (ultratechai)

**Description**: Loading meter (LDM) calculator for road freight. Converts EUR, industrial or custom-size pallets into loading meters (length × width ÷ 2.4 m, divided by stack height), shows trailer, truck or container floor fill and checks total weight against the payload. Runs fully in the browser, nothing is uploaded. UI in English, Russian and Azerbaijani.
- **GitHub**: https://github.com/ultratechai/ldm-calculator
- **Topics**:
  - Road freight / FTL & LTL load planning
  - Pallet loading meters (LDM)
  - Trailer and container utilisation
- **Technologies**: HTML, vanilla JavaScript (single file, MIT)
- **Hosted**: https://ultratechai.github.io/ldm-calculator/
### Karvon (Khan-ipak)

**Description**: Open-source terminal operating system for land freight terminals: dry ports, border truck terminals, TIR parks and cross-dock warehouses. Alpha (v0.6). Models a truck visit from gate-in to gate-out: yard slots, truck-to-truck transfer and warehouse operations, stock per cargo owner, customs clearance, weighbridge readings over RS-232/TCP and billing; a truck can't leave until its work is done, cleared and paid. CMR consignment notes and invoices as PDF, roles with an audit log, reports (throughput, dwell time, revenue), REST API. UI in English, Russian, Uzbek and Turkish. MIT.
- **GitHub**: https://github.com/Khan-ipak/karvon
- **Topics**:
  - Truck terminal and dry port operations
  - Yard management
  - Cross-docking and warehouse stock
  - Customs and weighbridge
- **Technologies**: Python, FastAPI, SQLAlchemy, Alembic, PostgreSQL/SQLite, Docker
- **Demo**: https://karvon-demo.onrender.com (log in as `admin` / `admin`)

### cross-border-tariff-rules-2026 (folkkey)

**Description**: Machine-readable 2026–2027 cross-border customs & de minimis JSON rulesets with primary official government source links and verification dates (last checked 2026-12-30) covering US Section 321 suspension & FY2027 CBP MPF, EU €3/HS flat duty + enacted €2 Union Handling Fee (Regulation (EU) 2026/2108 & Delegated Regulation (EU) 2026/2152, effective 1 November 2026), UK £135 VAT/UKGT cliff, Canada CIRO/CUSMA, Australia LVIG, and Japan's 60% rule, plus zero-dependency Python 3 China+1 origin comparison and CSV pre-audit CLIs. Maintained by the author of DutyMeter, which uses these rulesets; the repository and Python scripts run locally with no DutyMeter account or API required. MIT-licensed; informational planning estimates only, not legal, tax, or customs advice.
- **GitHub**: https://github.com/folkkey/cross-border-tariff-rules-2026
- **Topics**:
  - Cross-border customs tariffs & de minimis rules (US, EU27, UK, CA, AU, JP)
  - China+1 supplier origin landed-cost comparison (CN, VN, IN, MX, KR, BD)
  - E-commerce SKU catalog CSV compliance pre-audits
- **Technologies**: JSON open datasets, Python 3 (stdlib only), CSV templates
- **Docs**: https://folkkey.github.io/cross-border-tariff-rules-2026/

### us-china-2026-hts-tariff-dataset (smartimberwolf-coder)

**Description**: MIT-licensed CSV/JSON reference dataset of 60 U.S.-China e-commerce HTS lines and zero-dependency Node.js CLI modeling additive duty stacks across Column 1 MFN, 2018 Section 301 Lists (`9903.88.01–.04`, `9903.88.15`, List 4B `9903.88.16`), heading `9903.05.31` (+12.5%), U.S. Note 52 exemptions (`9903.05.86` / `9903.05.90`), and Section 232 Note 16 non-stacking (`9903.82.09` / `9903.82.10`). Programmatically audited against official [USITC HTSUS Rev 24](https://hts.usitc.gov/), [CBP CSMS](https://www.cbp.gov/trade/automated/cargo-systems-messaging-service), [CBP CROSS](https://rulings.cbp.gov/), [USTR Section 301](https://ustr.gov/issue-areas/enforcement/section-301-investigations), and [BIS Section 232](https://www.bis.gov/section-232-investigations) sources (last checked: 2026-12-30; verification methodology documented in README). Maintained by the author of SinoScout, which uses this dataset; the repository and Node.js CLI run locally with no account or API required. Informational planning reference only — not legal, tax, or customs advice.
- **GitHub**: https://github.com/smartimberwolf-coder/us-china-2026-hts-tariff-dataset
- **Topics**:
  - USITC HTSUS additive tariff stacking (60 e-commerce SKUs)
  - Section 301 (`9903.88.xx`, `9903.05.31`) & U.S. Note 52 exemptions (`9903.05.86`, `9903.05.90`)
  - Section 232 steel/aluminum derivative non-stacking (`9903.82.09`, `9903.82.10`)
  - Landed-cost CLI & January 5, 2027 CBP Foreign IOR reference notes
- **Technologies**: CSV, JSON, Node.js (zero dependencies)

### RFQ acceptance checks (ogt-redknie)

**Description**: Six offline checks for testing purchasing and manufacturing software with fictional orders.
- **GitHub**: https://github.com/ogt-redknie/rfq-acceptance-checks
- **Topics**:
  - Minimum order quantities, carton rounding and reel costs
  - Kit availability, shift capacity and flow unit conversions
  - Line-level approval changes
- **Technologies**: Python 3.10+, unittest, decimal
- **License**: MIT
- **Affiliation**: Submitted by the LUMORDIA team, which maintains these checks.

## Demand Forecasting

### Time Series Forecasting Examples

**Repository**: Multiple implementations of forecasting models
- **Topics**:
  - ARIMA and SARIMA models
  - Prophet implementation
  - LSTM and GRU networks
  - Ensemble forecasting
  - Feature engineering
  - Cross-validation strategies

### Demand Forecasting with ML

**Common Implementations**:
1. **Prophet for Retail Demand**
   - Seasonal patterns
   - Holiday effects
   - Promotional impacts

2. **LSTM for Sequential Data**
   - Multi-step ahead forecasting
   - Multivariate inputs
   - Attention mechanisms

3. **XGBoost for Demand**
   - Feature engineering
   - Lag features
   - External variables

4. **Ensemble Methods**
   - Model averaging
   - Stacking
   - Weighted combinations

### Example Projects

**Walmart Sales Forecasting** (Kaggle)
- Historical sales data
- Store and department level
- Holiday effects
- Multiple forecasting approaches

**Rossmann Store Sales** (Kaggle)
- Daily sales forecasting
- Competition effects
- Promotional impacts
- Deep learning approaches

## Inventory Management

### Multi-Echelon Inventory Optimization

**Implementation Topics**:
- Safety stock placement
- Service level optimization
- Inventory pooling
- Risk pooling strategies
- Dynamic safety stock

**Example Code**:
```python
# Safety stock calculation
from scipy import stats

def calculate_safety_stock(demand_std, lead_time, service_level):
    """
    Calculate safety stock using normal distribution

    Args:
        demand_std: Standard deviation of demand
        lead_time: Lead time in days
        service_level: Desired service level (e.g., 0.95)

    Returns:
        Safety stock quantity
    """
    z_score = stats.norm.ppf(service_level)
    safety_stock = z_score * demand_std * (lead_time ** 0.5)
    return safety_stock
```

### ABC/XYZ Analysis

**Implementation**:
```python
import pandas as pd
import numpy as np

def abc_analysis(df, value_col, item_col):
    """
    Perform ABC analysis on inventory items

    Args:
        df: DataFrame with items and values
        value_col: Column name for values
        item_col: Column name for items

    Returns:
        DataFrame with ABC classification
    """
    # Sort by value descending
    df_sorted = df.sort_values(value_col, ascending=False).copy()

    # Calculate cumulative percentage
    df_sorted['cum_value'] = df_sorted[value_col].cumsum()
    total_value = df_sorted[value_col].sum()
    df_sorted['cum_pct'] = df_sorted['cum_value'] / total_value * 100

    # Classify
    df_sorted['class'] = 'C'
    df_sorted.loc[df_sorted['cum_pct'] <= 80, 'class'] = 'A'
    df_sorted.loc[(df_sorted['cum_pct'] > 80) & (df_sorted['cum_pct'] <= 95), 'class'] = 'B'

    return df_sorted
```

### Economic Order Quantity (EOQ)

**Implementation**:
```python
import numpy as np

def calculate_eoq(annual_demand, order_cost, holding_cost):
    """
    Calculate Economic Order Quantity

    Args:
        annual_demand: Annual demand quantity
        order_cost: Cost per order
        holding_cost: Annual holding cost per unit

    Returns:
        Optimal order quantity
    """
    eoq = np.sqrt((2 * annual_demand * order_cost) / holding_cost)
    return eoq

def calculate_total_cost(demand, order_qty, order_cost, holding_cost):
    """Calculate total inventory cost"""
    num_orders = demand / order_qty
    ordering_cost = num_orders * order_cost
    avg_inventory = order_qty / 2
    holding_cost_total = avg_inventory * holding_cost
    return ordering_cost + holding_cost_total
```

## Route Optimization

### Vehicle Routing Problem (VRP) Implementations

#### Google OR-Tools VRP Examples

**GitHub**: https://github.com/google/or-tools
**Examples**:
- Basic VRP
- VRP with time windows
- VRP with capacity constraints
- Multi-depot VRP
- Pickup and delivery

**Example**:
```python
from ortools.constraint_solver import routing_enums_pb2
from ortools.constraint_solver import pywrapcp

def solve_vrp(distance_matrix, num_vehicles, depot):
    """
    Solve Vehicle Routing Problem

    Args:
        distance_matrix: 2D array of distances
        num_vehicles: Number of vehicles
        depot: Depot location index

    Returns:
        Solution object
    """
    # Create routing index manager
    manager = pywrapcp.RoutingIndexManager(
        len(distance_matrix), num_vehicles, depot
    )

    # Create routing model
    routing = pywrapcp.RoutingModel(manager)

    # Define cost callback
    def distance_callback(from_index, to_index):
        from_node = manager.IndexToNode(from_index)
        to_node = manager.IndexToNode(to_index)
        return distance_matrix[from_node][to_node]

    transit_callback_index = routing.RegisterTransitCallback(distance_callback)
    routing.SetArcCostEvaluatorOfAllVehicles(transit_callback_index)

    # Set search parameters
    search_parameters = pywrapcp.DefaultRoutingSearchParameters()
    search_parameters.first_solution_strategy = (
        routing_enums_pb2.FirstSolutionStrategy.PATH_CHEAPEST_ARC
    )

    # Solve
    solution = routing.SolveWithParameters(search_parameters)
    return solution, routing, manager
```

#### VROOM

**Description**: Open-source optimization engine for VRP
- **GitHub**: https://github.com/VROOM-Project/vroom
- **Features**:
  - Fast solving
  - Time windows
  - Multiple vehicles
  - Skills and restrictions
  - JSON API

#### jsprit

**Description**: Java-based VRP solver
- **GitHub**: https://github.com/graphhopper/jsprit
- **Features**:
  - Various VRP variants
  - Flexible constraints
  - Rich API

### Traveling Salesman Problem (TSP)

**Implementations**:
- Exact algorithms (Dynamic Programming)
- Heuristics (Nearest Neighbor, 2-opt)
- Metaheuristics (Genetic Algorithm, Simulated Annealing)

```python
import numpy as np
from itertools import permutations

def tsp_brute_force(distance_matrix):
    """
    Solve TSP using brute force (small instances only)

    Args:
        distance_matrix: 2D array of distances

    Returns:
        Best route and distance
    """
    n = len(distance_matrix)
    cities = list(range(1, n))  # Exclude depot

    best_distance = float('inf')
    best_route = None

    # Try all permutations
    for perm in permutations(cities):
        route = [0] + list(perm) + [0]
        distance = sum(
            distance_matrix[route[i]][route[i+1]]
            for i in range(len(route)-1)
        )

        if distance < best_distance:
            best_distance = distance
            best_route = route

    return best_route, best_distance
```

## Warehouse Management

### Warehouse Layout Optimization

**Topics**:
- Slotting optimization
- Pick path optimization
- Storage location assignment
- Cross-docking design

### Order Batching

**Implementation**:
```python
import numpy as np
from sklearn.cluster import KMeans

def order_batching_clustering(orders, n_batches):
    """
    Batch orders using clustering

    Args:
        orders: Array of order locations
        n_batches: Number of batches

    Returns:
        Batch assignments
    """
    kmeans = KMeans(n_clusters=n_batches, random_state=42)
    batch_assignments = kmeans.fit_predict(orders)
    return batch_assignments
```

### Picker Routing

**Strategies**:
- S-shape routing
- Largest gap
- Combined (composite)
- Optimal (Dynamic Programming)

## Network Design

### Facility Location Problem

**Implementation using PuLP**:
```python
from pulp import *

def facility_location(demands, capacities, fixed_costs, transport_costs):
    """
    Solve facility location problem

    Args:
        demands: Customer demands
        capacities: Facility capacities
        fixed_costs: Fixed costs to open facilities
        transport_costs: Transport cost matrix

    Returns:
        Optimal solution
    """
    # Define problem
    prob = LpProblem("Facility_Location", LpMinimize)

    # Indices
    customers = range(len(demands))
    facilities = range(len(capacities))

    # Decision variables
    y = LpVariable.dicts("facility", facilities, cat='Binary')
    x = LpVariable.dicts("flow",
                         [(i,j) for i in customers for j in facilities],
                         lowBound=0)

    # Objective: minimize total cost
    prob += (
        lpSum([fixed_costs[j] * y[j] for j in facilities]) +
        lpSum([transport_costs[i][j] * x[i,j]
               for i in customers for j in facilities])
    )

    # Constraints
    # Demand satisfaction
    for i in customers:
        prob += lpSum([x[i,j] for j in facilities]) == demands[i]

    # Capacity constraints
    for j in facilities:
        prob += lpSum([x[i,j] for i in customers]) <= capacities[j] * y[j]

    # Solve
    prob.solve()

    return prob, x, y
```

### Supply Chain Network Optimization

**Topics**:
- Multi-echelon network design
- Hub-and-spoke vs. direct shipment
- Network flow optimization
- Capacity planning

## Simulation

### SimPy Warehouse Simulation

**Example**:
```python
import simpy
import random

class Warehouse:
    def __init__(self, env, num_workers):
        self.env = env
        self.workers = simpy.Resource(env, num_workers)
        self.orders_processed = 0

    def process_order(self, order_id, processing_time):
        """Process an order"""
        print(f'{order_id} arrives at {self.env.now:.2f}')
        with self.workers.request() as request:
            yield request
            print(f'{order_id} starts processing at {self.env.now:.2f}')
            yield self.env.timeout(processing_time)
            self.orders_processed += 1
            print(f'{order_id} completed at {self.env.now:.2f}')

def order_generator(env, warehouse):
    """Generate orders"""
    order_num = 0
    while True:
        yield env.timeout(random.expovariate(1.0/5.0))  # Avg 5 minutes
        order_num += 1
        processing_time = random.uniform(2, 8)
        env.process(warehouse.process_order(f'Order {order_num}', processing_time))

# Run simulation
env = simpy.Environment()
warehouse = Warehouse(env, num_workers=3)
env.process(order_generator(env, warehouse))
env.run(until=100)
print(f'Total orders processed: {warehouse.orders_processed}')
```

### Supply Chain Simulation

**Topics**:
- Bullwhip effect demonstration
- Inventory dynamics
- Production-inventory systems
- Multi-echelon systems

## Data Science Projects

### Kaggle Competition Solutions

**Supply Chain Competitions**:
- Walmart Recruiting - Store Sales Forecasting
- Rossmann Store Sales
- Corporación Favorita Grocery Sales Forecasting
- M5 Forecasting - Accuracy & Uncertainty

### Public Datasets and Benchmarks

**Packrift Packaging Optimization Benchmark Corpus**:
- **GitHub**: https://github.com/Packrift/packaging-optimization-benchmark-corpus
- **Dataset Release**: https://github.com/Packrift/packaging-optimization-benchmark-corpus/releases/tag/v2026.05.14
- **Live Corpus**: https://packrift.github.io/packaging-optimization-benchmark-corpus/
- **Focus**:
  - Packaging SKU retrieval and source-spec quality checks
  - Dimensional-weight, carton-fit, parcel/freight routing, and warehouse slotting benchmark pages
  - 1,000 exact-spec product records with 24 page types per SKU

**VetWarehouses Public Facility Directory**:
- **Website**: https://vetwarehouses.com/directory
- **Methodology**: https://vetwarehouses.com/methodology
- **Access**: Free to browse without an account (web directory, not an open-source repository)
- **Focus**:
  - 10,000+ U.S. warehouse, distribution and cold-storage facility profiles organized by state and city
  - Public records compiled with source, retrieval date and geography (regulatory history, flood and wildfire context, NOAA climate normals, FEMA disaster declarations, road/rail/port/airport access)
  - Missing data shown as unknown rather than as absent risk; useful for facility location, 3PL due diligence and network resilience research
**EDGAR Supply Chain**:
- **GitHub**: https://github.com/GerritPro/edgar-supply-chain
- **Data**: https://github.com/GerritPro/edgar-supply-chain/tree/main/data
- **Focus**:
  - Major customers that 3,049 US-listed companies disclose in their latest 10-K, 20-F or 40-F (the ASC 280 10% customer rule), with the share of revenue and a link to the filing
  - 1,767 customer and supplier concentration rows plus a 322-edge supplier-customer graph between listed companies (CSV and JSON, CC BY 4.0)
  - MIT-licensed Python extractor that reads XBRL tags, tables and filing text from SEC EDGAR

**US Trucking Carrier Census and Crashes by State (FMCSA aggregates)**:
- **Dataset**: https://www.kaggle.com/datasets/buildtm/us-trucking-carrier-census-and-crashes-by-state
- **Source**: FMCSA Motor Carrier Census (data.transportation.gov dataset az4n-8mr2) and FMCSA Crash File (dataset aayw-vxb3)
- **Collected**: snapshot of 2026-12-19, monthly series January 2015 to November 2026
- **License**: CC0 1.0 (the source files are US federal government works)
- **Focus**:
  - New USDOT numbers per month and state, by operation type (interstate, intrastate hazmat, intrastate non-hazmat) and fleet size band
  - Census of about 4.45 million US-addressed carriers by state, status, operation type and fleet size
  - Truck and bus crashes, fatalities, injuries and tow-aways per month and state
  - Aggregates only: no carrier names, addresses, phone numbers or USDOT numbers; useful for carrier market sizing, capacity and safety research

**4Q2026 North America IFTA Fuel Tax Rates & 5-State Weight-Distance Dataset**:
- **GitHub**: https://github.com/WooodHead/us-ifta-fuel-tax-rates-58-jurisdictions-2026-dataset
- **Source**: [IFTA, Inc. Tax Rate Matrix (4Q2026)](https://www.iftach.org/taxmatrix4/), last checked 2027-01-01
- **License**: MIT
- **Disclosure**: Maintained by the author of [FleetTax Desk](https://fleettax.windseed.app/) (optional paid plan; all repository datasets and CLI tools are free)
- **Focus**:
  - Official `4Q2026` (Oct 1 – Dec 31, 2026) IFTA diesel, gasoline, CNG, and LNG rates across all 58 North American member jurisdictions (48 contiguous U.S. states + 10 Canadian provinces), KY and VA diesel/gasoline surcharges (IN surcharge applies to propane only in 4Q2026), and mid-quarter split-rate notes for IN, NL, and OH
  - Complete 114-bracket official statutory GVW rate schedules for the 5 separate U.S. weight-distance states (2,000-lb steps for OR, NY, NM, and CT; flat 60,000+ lb rate for KY), all verified 2027-01-01: [OR Table A](https://www.oregon.gov/odot/Forms/Motcarr/9928-2024.pdf) (eff. 2024-01-01), [NY HUT MT-903-I Table 1](https://www.tax.ny.gov/pdf/current_forms/motor/mt903i.pdf) (eff. 2022-01-01), [KY KYU](https://drive.ky.gov/Motor-Carriers/Pages/KYU.aspx) (`KRS 138.660`, eff. 1988-07-01), [NM WDT](https://realfile.tax.newmexico.gov/Weight%20Distance%20Tax%20Act%20Amended%20August%202026.pdf) (`NMSA 7-15A-6` / Laws 2026 Ch. 4 SB 2, eff. 2026-07-01), and [CT HUF](https://portal.ct.gov/drs/businesses/highway-use-fee/huf) (`CGS 12-493a`, eff. 2023-01-01)
  - MIT-licensed CSV/JSON datasets and a zero-dependency Python 3 CLI for quarterly IFTA return calculations, combined per-1,000-mile highway tax benchmarking, and interstate pre-tax diesel arbitrage

### GitHub Project Collections

**Awesome Lists**:
- awesome-supply-chain
- awesome-logistics
- awesome-operations-research

## Full Systems

### Open Source WMS/ERP

#### ERPNext

**Description**: Open-source ERP system
- **GitHub**: https://github.com/frappe/erpnext
- **Website**: https://erpnext.com/
- **Modules**:
  - Inventory Management
  - Warehouse Management
  - Manufacturing
  - Purchase and Sales
  - Accounting

#### Odoo

**Description**: Open-source business apps
- **GitHub**: https://github.com/odoo/odoo
- **Website**: https://www.odoo.com/
- **Modules**:
  - Inventory
  - Manufacturing
  - Purchase
  - Sales
  - Warehouse

### Blockchain Supply Chain

#### Hyperledger Fabric Examples

**GitHub**: https://github.com/hyperledger/fabric-samples
- Supply chain traceability
- Food tracking
- Pharmaceutical tracking
- Asset transfer

#### TradeLens

**Description**: Blockchain-based shipping platform
- IBM and Maersk collaboration
- Container tracking
- Documentation digitization

## Academic Research Code

### Papers with Code

**Website**: https://paperswithcode.com/
- Search for "supply chain"
- Filter by task (forecasting, optimization, etc.)
- Find papers with available implementations

### GitHub Research Repositories

**Common Patterns**:
- University research groups
- Conference paper implementations
- Journal article code
- Thesis projects


### Trade Compliance, Customs & Supplier Verification Tools

- **[China-EU Compliance Checklist](https://github.com/dloptimber-cmd/china-eu-compliance-checklist)** — MIT-licensed checklists for importers verifying Chinese suppliers and collecting data for EU GPSR (Regulation (EU) 2023/988) technical files and EU Battery Passport (Regulation (EU) 2023/1542); operational reference, not legal advice (last checked 2026-12-30).
- **[IncoDesk MCP Server & Local Trade Workstation](https://github.com/yinghang815-create/incodesk-mcp)** ([incodesk.com](https://incodesk.com/)) — Open-source MIT-licensed MCP server and local-first workstation for 18-digit China USCC supplier validation (GB 32100), 6-digit WCO HS code lookup, Incoterms 2020 DDP/CIF/FOB landed-cost modeling, and 195-market customs pre-clearance checks.
- **[China USCC & Importer Kit](https://github.com/yinghang815-create/china-uscc-hs-importer-kit)** ([tools.chinabrandpath.com](https://tools.chinabrandpath.com/tools)) — Browser-local trade compliance utilities covering 5,613 WCO HS6 subheadings, ISO 2859-1 AQL inspection sampling, container LFD demurrage tracking, and B2B specification sheets with zero login.

## Learning Projects

### Beginner Projects

1. **ABC Analysis Tool**
   - Read inventory data
   - Calculate ABC classification
   - Visualize results

2. **EOQ Calculator**
   - Input: demand, costs
   - Calculate optimal order quantity
   - Sensitivity analysis

3. **Simple Demand Forecast**
   - Historical data
   - Moving average
   - Visualization

### Intermediate Projects

1. **Inventory Optimization System**
   - Multiple SKUs
   - Safety stock calculation
   - Reorder point logic
   - Dashboard

2. **Route Optimization Tool**
   - Multiple stops
   - Distance calculation
   - OR-Tools integration
   - Map visualization

3. **Warehouse Simulation**
   - Order arrival process
   - Worker resources
   - Performance metrics
   - What-if analysis

### Advanced Projects

1. **Demand Forecasting Pipeline**
   - Data preprocessing
   - Multiple models
   - Model selection
   - Deployment (API)

2. **Supply Chain Network Optimizer**
   - Multi-echelon network
   - Facility location
   - Flow optimization
   - Scenario analysis

3. **End-to-End Supply Chain System**
   - Forecasting module
   - Inventory planning
   - Transportation planning
   - Reporting dashboard

## Code Quality Best Practices

### Structure
- Modular design
- Clear function/class names
- Documentation (docstrings)
- Type hints (Python 3.5+)

### Testing
- Unit tests (pytest)
- Integration tests
- Test coverage >80%
- Continuous integration

### Documentation
- README with clear instructions
- Requirements.txt or environment.yml
- Usage examples
- API documentation

### Version Control
- Meaningful commit messages
- Branch strategy
- Pull request process
- Code review

## Resources for Learning

### Online Tutorials
- Real Python (supply chain tutorials)
- Towards Data Science (Medium)
- Analytics Vidhya
- KDnuggets

### Video Courses
- YouTube channels (Tech with Tim, Corey Schafer)
- Coursera supply chain courses
- edX operations research
- DataCamp

### Books with Code
- "Python for Data Analysis" (GitHub repo)
- "Forecasting: Principles and Practice" (R code)
- "Introduction to OR" (examples available)

---

**Last Updated**: October 2025
