"""
Retail Price Competition: A Practical Game-Theory Simulator
Run with: streamlit run app.py
"""
import numpy as np
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st

st.set_page_config(page_title="Retail Price Competition Game", page_icon="📊", layout="wide")

st.title("📊 Retail Price Competition: A Game-Theory Simulator")
st.caption("A practical differentiated-Bertrand duopoly model: two competing retailers choose prices simultaneously.")

with st.sidebar:
    st.header("Market assumptions")
    st.markdown("Adjust the market and cost assumptions. The model recalculates payoffs, equilibrium and visualisations.")
    a1 = st.number_input("Retailer A market potential (a₁)", 20.0, 500.0, 150.0, 5.0)
    a2 = st.number_input("Retailer B market potential (a₂)", 20.0, 500.0, 145.0, 5.0)
    b1 = st.number_input("Own-price sensitivity (b₁)", 0.5, 20.0, 5.0, 0.5)
    b2 = st.number_input("Own-price sensitivity (b₂)", 0.5, 20.0, 5.0, 0.5)
    gamma = st.slider("Cross-price substitution (γ)", 0.0, 4.0, 1.5, 0.1,
                      help="Higher γ means customers are more likely to switch to the rival when its price rises.")
    c1 = st.number_input("Retailer A unit cost", 0.0, 100.0, 10.0, 1.0)
    c2 = st.number_input("Retailer B unit cost", 0.0, 100.0, 12.0, 1.0)
    fixed1 = st.number_input("Retailer A fixed operating cost", 0.0, 10000.0, 100.0, 10.0)
    fixed2 = st.number_input("Retailer B fixed operating cost", 0.0, 10000.0, 100.0, 10.0)
    st.divider()
    st.subheader("Strategy space")
    pmin = st.number_input("Minimum candidate price", 1.0, 100.0, 10.0, 1.0)
    pmax = st.number_input("Maximum candidate price", min_value=float(pmin + 1), max_value=300.0, value=40.0, step=1.0)
    n_prices = st.slider("Number of candidate prices", 11, 81, 31, 2)
    show_grid = st.checkbox("Show payoff matrix", True)

if gamma >= min(b1, b2):
    st.warning("For a well-behaved differentiated-demand model, keep γ below both own-price sensitivities. Results are still computed, but demand interactions may be unusually strong.")

prices = np.linspace(pmin, pmax, n_prices)
P1, P2 = np.meshgrid(prices, prices, indexing="ij")

def demand_a(p1, p2):
    return np.maximum(0.0, a1 - b1*p1 + gamma*p2)

def demand_b(p1, p2):
    return np.maximum(0.0, a2 - b2*p2 + gamma*p1)

Q1 = demand_a(P1, P2)
Q2 = demand_b(P1, P2)
U1 = (P1-c1)*Q1 - fixed1
U2 = (P2-c2)*Q2 - fixed2

# A pure-strategy Nash equilibrium is a cell where each player's action is a best response.
br1_idx = np.argmax(U1, axis=0)  # best A price for each B price
br2_idx = np.argmax(U2, axis=1)  # best B price for each A price
equilibria = []
for i in range(n_prices):
    for j in range(n_prices):
        if br1_idx[j] == i and br2_idx[i] == j:
            equilibria.append((i, j))

def best_response_a(p2):
    # For each rival price, choose the candidate price that maximises A's profit.
    profits = (prices-c1) * np.maximum(0, a1-b1*prices+gamma*p2) - fixed1
    return prices[int(np.argmax(profits))]

def best_response_b(p1):
    profits = (prices-c2) * np.maximum(0, a2-b2*prices+gamma*p1) - fixed2
    return prices[int(np.argmax(profits))]

st.markdown("""
**Business question:** If two retailers sell substitutable products, what prices should they set when each retailer's
profit depends on its own price and the rival's price? Each retailer acts in its own interest, anticipating the rival's
chosen price. The simulator uses a simultaneous-move game and searches a finite set of candidate prices.
""")

# KPI row
if equilibria:
    i0, j0 = equilibria[0]
    eq_p1, eq_p2 = prices[i0], prices[j0]
    eq_q1, eq_q2 = float(Q1[i0,j0]), float(Q2[i0,j0])
    eq_u1, eq_u2 = float(U1[i0,j0]), float(U2[i0,j0])
    eq_label = f"${eq_p1:.2f} / ${eq_p2:.2f}"
else:
    eq_p1 = eq_p2 = eq_q1 = eq_q2 = eq_u1 = eq_u2 = np.nan
    eq_label = "No pure equilibrium on grid"

k1,k2,k3,k4 = st.columns(4)
k1.metric("Pure-strategy Nash equilibrium", eq_label)
k2.metric("Retailer A equilibrium profit", f"${eq_u1:,.2f}" if np.isfinite(eq_u1) else "—")
k3.metric("Retailer B equilibrium profit", f"${eq_u2:,.2f}" if np.isfinite(eq_u2) else "—")
k4.metric("Combined equilibrium demand", f"{eq_q1+eq_q2:,.1f}" if np.isfinite(eq_q1) else "—")

