# Option Pricer — Black-Scholes

An interactive web application for pricing European call and put options using the Black-Scholes model. This project is **educational** and was built as a hands-on implementation of the theoretical concepts covered in **Chapter 8 of *Paul Wilmott Introduces Quantitative Finance***.

## Preview

![Option Pricer](assets/screenshot.png)

## Features

- Black-Scholes pricing for European call and put options
- Greeks : Delta, Gamma, Vega, Theta, Rho
- Implied volatility solver via Newton-Raphson
- Interactive visualisations : payoff at maturity, option price vs spot, Greeks vs spot

## Run the app

```bash
pip install -r requirements.txt
streamlit run app.py
```

## Parameters

| Parameter | Description |
|---|---|
| S | Current spot price of the underlying |
| K | Strike price |
| T | Time to maturity (in years) |
| r | Risk-free interest rate |
| σ | Volatility of the underlying |

## References

Wilmott, P. (2007). *Paul Wilmott Introduces Quantitative Finance* (2nd ed.). Wiley. — Chapter 8: The Black-Scholes Formula and the Greeks.