# Retail Price Competition — Game-Theory Streamlit App

An interactive decision-support application illustrating a **simultaneous-move differentiated-Bertrand duopoly**. Two retailers choose prices for substitutable products. Each retailer's demand and profit depend on both prices.


## Application Preview

<p align="center">
  <img src="https://github.com/JaydipSen/Retail_Price_Competition_A_Game_Theory_Application/raw/main/images/1_figure.jpg"
       alt="Retail Price Competition: A Game-Theory Application"
       width="500">
</p>


## Files

- `app.py` — Streamlit application and model calculations.
- `requirements.txt` — Python dependencies.
- `README.md` — setup and usage instructions.
- `Retail_Price_Competition_App_Guide.docx` — comprehensive functional and mathematical guide.

## 1. Run locally

Python 3.9+ is recommended.

```bash
python -m venv .venv
# Windows:
.venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate

pip install -r requirements.txt
streamlit run app.py
```

Streamlit prints a local URL (usually `http://localhost:8501`) in the terminal.

## 2. Scenario

Retailers A and B sell differentiated but substitutable products. They select prices simultaneously. Demand is:

\[
q_A = \max(0, a_A-b_Ap_A+\gamma p_B), \quad
q_B = \max(0, a_B-b_Bp_B+\gamma p_A)
\]

Operating profit is:

\[
\pi_A=(p_A-c_A)q_A-F_A,\quad
\pi_B=(p_B-c_B)q_B-F_B
\]

The app discretises the price interval into candidate strategies and computes each player's payoff for every price pair.

## 3. App workflow

1. Set market potential, own-price sensitivity, cross-price substitution, marginal costs and fixed costs in the sidebar.
2. Set the candidate price interval and grid resolution.
3. Inspect the Nash-equilibrium result and best-response plot.
4. Explore each firm's payoff surface and payoff matrix.
5. Review equilibrium demand, revenue, costs, profit and quantity shares.
6. Use the cross-price sensitivity and cost-shock experiments.
7. Export the full strategy/payoff grid or equilibrium summary as CSV.

## 4. Nash equilibrium logic

For every rival price, the app identifies the own-price action that maximises a player's payoff. A grid cell is marked as a pure-strategy Nash equilibrium if both firms are simultaneously playing a best response. There may be zero, one, or multiple pure equilibria on a finite grid.

This is a **grid-based** equilibrium search. Increasing the number of candidate prices improves price resolution but increases computation. The app does not calculate mixed-strategy equilibria.


## 5. Visualisations

- Best-response functions and Nash-equilibrium marker.
- Three-dimensional profit surface for Retailer A.
- Three-dimensional profit surface for Retailer B.
- Colour-formatted payoff matrices for both firms.
- Grouped equilibrium revenue/cost/profit chart.
- Equilibrium quantity-share donut chart.
- Equilibrium price and profit sensitivity lines.
- Cost-shock re-equilibration result.


## Visualisation Preview

<p align="center">
  <img src="https://github.com/JaydipSen/Retail_Price_Competition_A_Game_Theory_Application/raw/main/images/2_figure.jpg"
       alt="Retail Price Competition: A Game-Theory Application"
       width="200">
</p>

<p align="center">
  <img src="https://github.com/JaydipSen/Retail_Price_Competition_A_Game_Theory_Application/raw/main/images/3_figure.jpg"
       alt="Retail Price Competition: A Game-Theory Application"
       width="200">
</p>

<p align="center">
  <img src="https://github.com/JaydipSen/Retail_Price_Competition_A_Game_Theory_Application/raw/main/images/3_figure.jpg"
       alt="Retail Price Competition: A Game-Theory Application"
       width="200">
</p>

<p align="center">
  <img src="https://github.com/JaydipSen/Retail_Price_Competition_A_Game_Theory_Application/raw/main/images/4_figure.jpg"
       alt="Retail Price Competition: A Game-Theory Application"
       width="200">
</p>

<p align="center">
  <img src="https://github.com/JaydipSen/Retail_Price_Competition_A_Game_Theory_Application/raw/main/images/5_figure.jpg"
       alt="Retail Price Competition: A Game-Theory Application"
       width="200">
</p>


## 6. Interpretation cautions

The model is intended for teaching, experimentation and preliminary managerial reasoning. It is not a calibrated demand model or a market forecast. Results depend on the selected parameters and candidate-price grid. The baseline assumes one period, simultaneous price choice, deterministic demand, complete information, no capacity constraints, no inventory effects, no taxes, no advertising and profit maximisation by each firm. Demand is truncated at zero.

A higher cross-price coefficient means stronger substitution: a competitor's higher price shifts more demand to the focal retailer. The model is most straightforward to interpret when the cross-price coefficient is smaller than each firm's own-price sensitivity.

## 7. Suggested classroom exercises

1. Increase `γ` while holding all other inputs constant. How do equilibrium prices and profits change?
2. Give Retailer A a lower marginal cost. Does its equilibrium price or quantity share change?
3. Increase Retailer A's fixed cost. Why might reported profit change even if its best-response price does not?
4. Increase the number of candidate prices. Does the equilibrium price move slightly as the grid becomes finer?
5. Create asymmetric market potentials and compare the resulting firms' positions.

## 8. Extending the project

Possible extensions include capacity-constrained demand, multiple periods, dynamic pricing, stochastic demand, product quality, advertising choices, asymmetric information, collusion-versus-competition comparisons, consumer surplus and mixed-strategy equilibrium computation.
