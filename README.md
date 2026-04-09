# Smart EV Battery Digital Twin for Predictive Monitoring and Preventive Maintenance

## Project Overview

This project presents a Smart EV Battery Digital Twin developed using historical battery charging data and predictive mathematical modelling.

A digital twin is a virtual battery model that predicts how a real EV battery should behave under different operating conditions.

The system uses battery charging dataset values to train predictive models and compares live battery input with expected battery behaviour.

---

## Features

- Digital twin based battery prediction
- Live battery input through dashboard
- Predictive modelling using polynomial fitting
- Preventive maintenance decision logic
- Interactive dashboard with multiple battery graphs

---

## Parameters Used

The battery dataset includes:

- SOC
- Voltage
- Current
- Battery Temperature
- Ambient Temperature
- Charging Duration
- Degradation Rate
- Efficiency
- Charging Cycles

---

## Graphs Included

1. Charging Duration vs SOC  
2. Voltage vs Current  
3. Battery Temperature vs Degradation  
4. Charging Cycles vs Degradation  
5. Charging Duration vs Efficiency  
6. Ambient Temperature vs Battery Temperature  

---

## Digital Twin Logic

Historical battery data is used to generate predictive mathematical models using polynomial fitting.

The red line in each graph represents digital twin prediction.

The blue point represents live battery input.

---

## Preventive Decision Logic

The system generates preventive actions based on live battery condition:

- If actual SOC > predicted SOC → Stop charging  
- If battery temperature high → Cooling required  
- If degradation above expected → Maintenance required  

---

## Technologies Used

- Python
- Streamlit
- Pandas
- NumPy
- Plotly

---

## Run the Project

Install dependencies:

```bash
pip install streamlit pandas numpy plotly