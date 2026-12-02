import streamlit as st
import plotly.graph_objects as go


def render_kpi_donut(
    titulo_grafica: str,
    descripcion: str,
    label_positivo: str,
    valor_positivo: int,
    label_negativo: str,
    valor_negativo: int,
):
    """
    Renderiza un gráfico de dona (Plotly) junto con dos tarjetas KPI en Streamlit,
    manteniendo el verde para la connotación positiva y el rojo/fucsia para la negativa.
    """
    total = valor_positivo + valor_negativo
    pct_pos = (valor_positivo / total * 100) if total > 0 else 0.0
    pct_neg = (valor_negativo / total * 100) if total > 0 else 0.0

    # Colores fijos por semántica
    COLOR_POS = "#00C896"  # Verde esmeralda
    COLOR_NEG = "#FF2A85"  # Rojo / Fucsia intenso

    if descripcion:
        st.caption(descripcion)

    col1, col2 = st.columns([1.2, 1])

    with col1:
        st.markdown(f"**{titulo_grafica}**")
        fig = go.Figure(
            data=[
                go.Pie(
                    labels=[label_positivo, label_negativo],
                    values=[valor_positivo, valor_negativo],
                    hole=0.45,
                    marker=dict(colors=[COLOR_POS, COLOR_NEG]),
                    textinfo="percent",
                    textfont=dict(color="white", size=14),
                    sort=False,  # Evita que Plotly reordene los colores según el valor mayor
                )
            ]
        )
        fig.update_layout(
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            margin=dict(t=20, b=20, l=10, r=10),
            legend=dict(
                font=dict(color="white", size=12),
                orientation="v",
                yanchor="middle",
                y=0.5,
                xanchor="left",
                x=1.02,
            ),
            height=320,
        )
        st.plotly_chart(fig, use_container_width=True)

    with col2:
        st.markdown("<br>", unsafe_allow_html=True)

        # Cajón 1: Connotación Positiva (Verde)
        st.markdown(
            f"""
            <div style="
                background-color: #1A2234;
                border-left: 4px solid {COLOR_POS};
                border-radius: 10px;
                padding: 18px 22px;
                margin-bottom: 16px;
                border-top: 1px solid #2A354D;
                border-right: 1px solid #2A354D;
                border-bottom: 1px solid #2A354D;
            ">
                <div style="color: #CBD5E1; font-size: 14px; margin-bottom: 6px;">{label_positivo}</div>
                <div style="color: #94A3B8; font-size: 32px; font-weight: 700; line-height: 1.1; margin-bottom: 10px;">
                    {valor_positivo:,}
                </div>
                <span style="
                    background-color: rgba(0, 200, 150, 0.15);
                    color: {COLOR_POS};
                    border: 1px solid {COLOR_POS};
                    border-radius: 20px;
                    padding: 3px 14px;
                    font-size: 14px;
                    font-weight: 600;
                ">
                    {pct_pos:.1f}%
                </span>
            </div>
            """,
            unsafe_allow_html=True,
        )

        # Cajón 2: Connotación Negativa (Rojo)
        st.markdown(
            f"""
            <div style="
                background-color: #1A2234;
                border-left: 4px solid {COLOR_NEG};
                border-radius: 10px;
                padding: 18px 22px;
                border-top: 1px solid #2A354D;
                border-right: 1px solid #2A354D;
                border-bottom: 1px solid #2A354D;
            ">
                <div style="color: #CBD5E1; font-size: 14px; margin-bottom: 6px;">{label_negativo}</div>
                <div style="color: #E2E8F0; font-size: 32px; font-weight: 700; line-height: 1.1; margin-bottom: 10px;">
                    {valor_negativo:,}
                </div>
                <span style="
                    background-color: rgba(255, 42, 133, 0.15);
                    color: {COLOR_NEG};
                    border: 1px solid {COLOR_NEG};
                    border-radius: 20px;
                    padding: 3px 14px;
                    font-size: 14px;
                    font-weight: 600;
                ">
                    {pct_neg:.1f}%
                </span>
            </div>
            """,
            unsafe_allow_html=True,
        )


# ==============================================================================
# Ejemplo de implementación para las 3 gráficas de auditoría
# ==============================================================================
if __name__ == "__main__":
    st.set_page_config(layout="wide", page_title="Auditoría de Visitas")

    # Gráfica 1: Entrega de Material Promocional
    render_kpi_donut(
        titulo_grafica="Visitas Únicas con Entrega de Material Promocional",
        descripcion="Proporción de visitas únicas que recibieron al menos un elemento o ayuda promocional.",
        label_positivo="Con Elemento Promocional",
        valor_positivo=0,
        label_negativo="Sin Elemento Promocional",
        valor_negativo=6071,
    )

    st.divider()

    # Gráfica 2: Ejemplo Muestra Médica (reemplazar con tus variables reales)
    render_kpi_donut(
        titulo_grafica="Visitas Únicas con Entrega de Muestra Médica",
        descripcion="Proporción de visitas únicas con entrega efectiva de muestra médica.",
        label_positivo="Con Muestra Médica",
        valor_positivo=1250,
        label_negativo="Sin Muestra Médica",
        valor_negativo=4821,
    )

    st.divider()

    # Gráfica 3: Ejemplo Cierre de Ciclo / Objetivo (reemplazar con tus variables reales)
    render_kpi_donut(
        titulo_grafica="Visitas Únicas con Objetivo Cumplido",
        descripcion="Proporción de visitas únicas que cumplieron con el criterio de calidad.",
        label_positivo="Con Objetivo Cumplido",
        valor_positivo=4100,
        label_negativo="Sin Objetivo Cumplido",
        valor_negativo=1971,
    )
