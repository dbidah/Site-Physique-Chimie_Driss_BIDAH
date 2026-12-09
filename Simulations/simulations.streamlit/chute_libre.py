import streamlit as st
import numpy as np
import plotly.graph_objects as go
def afficher():
    st.title("🎯 Tir parabolique")
    # -----------------------
    # Paramètres
    # -----------------------
    col0, col1, col2, col3 = st.columns(4)
    with col0:
        planete = st.selectbox("🌍 Planète",["Terre", "Lune", "Mars", "Jupiter"])
    with col1:
        h0 = st.number_input("H₀ (m)",value=10.0,min_value=0.0)
    with col2:
        v0 = st.number_input("V₀ (m/s)",value=30.0,min_value=0.0)
    with col3:
        angle = st.number_input("Angle (°)",value=45.0,min_value=0.0,max_value=90.0)
    gravites = {"Terre": 9.81,"Lune": 1.62,"Mars": 3.71,"Jupiter": 24.79}
    g = gravites[planete]
    c1, c2, c3, c4 = st.columns(4)

    with c1:
        btn_lancer = st.button("🎯 Préparer l'animation")

    with c2:
        btn_traj = st.button("📍 Trajectoire (x,y,t)")

    with c3:
        btn_vitesse = st.button("📈 Vitesse v(t)")

    with c4:
        btn_accel = st.button("📉 Accélération a(t)")
    # -----------------------
    # Calculs
    # -----------------------
    theta = np.radians(angle)
    vx = v0 * np.cos(theta)
    vy = v0 * np.sin(theta)
    delta = vy**2 + 2 * g * h0
    t_max = (vy + np.sqrt(delta)) / g
    t = np.linspace(0, t_max, 400)
    x = vx * t
    y = h0 + vy * t - 0.5 * g * t**2
    vx_t = np.full_like(t, vx)
    vy_t = vy - g*t
    v_t = np.sqrt(vx_t**2 + vy_t**2)
    a_t = np.full_like(t, g)
    # -----------------------
    # Graphe interactif
    # -----------------------
    if btn_lancer:

        fig = go.Figure(

        data=[
            go.Scatter(
                x=[x[0]],
                y=[y[0]],
                mode="markers",
                marker=dict(
                    size=15,
                    color="red"
                ),
                name="Projectile"
            )
        ],

        frames=[
            go.Frame(
                data=[
                    go.Scatter(
                        x=[x[k]],
                        y=[y[k]],
                        mode="markers",
                        marker=dict(
                            size=15,
                            color="red"
                        )
                    )
                ],
                name=str(k)
            )
            for k in range(len(t))
        ]
    )

    # Trajectoire complète
        fig.add_trace(
        go.Scatter(
            x=x,
            y=y,
            mode="lines",
            line=dict(
                color="blue",
                width=3
            ),
            name="Trajectoire"
        )
    )

        fig.update_layout(

        title=f"Tir parabolique sur {planete}",

        xaxis_title="Distance x (m)",
        yaxis_title="Hauteur y (m)",

        height=600,

        updatemenus=[
            dict(
                type="buttons",
                showactive=False,
                buttons=[
                    dict(
                        label="▶ Lancer",
                        method="animate",
                        args=[
                            None,
                            {
                                "frame": {
                                    "duration": 20,
                                    "redraw": True
                                },
                                "fromcurrent": True,
                                "transition": {
                                    "duration": 0
                                }
                            }
                        ]
                    )
                ]
            )
        ]
    )

        st.plotly_chart(
        fig,
        use_container_width=True
    )
    if btn_traj:

        fig = go.Figure()

        fig.add_trace(
        go.Scatter(
            x=x,
            y=y,
            customdata=t,
            mode="lines",
            line=dict(color="blue", width=4),
            hovertemplate=
            "t = %{customdata:.2f} s<br>"
            "x = %{x:.2f} m<br>"
            "y = %{y:.2f} m"
            "<extra></extra>"))

        fig.update_layout(
        title="Trajectoire du projectile",
        xaxis_title="x (m)",
        yaxis_title="y (m)")
        st.plotly_chart(fig, use_container_width=True)
    
        st.info("Déplacez la souris sur la trajectoire pour lire t, x et y.")

    if btn_vitesse:

        fig_v = go.Figure()

        fig_v.add_trace(
        go.Scatter(
            x=t,
            y=v_t,
            mode="lines",
            line=dict(color="red", width=3)
        )
    )

        fig_v.update_layout(
        title="Vitesse v(t)",
        xaxis_title="Temps (s)",
        yaxis_title="Vitesse (m/s)"
    )

        st.plotly_chart(fig_v, use_container_width=True)

    if btn_accel:

        fig_a = go.Figure()

        fig_a.add_trace(
        go.Scatter(
            x=t,
            y=a_t,
            mode="lines",
            line=dict(color="green", width=3)
        )
    )

        fig_a.update_layout(
        title="Accélération a(t)",
        xaxis_title="Temps (s)",
        yaxis_title="Accélération (m/s²)"
    )

        st.plotly_chart(fig_a, use_container_width=True)
if __name__ == "__main__":
    afficher()
