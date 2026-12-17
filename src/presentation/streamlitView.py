import pandas as pd
import streamlit as st

from src.application.MonitorServ import MonitorService


@st.cache_data(show_spinner=False)
def load_data(_version_token: int) -> list[dict[str, str]]:
    service = MonitorService()
    items = service.listOpportunities()
    return [item.to_dict() for item in items]


def render_dashboard() -> None:
    st.set_page_config(
        page_title="Public Monitor - Automation",
        layout="wide",
    )
    st.markdown(
        """
        <style>
            h1 { text-align: center; }
        </style>
        """,
        unsafe_allow_html=True,
    )
    st.title("Public Monitor - Automation")
    st.caption("Consulta de oportunidades, editais e datas de concursos! Estude muito. Boa sorte!")

    if "data_version" not in st.session_state:
        st.session_state.data_version = 0

    raw_items = load_data(st.session_state.data_version)
    df = pd.DataFrame(raw_items)

    # Filtros rápidos no topo
    col1, col2, col3 = st.columns(3)
    with col1:
        keyword = st.text_input("Palavra-chave", placeholder="Ex.: TI, saúde...")
    with col2:
        organs = sorted(df["organ"].dropna().unique().tolist()) if not df.empty else []
        selected_organ = st.selectbox("Órgão", options=["Todos"] + organs)
    with col3:
        date_filter = st.text_input("Data de inscrição", placeholder="Ex.: 2026 ou 20/12")

    # Aplica filtros usando o mesmo serviço da aplicação
    service = MonitorService()
    filtered_items = service.listOpportunities(
        keyword=keyword,
        organ="" if selected_organ == "Todos" else selected_organ,
        registration_date=date_filter,
    )
    filtered_df = pd.DataFrame([item.to_dict() for item in filtered_items])

    # Métricas simples
    m1, m2, m3 = st.columns(3)
    m1.metric("Total salvo", len(df))
    m2.metric("Exibidos no filtro", len(filtered_df))
    m3.metric("Órgãos encontrados", filtered_df["organ"].nunique() if not filtered_df.empty else 0)

    # Layout principal inspirado no seu rascunho: área principal + coluna de datas
    main_col, DatesCol = st.columns([2.2, 1])

    with main_col:
        st.subheader("Oportunidades")
        if filtered_df.empty:
            st.info("Nenhuma oportunidade encontrada")
        else:
            st.dataframe(
                filtered_df,
                use_container_width=True,
                hide_index=True,
                column_config={
                    "title": "Título / Concurso",
                    "organ": "Órgão",
                    "registration_date": "Data de Inscrição",
                    "url": st.column_config.LinkColumn(
                        "Link",
                        display_text="Clique aqui",
                    ),
                },
            )

    with DatesCol:
        st.subheader("Data dos Concursos")
        with st.container(height=520, border=True):
            if filtered_df.empty:
                st.write("Sem datas para exibir no momento.")
            else:
                for _, row in filtered_df.iterrows():
                    st.markdown(
                        f"**{row['registration_date']}** — {row['title']} *({row['organ']})*"
                    )