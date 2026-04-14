import streamlit as st
import numpy as np
import matplotlib.pyplot as plt
from pricer import black_scholes, delta, gamma, vega, theta, rho, implied_volatility

import matplotlib as mpl

COLOR_SPOT = "darkgray"
COLOR_STRIKE = "bisque"

mpl.rcParams['figure.facecolor'] = '#0E1117'
mpl.rcParams['axes.facecolor'] = '#0E1117'
mpl.rcParams['axes.edgecolor'] = 'white'
mpl.rcParams['axes.labelcolor'] = 'white'
mpl.rcParams['xtick.color'] = 'white'
mpl.rcParams['ytick.color'] = 'white'
mpl.rcParams['text.color'] = 'white'
mpl.rcParams['legend.facecolor'] = '#0E1117'
mpl.rcParams['legend.edgecolor'] = 'white'
mpl.rcParams['grid.color'] = '#2a2d35'

mpl.rcParams['axes.prop_cycle'] = mpl.cycler(color=[
    '#FF4B4B',
    '#F0A500',  
    '#09AB3B', 
    '#1C83E1', 
])

st.title("Option Pricer — Black-Scholes")

st.sidebar.header("Parameters")
S = st.sidebar.slider("Spot Price (S)", 50, 150, 100)
K = st.sidebar.slider("Strike (K)", 50, 150, 100)
T = st.sidebar.slider("Time to Maturity (T, years)", 0.1, 2.0, 1.0)
r = st.sidebar.slider("Risk-Free Rate (r)", 0.0, 0.1, 0.05)
sigma = st.sidebar.slider("Volatility (σ)", 0.01, 1.0, 0.2)
option_type = st.sidebar.radio("Type", ["call", "put"])

# greeks
price = black_scholes(S, K, T, r, sigma, option_type)
d = delta(S, K, T, r, sigma, option_type)
g = gamma(S, K, T, r, sigma)
v = vega(S, K, T, r, sigma)
t = theta(S, K, T, r, sigma, option_type)

# left panel
col1, col2, col3, col4, col5 = st.columns(5)
col1.metric("Price", f"{price:.4f}")
col2.metric("Delta", f"{d:.4f}")
col3.metric("Gamma", f"{g:.4f}")
col4.metric("Vega", f"{v:.4f}")
col5.metric("Theta", f"{t:.4f}")


st.subheader("Visualizations")

tab1, tab2, tab3 = st.tabs(["Payoff", "Price vs Spot", "Greeks vs Spot"])

# tab 1 — Payoff
with tab1:
    spots = np.linspace(50, 150, 200)
    if option_type == "call":
        payoff = np.maximum(spots - K, 0)
    else:
        payoff = np.maximum(K - spots, 0)
    
    fig, ax = plt.subplots()
    ax.plot(spots, payoff, label="Payoff at Maturity")
    ax.axvline(S, color=COLOR_SPOT, linestyle='--', label=f"Current Spot = {S}")
    ax.axvline(K, color=COLOR_STRIKE, linestyle='--', label=f"Strike = {K}")
    ax.set_xlabel("Spot Price")
    ax.set_ylabel("Payoff")
    ax.legend()
    ax.grid(True)
    st.pyplot(fig)

# tab 2 — Prix BS vs Spot
with tab2:
    prices = [black_scholes(s, K, T, r, sigma, option_type) for s in spots]
    
    fig, ax = plt.subplots()
    ax.plot(spots, prices, label="Price BS")
    ax.axvline(S, color=COLOR_SPOT, linestyle='--', label=f"Current Spot = {S}")
    ax.axvline(K, color=COLOR_STRIKE, linestyle='--', label=f"Strike = {K}")
    ax.set_xlabel("Spot Price")
    ax.set_ylabel("Option Price")
    ax.legend()
    ax.grid(True)
    st.pyplot(fig)

# tab 3 — Greeks vs Spot
with tab3:
    deltas = [delta(s, K, T, r, sigma, option_type) for s in spots]
    gammas = [gamma(s, K, T, r, sigma) for s in spots]
    
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(8, 6))
    ax1.plot(spots, deltas, color='#4FC3F7', label="Delta")
    ax1.axvline(S, color=COLOR_SPOT, linestyle='--')
    ax1.legend()
    ax1.grid(True)

    
    ax2.plot(spots, gammas, color='#FFB74D', label="Gamma")
    ax2.axvline(S, color=COLOR_SPOT, linestyle='--')
    ax2.legend()
    ax2.grid(True)
    
    st.pyplot(fig)

st.subheader("Implied Volatility")

market_price = st.number_input(
    "Observed Market Price",
    min_value=0.01,
    value=float(round(price, 2)),
    step=0.01
)

if st.button("Compute Implied Volatility"):
    try:
        iv = implied_volatility(S, K, T, r, market_price, option_type)
        st.success(f"Implied Volatility : {iv:.2%}")
    except ValueError:
        st.error("No convergence — check that the market price is coherent.")