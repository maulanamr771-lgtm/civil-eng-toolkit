# Civil Engineering Toolkit (`civil-eng-toolkit`)

[![License: MIT](https://shields.io)](https://opensource.org)
[![Python 3.8+](https://shields.io)](https://python.org)

An open-source collection of lightweight, dependency-free Python utilities for Civil Engineering students, researchers, and junior engineers. Built to bridge manual engineering calculations with reproducible code workflows.

## Modules Included

1. **Hydraulics & Drainage (`hydraulics.py`)**
   - Open-channel uniform flow calculation using Manning's Equation for trapezoidal and rectangular sections.
   - Computes cross-sectional area ($A$), wetted perimeter ($P$), hydraulic radius ($R$), flow velocity ($V$), and discharge ($Q$).

2. **Structural Mechanics (`beam_analysis.py`)**
   - Preliminary analysis for simply supported beams under uniformly distributed loads (UDL).
   - Computes support reactions, maximum shear force ($V_{max}$), and maximum bending moment ($M_{max}$).

## Quick Start

Clone the repository and run any module directly using Python 3:

```bash
git clone https://github.com
cd civil-eng-toolkit
python hydraulics.py