tab1, tab2, tab3, tab4, tab5 = st.tabs([
    "Equilibrium & strategy", "Payoffs", "Market outcomes", "Sensitivity", "Data & interpretation"
])

with tab1:
    st.subheader("Best-response functions")
    p2_line = np.linspace(pmin, pmax, 100)
    br_a = [best_response_a(x) for x in p2_line]
    p1_line = np.linspace(pmin, pmax, 100)
    br_b = [best_response_b(x) for x in p1_line]
    fig = go.Figure()
    fig.add_trace(go.Scatter(x=p2_line, y=br_a, mode="lines", name="A best response",
                             line=dict(width=3)))
    fig.add_trace(go.Scatter(x=br_b, y=p1_line, mode="lines", name="B best response",
                             line=dict(width=3)))
    if equilibria:
        fig.add_trace(go.Scatter(x=[eq_p2], y=[eq_p1], mode="markers", name="Nash equilibrium",
                                 marker=dict(size=13, symbol="star")))
    fig.update_layout(xaxis_title="Retailer B price ($)", yaxis_title="Retailer A price ($)",
                      title="Best-response intersection (grid-based)", height=520)
    st.plotly_chart(fig, use_container_width=True)
    st.caption("The horizontal axis is B's price and the vertical axis is A's price. The equilibrium is where both best-response conditions hold.")
    if equilibria:
        st.success(f"Found {len(equilibria)} pure-strategy Nash equilibrium/equilibria on the candidate-price grid.")
        eq_df = pd.DataFrame([{
            "Retailer A price": prices[i], "Retailer B price": prices[j],
            "A quantity": Q1[i,j], "B quantity": Q2[i,j],
            "A profit": U1[i,j], "B profit": U2[i,j],
            "Total profit": U1[i,j]+U2[i,j]
        } for i,j in equilibria])
        st.dataframe(eq_df.style.format("{:.2f}"), use_container_width=True)
    else:
        st.info("No cell satisfies both best-response conditions. Try a finer grid or different market assumptions. A mixed-strategy equilibrium is not calculated by this version.")

with tab2:
    st.subheader("Profit payoff surfaces")
    cA, cB = st.columns(2)
    with cA:
        figA = go.Figure(data=[go.Surface(x=prices, y=prices, z=U1.T, colorscale="Blues", colorbar_title="Profit")])
        figA.update_layout(title="Retailer A profit", scene=dict(xaxis_title="A price", yaxis_title="B price", zaxis_title="A profit"), height=500)
        st.plotly_chart(figA, use_container_width=True)
    with cB:
        figB = go.Figure(data=[go.Surface(x=prices, y=prices, z=U2.T, colorscale="Oranges", colorbar_title="Profit")])
        figB.update_layout(title="Retailer B profit", scene=dict(xaxis_title="A price", yaxis_title="B price", zaxis_title="B profit"), height=500)
        st.plotly_chart(figB, use_container_width=True)
    if show_grid:
        st.markdown("**Retailer A payoff matrix** (rows = A price; columns = B price)")
        payoff_a = pd.DataFrame(U1, index=np.round(prices,2), columns=np.round(prices,2))
        payoff_a.index.name = "A \\ B"
        st.dataframe(payoff_a.style.format("${:,.0f}").background_gradient(cmap="Blues"), use_container_width=True)
        st.markdown("**Retailer B payoff matrix** (same row/column convention)")
        payoff_b = pd.DataFrame(U2, index=np.round(prices,2), columns=np.round(prices,2))
        payoff_b.index.name = "A \\ B"
        st.dataframe(payoff_b.style.format("${:,.0f}").background_gradient(cmap="Oranges"), use_container_width=True)

with tab3:
    st.subheader("Demand, revenue and profit at the equilibrium")
    if equilibria:
        rows = []
        for i,j in equilibria:
            q1,q2 = float(Q1[i,j]), float(Q2[i,j])
            r1,r2 = prices[i]*q1, prices[j]*q2
            rows += [{"Retailer":"A","Price":prices[i],"Quantity":q1,"Revenue":r1,"Variable cost":c1*q1,"Fixed cost":fixed1,"Profit":U1[i,j]},
                     {"Retailer":"B","Price":prices[j],"Quantity":q2,"Revenue":r2,"Variable cost":c2*q2,"Fixed cost":fixed2,"Profit":U2[i,j]}]
        result = pd.DataFrame(rows)
        st.dataframe(result.style.format({"Price":"${:,.2f}","Quantity":"{:,.2f}","Revenue":"${:,.2f}","Variable cost":"${:,.2f}","Fixed cost":"${:,.2f}","Profit":"${:,.2f}"}), use_container_width=True)
        fig = px.bar(result, x="Retailer", y=["Revenue","Variable cost","Fixed cost","Profit"], barmode="group",
                     title="Equilibrium financial performance")
        st.plotly_chart(fig, use_container_width=True)
        share_a = eq_q1/(eq_q1+eq_q2) if eq_q1+eq_q2 else 0
        fig2 = go.Figure(data=[go.Pie(labels=["Retailer A","Retailer B"], values=[eq_q1,eq_q2], hole=.45)])
        fig2.update_layout(title=f"Equilibrium quantity share — A: {share_a:.1%}, B: {1-share_a:.1%}")
        st.plotly_chart(fig2, use_container_width=True)
    else:
        st.info("Market outcome charts require a pure-strategy equilibrium on the current grid.")

