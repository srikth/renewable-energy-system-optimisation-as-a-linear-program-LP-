# Renewable Energy System Optimisation Using Linear Programming (LP)

**An Optimization-Based Study of Renewable Energy Integration and Electricity System Decarbonisation**

## Overview

This project explores the economic and technical challenges of transitioning towards a low-carbon electricity generation system using **Linear Programming (LP)**.

A mathematical optimization model is developed in Python to determine the optimal combination of solar energy, wind energy, natural gas generation, and battery storage required to satisfy hourly electricity demand while minimizing total system costs.

The study investigates how progressively restricting natural gas generation influences electricity costs, renewable energy capacity requirements, and battery storage infrastructure.

A synthetic one-week electricity demand profile (168 hours) is used to simulate different energy generation scenarios and evaluate the cost implications of decarbonisation.

## Objectives

- Develop a linear programming model for renewable electricity system optimization.
- Determine optimal solar and wind generation capacities.
- Evaluate the contribution of battery storage to renewable energy integration.
- Investigate the economic impact of reducing natural gas dependency.
- Compare electricity system costs under different gas-generation constraints.
- Explore the trade-offs between renewable energy infrastructure and system reliability.

## Methodology

### 1. Electricity Demand Modelling

A synthetic hourly electricity demand profile is generated over a seven-day period (168 hours).

The demand model incorporates:
- Daily consumption variations.
- Sinusoidal demand patterns.
- Random fluctuations to represent demand uncertainty.

### 2. Renewable Energy Generation

Solar and wind generation are modelled using time-dependent capacity factors.

**Solar Energy**
- Generation availability depends on daylight hours.
- Cloud conditions introduce variations in solar availability.
- Solar capacity factors are constrained between zero and one.

**Wind Energy**
- Wind availability is represented using a stochastic time-series model.
- Temporal persistence is incorporated to simulate variations in wind conditions.

### 3. Battery Storage Modelling

Battery storage is introduced to balance fluctuations between electricity generation and demand.

The model considers:
- Charging and discharging power constraints.
- Battery energy capacity.
- State of charge (SOC).
- Charging and discharging efficiency.
- Cyclic energy balance over the simulated week.

The battery has a one-way charging and discharging efficiency of 92%.

### 4. Linear Programming Optimization

The optimization problem minimizes the total electricity system cost subject to operational and infrastructure constraints.

**Decision Variables**

| Variable | Description | Unit |
|---|---|---|
| Solar capacity | Installed solar generation capacity | MW |
| Wind capacity | Installed wind generation capacity | MW |
| Gas capacity | Installed natural gas generation capacity | MW |
| Battery capacity | Installed battery storage capacity | MWh |
| Generation | Hourly solar, wind and gas output | MW |
| Battery operation | Charging, discharging and SOC | MWh / MW |

**Objective Function**

The objective is to minimize the combined investment and operating costs:

\[
\min C =
C_{\text{solar}}+
C_{\text{wind}}+
C_{\text{gas}}+
C_{\text{battery}}+
C_{\text{fuel}}
\]

Subject to:

- Hourly electricity supply-demand balance.
- Solar and wind generation availability.
- Generation capacity constraints.
- Battery charging and discharging limits.
- Battery state-of-charge constraints.
- Natural gas generation limits.

The optimization problem is solved using `scipy.optimize.linprog` with the HiGHS optimization method.

## Decarbonisation Scenarios

Five different natural gas generation constraints are evaluated.

| Scenario | Maximum gas share |
|---|---:|
| Baseline | 100% |
| Scenario 1 | 10% |
| Scenario 2 | 5% |
| Scenario 3 | 2% |
| Scenario 4 | 0% |

These scenarios investigate the effect of progressively reducing the permitted contribution of natural gas to total electricity demand.

## Results and Analysis

### Optimization Results

The model produces the following illustrative results:

| Gas limit | Gas utilized | System cost (EUR/MWh) |
|---:|---:|---:|
| 100% | 13.3% | 61.0 |
| 10% | 10.0% | 61.6 |
| 5% | 5.0% | 63.9 |
| 2% | 2.0% | 65.8 |
| 0% | 0.0% | 67.4 |

### Cost of Decarbonisation

The optimization results indicate an increase in modeled electricity system costs as natural gas generation is progressively restricted.

![Cost of Decarbonising](Screenshot%202026-12-16%20161245.png)

### Key Findings

- The unrestricted gas scenario produces the lowest modeled system cost.
- Restricting gas generation increases investment requirements for renewable energy infrastructure.
- Solar generation capacity increases as natural gas constraints become more restrictive.
- Battery storage requirements increase to support electricity balancing.
- The zero-gas scenario demonstrates the feasibility of meeting the modeled demand without natural gas generation under the assumed conditions.

The results illustrate the economic trade-offs associated with transitioning towards renewable-based electricity systems.

## Technology Stack

| Technology | Application |
|---|---|
| Python | Computational modelling |
| NumPy | Numerical computation and data generation |
| SciPy | Linear programming optimization |
| SciPy Sparse Matrices | Efficient constraint matrix construction |
| Matplotlib | Data visualization |

## Installation and Execution

**1. Clone the repository**

```bash
git clone https://github.com/srikth/renewable-energy-system-optimisation-as-a-linear-program-LP-.git
```

**2. Navigate to the project directory**

```bash
cd renewable-energy-system-optimisation-as-a-linear-program-LP-
```

**3. Install dependencies**

```bash
pip install numpy scipy matplotlib
```

**4. Execute the model**

```bash
python main.py
```

The program generates optimization results for each gas-generation scenario and saves the cost comparison graph as:

`energy_cost_curve.png`

## Project Structure

```text
renewable-energy-system-optimisation/
│
├── main.py
├── Screenshot 2026-12-16 161245.png
└── README.md
```

## Limitations and Future Improvements

This project uses synthetic electricity demand, illustrative technology costs, and simulated renewable energy availability. The results should therefore be interpreted as an optimization experiment rather than a real-world electricity market forecast.

Potential future developments include:

- Integration of real-world electricity demand datasets.
- Historical solar and wind resource modelling.
- Seasonal and long-term energy system optimization.
- Battery degradation and replacement cost modelling.
- Carbon emissions constraints and carbon pricing.
- Comparison of different renewable energy investment strategies.
- Expansion towards multi-region electricity network optimization.

## Conclusion

This project demonstrates the application of mathematical optimization and scientific computing to renewable energy system planning.

By integrating solar generation, wind generation, natural gas generation, and battery storage within a linear programming framework, the model provides a quantitative illustration of the relationship between natural gas dependency, renewable infrastructure requirements, and electricity system costs.

**Research Areas:** Renewable Energy Systems | Energy Economics | Mathematical Optimization | Linear Programming | Scientific Computing

---

**Author:** Srikanth Shanmugam

**GitHub:** https://github.com/srikth

**Repository:** https://github.com/srikth/renewable-energy-system-optimisation-as-a-linear-program-LP-
