import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go

# ======================================
# PAGE CONFIG
# ======================================

st.set_page_config(page_title="EV Battery Digital Twin Dashboard", layout="wide")

st.title("🔋 EV Battery Digital Twin Dashboard")

# ======================================
# LOAD DATA
# ======================================

data = pd.read_csv("ev_battery_charging_data.csv")
data.columns = data.columns.str.strip()
data = data.iloc[:30]

# ======================================
# VARIABLES
# ======================================

SOC = data["SOC"]
Voltage = data["Voltage"]
Current = data["Current"]
BatteryTemp = data["Battery_Temp"]
AmbientTemp = data["Ambient_Temp"]
ChargingDuration = data["Charging_Duration"]
Degradation = data["Degradation_Rate"]
Efficiency = data["Efficiency"]
ChargingCycles = data["Charging_Cycles"]

# ======================================
# SORT DATA
# ======================================

duration_sorted = np.sort(ChargingDuration)
SOC_sorted = SOC.iloc[np.argsort(ChargingDuration)]

voltage_sorted = np.sort(Voltage)
current_sorted = Current.iloc[np.argsort(Voltage)]

temp_sorted = np.sort(BatteryTemp)
deg_sorted = Degradation.iloc[np.argsort(BatteryTemp)]

cycle_sorted = np.sort(ChargingCycles)
deg_cycle = Degradation.iloc[np.argsort(ChargingCycles)]

eff_sorted_x = np.sort(ChargingDuration)
eff_sorted = Efficiency.iloc[np.argsort(ChargingDuration)]

ambient_sorted = np.sort(AmbientTemp)
battery_sorted = BatteryTemp.iloc[np.argsort(AmbientTemp)]

# ======================================
# DIGITAL TWIN MODELS
# ======================================

p1 = np.polyfit(duration_sorted, SOC_sorted, 2)
p2 = np.polyfit(voltage_sorted, current_sorted, 1)
p3 = np.polyfit(temp_sorted, deg_sorted, 2)
p4 = np.polyfit(cycle_sorted, deg_cycle, 2)
p5 = np.polyfit(eff_sorted_x, eff_sorted, 2)
p6 = np.polyfit(ambient_sorted, battery_sorted, 1)

# ======================================
# LIVE SLIDER
# ======================================

live_index = st.slider("Live Data Position", 1, len(data), 10)

# ======================================
# ROW 1
# ======================================

col1, col2, col3 = st.columns(3)

with col1:
    fig1 = go.Figure()
    fig1.add_trace(go.Scatter(x=duration_sorted,y=np.polyval(p1,duration_sorted),mode='lines',name='Digital Twin'))
    fig1.add_trace(go.Scatter(x=duration_sorted[:live_index],y=SOC_sorted[:live_index],mode='markers',name='Live Data'))
    fig1.update_layout(title="Charging Duration vs SOC")
    st.plotly_chart(fig1,use_container_width=True)

    current_soc = SOC_sorted.values[live_index-1]
    if current_soc > 90:
        st.warning("Stop Charging")

with col2:
    fig2 = go.Figure()
    fig2.add_trace(go.Scatter(x=voltage_sorted,y=np.polyval(p2,voltage_sorted),mode='lines',name='Digital Twin'))
    fig2.add_trace(go.Scatter(x=voltage_sorted[:live_index],y=current_sorted[:live_index],mode='markers',name='Live Data'))
    fig2.update_layout(title="Voltage vs Current")
    st.plotly_chart(fig2,use_container_width=True)

    st.info("Electrical Monitoring Active")

with col3:
    fig3 = go.Figure()
    fig3.add_trace(go.Scatter(x=temp_sorted,y=np.polyval(p3,temp_sorted),mode='lines',name='Digital Twin'))
    fig3.add_trace(go.Scatter(x=temp_sorted[:live_index],y=deg_sorted[:live_index],mode='markers',name='Live Data'))
    fig3.update_layout(title="Temperature vs Degradation")
    st.plotly_chart(fig3,use_container_width=True)

    current_temp = temp_sorted[live_index-1]
    current_deg = deg_sorted.values[live_index-1]

    if current_temp > 35:
        st.error("Cooling Required")
    elif current_deg > 12:
        st.warning("Maintenance Required")

# ======================================
# ROW 2
# ======================================

col4, col5, col6 = st.columns(3)

with col4:
    fig4 = go.Figure()
    fig4.add_trace(go.Scatter(x=cycle_sorted,y=np.polyval(p4,cycle_sorted),mode='lines',name='Digital Twin'))
    fig4.add_trace(go.Scatter(x=cycle_sorted[:live_index],y=deg_cycle[:live_index],mode='markers',name='Live Data'))
    fig4.update_layout(title="Charging Cycles vs Degradation")
    st.plotly_chart(fig4,use_container_width=True)

    st.warning("Battery Inspection Recommended")

with col5:
    fig5 = go.Figure()
    fig5.add_trace(go.Scatter(x=eff_sorted_x,y=np.polyval(p5,eff_sorted_x),mode='lines',name='Digital Twin'))
    fig5.add_trace(go.Scatter(x=eff_sorted_x[:live_index],y=eff_sorted[:live_index],mode='markers',name='Live Data'))
    fig5.update_layout(title="Charging Duration vs Efficiency")
    st.plotly_chart(fig5,use_container_width=True)

    st.info("Optimize Charging Duration")

with col6:
    fig6 = go.Figure()
    fig6.add_trace(go.Scatter(x=ambient_sorted,y=np.polyval(p6,ambient_sorted),mode='lines',name='Digital Twin'))
    fig6.add_trace(go.Scatter(x=ambient_sorted[:live_index],y=battery_sorted[:live_index],mode='markers',name='Live Data'))
    fig6.update_layout(title="Ambient Temp vs Battery Temp")
    st.plotly_chart(fig6,use_container_width=True)

    st.warning("Ambient Cooling Suggested")