with tab4:
    st.subheader("Sensitivity to cross-price substitution")
    gammas = np.linspace(0, min(3.9, max(0.1, min(b1,b2)-0.1)), 25)
    sens = []
    for g in gammas:
        q1g = np.maximum(0, a1-b1*P1+g*P2)
        q2g = np.maximum(0, a2-b2*P2+g*P1)
        u1g = (P1-c1)*q1g-fixed1
        u2g = (P2-c2)*q2g-fixed2
        b1g = np.argmax(u1g,axis=0)
        b2g = np.argmax(u2g,axis=1)
        found = [(i,j) for i in range(n_prices) for j in range(n_prices) if b1g[j]==i and b2g[i]==j]
        if found:
            i,j=found[0]
            sens.append({"Cross-price coefficient":g,"A equilibrium price":prices[i],"B equilibrium price":prices[j],
                         "A profit":u1g[i,j],"B profit":u2g[i,j]})
    if sens:
        sdf = pd.DataFrame(sens)
        fig = px.line(sdf, x="Cross-price coefficient", y=["A equilibrium price","B equilibrium price"],
                      markers=True, title="Equilibrium prices as product substitution changes")
        st.plotly_chart(fig, use_container_width=True)
        figp = px.line(sdf, x="Cross-price coefficient", y=["A profit","B profit"],
                       markers=True, title="Equilibrium profits as product substitution changes")
        st.plotly_chart(figp, use_container_width=True)
        st.dataframe(sdf.style.format("{:.2f}"), use_container_width=True)
    else:
        st.info("No pure equilibria were found across the sensitivity range.")
    st.subheader("Cost shock experiment")
    shock = st.slider("Increase Retailer A's unit cost by", 0.0, 30.0, 5.0, 1.0)
    shocked = (prices[:,None]-(c1+shock))*np.maximum(0,a1-b1*P1+gamma*P2)-fixed1
    br1s=np.argmax(shocked,axis=0)
    br2s=np.argmax(U2,axis=1)
    shock_eq=[(i,j) for i in range(n_prices) for j in range(n_prices) if br1s[j]==i and br2s[i]==j]
    if shock_eq:
        i,j=shock_eq[0]
        st.metric("New equilibrium after A cost shock", f"A ${prices[i]:.2f} | B ${prices[j]:.2f}")
        st.write(f"New profits: A ${shocked[i,j]:,.2f}; B ${U2[i,j]:,.2f}.")
    else:
        st.write("No pure-strategy equilibrium on the grid after this cost shock.")

with tab5:
    st.subheader("Model data and interpretation")
    st.markdown("""
    **Demand specification**

    - Retailer A: \(q_A = \\max(0, a_A - b_A p_A + \\gamma p_B)\)
    - Retailer B: \(q_B = \\max(0, a_B - b_B p_B + \\gamma p_A)\)

    **Profit functions**

    - \(\\pi_A = (p_A-c_A)q_A-F_A\)
    - \(\\pi_B = (p_B-c_B)q_B-F_B\)

    A pure-strategy Nash equilibrium is a pair of prices where neither retailer can improve its profit by changing its own price alone, holding the rival's price fixed. The simulator checks this condition over the discrete candidate-price grid.

    **Important modelling assumptions:** one selling period; simultaneous price choice; deterministic demand; known parameters; no capacity constraints, inventory shortages, taxes, advertising, or strategic collusion; each firm maximises its own operating profit. Demand is truncated at zero. Fixed costs affect reported profit but not the best-response price when they are constant.
    """)
    data = pd.DataFrame({
        "A price": P1.ravel(), "B price": P2.ravel(),
        "A quantity": Q1.ravel(), "B quantity": Q2.ravel(),
        "A profit": U1.ravel(), "B profit": U2.ravel()
    })
    st.download_button("Download full strategy/payoff dataset (CSV)", data.to_csv(index=False).encode("utf-8"),
                       file_name="retail_price_game_payoffs.csv", mime="text/csv")
    st.download_button("Download equilibrium summary (CSV)",
                       (pd.DataFrame([{"A price":prices[i],"B price":prices[j],"A profit":U1[i,j],"B profit":U2[i,j]} for i,j in equilibria]).to_csv(index=False) if equilibria else "No pure equilibrium found").encode("utf-8"),
                       file_name="equilibrium_summary.csv", mime="text/csv")

st.divider()
st.caption("Educational decision-support model. Outputs are conditional on the assumptions and parameter values entered; they are not market forecasts.")
