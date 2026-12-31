import os
import pandas as pd
import streamlit as st

st.set_page_config(
    page_title="Reservas Fin de Año 2026/2027 - Hotel Margarita Village",
    page_icon="🥂",
    layout="wide",
)

DATA_FILE = "reservas_fin_de_ano.csv"


def get_initial_data() -> pd.DataFrame:
    rows = [
        # --- 1. ÁREA VIP (CONSUMO DE LICOR OBLIGATORIO) ---
        {"Mesa": "1", "Área": "VIP", "Habitaciones / Reserva": "Hab. 104 (3) + 105 (3)", "Capacidad": 8, "Ocupados": 6, "Servicio de Licor": "Santa Teresa Linaje (1), Buchanan's (1)", "Comanda": "54499", "Observaciones": "-"},
        {"Mesa": "2", "Área": "VIP", "Habitaciones / Reserva": "Pendiente", "Capacidad": 8, "Ocupados": 0, "Servicio de Licor": "-", "Comanda": "Pendiente", "Observaciones": "Por asignar"},
        {"Mesa": "3", "Área": "VIP", "Habitaciones / Reserva": "Hab. 501 (2) + 502 (2)", "Capacidad": 8, "Ocupados": 4, "Servicio de Licor": "Buchanan's 12 años (1)", "Comanda": "54484", "Observaciones": "-"},
        {"Mesa": "4", "Área": "VIP", "Habitaciones / Reserva": "Sr. José Millán", "Capacidad": 8, "Ocupados": 8, "Servicio de Licor": "Buchanan's 12 años (1)", "Comanda": "55503", "Observaciones": "Mesa completa"},
        {"Mesa": "5", "Área": "VIP", "Habitaciones / Reserva": "Hab. 214 (3), 402 (3)", "Capacidad": 8, "Ocupados": 6, "Servicio de Licor": "Buchanan's (1), Cacique 500 (1), JP Chenet (1)", "Comanda": "55482 / 54496", "Observaciones": "-"},
        {"Mesa": "6", "Área": "VIP", "Habitaciones / Reserva": "Hab. 1414 (3) + 1415 (3)", "Capacidad": 8, "Ocupados": 6, "Servicio de Licor": "Moët & Chandon (1)", "Comanda": "54480", "Observaciones": "-"},
        {"Mesa": "7", "Área": "VIP", "Habitaciones / Reserva": "Hab. 208 (2) + 204 (4)", "Capacidad": 8, "Ocupados": 6, "Servicio de Licor": "Buchanan's 12 años (1)", "Comanda": "54495", "Observaciones": "Compartido"},
        {"Mesa": "8", "Área": "VIP", "Habitaciones / Reserva": "Hab. 405 (2) + 406 (4)", "Capacidad": 8, "Ocupados": 6, "Servicio de Licor": "Buchanan's 12 años (1)", "Comanda": "54498", "Observaciones": "Grupo familiar"},
        {"Mesa": "9", "Área": "VIP", "Habitaciones / Reserva": "Hab. 103 (2) + 106 (3)", "Capacidad": 8, "Ocupados": 5, "Servicio de Licor": "Buchanan's 12 años (1)", "Comanda": "54493", "Observaciones": "-"},
        {"Mesa": "10", "Área": "VIP", "Habitaciones / Reserva": "Hab. 1505, 1502, 1501", "Capacidad": 8, "Ocupados": 6, "Servicio de Licor": "Old Parr (1)", "Comanda": "54490", "Observaciones": "-"},
        {"Mesa": "11", "Área": "VIP", "Habitaciones / Reserva": "Hab. 107 (2), 1310 (2) + 1311 (2)", "Capacidad": 8, "Ocupados": 6, "Servicio de Licor": "Buchanan's (1), Linaje (1), Sangria (1), JP Chenet (1)", "Comanda": "54481 / 54492", "Observaciones": "Módulo 13"},
        {"Mesa": "12", "Área": "VIP", "Habitaciones / Reserva": "Hab. 1411 (2) + 1413 (3)", "Capacidad": 8, "Ocupados": 5, "Servicio de Licor": "Buchanan's 12 años (1)", "Comanda": "54485", "Observaciones": "Grupo familiar"},
        {"Mesa": "13", "Área": "VIP", "Habitaciones / Reserva": "Hab. 506 (2)+503 (2), 1506 (3)", "Capacidad": 8, "Ocupados": 7, "Servicio de Licor": "Buchanan's (1), Linaje (1), JP Chenet (1)", "Comanda": "54486 / 54497", "Observaciones": "-"},
        {"Mesa": "14-15", "Área": "VIP", "Habitaciones / Reserva": "Hab. 605, 604, 610, 603, 609, 516 (17 pax)", "Capacidad": 16, "Ocupados": 17, "Servicio de Licor": "Buchanan's (1) (+2.º serv. pend.)", "Comanda": "66562", "Observaciones": "+1 silla extra"},
        {"Mesa": "16", "Área": "VIP", "Habitaciones / Reserva": "Hab. 801 (3) + 804 (4)", "Capacidad": 8, "Ocupados": 7, "Servicio de Licor": "Buchanan's 12 años (1)", "Comanda": "54491", "Observaciones": "+1 silla bebé"},
        {"Mesa": "18", "Área": "VIP", "Habitaciones / Reserva": "Hab. 112 (3)+215 (2), 114 (2)", "Capacidad": 8, "Ocupados": 7, "Servicio de Licor": "Linaje (1), JP Chenet (1), Cacique 500 (1), JP Chenet (1)", "Comanda": "Pend. / 54494", "Observaciones": "Hab. 112/215 pend."},
        {"Mesa": "19", "Área": "VIP", "Habitaciones / Reserva": "Hab. 311 (2), 415 (2), 709+712 (4)", "Capacidad": 8, "Ocupados": 8, "Servicio de Licor": "Buchanan's (2)", "Comanda": "54489 / 54500", "Observaciones": "Mesa completa"},

        # --- 2. ÁREA NO VIP (MESAS ESTÁNDAR) ---
        {"Mesa": "17", "Área": "No VIP", "Habitaciones / Reserva": "713, 716, 715 (7 pax)", "Capacidad": 8, "Ocupados": 7, "Servicio de Licor": "-", "Comanda": "-", "Observaciones": "-"},
        {"Mesa": "20", "Área": "No VIP", "Habitaciones / Reserva": "205, 206, 504 (8 pax)", "Capacidad": 8, "Ocupados": 8, "Servicio de Licor": "-", "Comanda": "-", "Observaciones": "Hab. 504: Sin cochino, mariscos, licores"},
        {"Mesa": "21", "Área": "No VIP", "Habitaciones / Reserva": "207, 708, 1416 (8 pax)", "Capacidad": 8, "Ocupados": 8, "Servicio de Licor": "-", "Comanda": "-", "Observaciones": "-"},
        {"Mesa": "22", "Área": "No VIP", "Habitaciones / Reserva": "113, 108, 809 (8 pax)", "Capacidad": 8, "Ocupados": 8, "Servicio de Licor": "-", "Comanda": "-", "Observaciones": "-"},
        {"Mesa": "23", "Área": "No VIP", "Habitaciones / Reserva": "Sr. Gonzalo (8 pax)", "Capacidad": 8, "Ocupados": 8, "Servicio de Licor": "-", "Comanda": "-", "Observaciones": "Corporativo lleno"},
        {"Mesa": "24", "Área": "No VIP", "Habitaciones / Reserva": "110, 814, 711 (8 pax)", "Capacidad": 8, "Ocupados": 8, "Servicio de Licor": "-", "Comanda": "-", "Observaciones": "Crisbit (814): Alérgica mariscos"},
        {"Mesa": "25", "Área": "No VIP", "Habitaciones / Reserva": "309, 102 (7 pax)", "Capacidad": 8, "Ocupados": 7, "Servicio de Licor": "-", "Comanda": "-", "Observaciones": "-"},
        {"Mesa": "26", "Área": "No VIP", "Habitaciones / Reserva": "702, 703 (6 pax)", "Capacidad": 8, "Ocupados": 6, "Servicio de Licor": "-", "Comanda": "-", "Observaciones": "-"},
        {"Mesa": "27", "Área": "No VIP", "Habitaciones / Reserva": "109, 304, 305 (7 pax)", "Capacidad": 8, "Ocupados": 7, "Servicio de Licor": "-", "Comanda": "-", "Observaciones": "-"},
        {"Mesa": "28", "Área": "No VIP", "Habitaciones / Reserva": "1412, 1509, 1315, 1314 (8 pax)", "Capacidad": 8, "Ocupados": 8, "Servicio de Licor": "-", "Comanda": "-", "Observaciones": "-"},
        {"Mesa": "29", "Área": "No VIP", "Habitaciones / Reserva": "201, 807, 916 (8 pax)", "Capacidad": 8, "Ocupados": 8, "Servicio de Licor": "Sangría (1)", "Comanda": "66561", "Observaciones": "-"},
        {"Mesa": "30", "Área": "No VIP", "Habitaciones / Reserva": "310, 1405 (6 pax)", "Capacidad": 8, "Ocupados": 6, "Servicio de Licor": "-", "Comanda": "-", "Observaciones": "-"},
        {"Mesa": "31", "Área": "No VIP", "Habitaciones / Reserva": "Sr. Enrique Lugo (8 pax)", "Capacidad": 8, "Ocupados": 8, "Servicio de Licor": "-", "Comanda": "-", "Observaciones": "Corporativo lleno"},
        {"Mesa": "32", "Área": "No VIP", "Habitaciones / Reserva": "805, 806 (5 pax)", "Capacidad": 8, "Ocupados": 5, "Servicio de Licor": "Old Parr (1), Sangría (1)", "Comanda": "66559", "Observaciones": "Grupo familiar"},
        {"Mesa": "33", "Área": "No VIP", "Habitaciones / Reserva": "1401, 1402, 1403, 1404 (8 pax)", "Capacidad": 8, "Ocupados": 8, "Servicio de Licor": "-", "Comanda": "-", "Observaciones": "Grupo familiar"},
        {"Mesa": "34", "Área": "No VIP", "Habitaciones / Reserva": "403, 1515 (5 pax)", "Capacidad": 8, "Ocupados": 5, "Servicio de Licor": "-", "Comanda": "-", "Observaciones": "-"},
        {"Mesa": "35", "Área": "No VIP", "Habitaciones / Reserva": "909, 1312 (5 pax)", "Capacidad": 8, "Ocupados": 5, "Servicio de Licor": "-", "Comanda": "-", "Observaciones": "-"},
        {"Mesa": "40", "Área": "No VIP", "Habitaciones / Reserva": "Hab. 115 (3 pax)", "Capacidad": 8, "Ocupados": 3, "Servicio de Licor": "-", "Comanda": "-", "Observaciones": "-"},
        {"Mesa": "47", "Área": "No VIP", "Habitaciones / Reserva": "Hab. 1512, 1513 (4 pax)", "Capacidad": 8, "Ocupados": 4, "Servicio de Licor": "-", "Comanda": "-", "Observaciones": "Adán Molina (1513): Int. lactosa / sin colorantes"},
    ]

    # --- 3. MESAS DISPONIBLES (26 mesas: 36-39, 41-46, 48-63) ---
    mesas_libres = list(range(36, 40)) + list(range(41, 47)) + list(range(48, 64))
    for m in mesas_libres:
        rows.append({
            "Mesa": str(m),
            "Área": "Libre",
            "Habitaciones / Reserva": "-",
            "Capacidad": 8,
            "Ocupados": 0,
            "Servicio de Licor": "-",
            "Comanda": "-",
            "Observaciones": "Disponible",
        })

    df = pd.DataFrame(rows)
    # Ordenar por número de mesa
    df["_sort"] = df["Mesa"].apply(lambda x: int(x.split("-")[0]))
    df = df.sort_values("_sort").drop(columns=["_sort"]).reset_index(drop=True)
    return df


def load_data() -> pd.DataFrame:
    if os.path.exists(DATA_FILE):
        return pd.read_csv(DATA_FILE, dtype={"Mesa": str, "Comanda": str})
    df = get_initial_data()
    df.to_csv(DATA_FILE, index=False)
    return df


def save_data(df: pd.DataFrame):
    df.to_csv(DATA_FILE, index=False)


# --- ENCABEZADO ---
st.title("🥂 Hotel Margarita Village • Guest Service")
st.subheader("Control de Reservas – Fiesta de Fin de Año 2026 / 2027")

if st.button("🔄 Actualizar datos en vivo"):
    st.rerun()

df = load_data()
df["Disponibles"] = (df["Capacidad"] - df["Ocupados"]).clip(lower=0)

# --- MÉTRICAS EN TIEMPO REAL ---
total_puestos = int(df["Capacidad"].sum())
puestos_ocupados = int(df["Ocupados"].sum())
ocup_vip = int(df.loc[df["Área"] == "VIP", "Ocupados"].sum())
ocup_novip = int(df.loc[df["Área"] == "No VIP", "Ocupados"].sum())
puestos_disp = int(df["Disponibles"].sum())
mesas_libres_count = int((df["Ocupados"] == 0).sum())
comandas_pend = int(df["Comanda"].str.contains("Pend", case=False, na=False).sum())

c1, c2, c3, c4, c5 = st.columns(5)
c1.metric("Total Puestos", total_puestos)
c2.metric("Puestos Ocupados", puestos_ocupados, f"{ocup_vip} VIP / {ocup_novip} No VIP", delta_color="off")
c3.metric("Puestos Disponibles", puestos_disp)
c4.metric("Mesas Libres (0 pax)", f"{mesas_libres_count} mesas")
c5.metric("Comandas Pendientes", f"{comandas_pend}")

st.divider()

# --- FILTROS Y BÚSQUEDA ---
f1, f2 = st.columns([1, 2])
area_filter = f1.multiselect(
    "Filtrar por Área",
    options=["VIP", "No VIP", "Libre"],
    default=["VIP", "No VIP", "Libre"],
)
search = f2.text_input("Buscar (mesa, habitación, nombre, comanda u observación)", "")

filtered = df[df["Área"].isin(area_filter)].copy()
if search:
    mask = filtered.astype(str).apply(lambda col: col.str.contains(search, case=False, na=False)).any(axis=1)
    filtered = filtered[mask]

# --- PESTAÑAS ---
tab_tabla, tab_editar, tab_alertas = st.tabs(["📋 Vista General", "✏️ Modificar Mesa", "🍾 Alertas y Licor"])

with tab_tabla:
    st.dataframe(
        filtered[["Mesa", "Área", "Habitaciones / Reserva", "Ocupados", "Capacidad", "Disponibles", "Servicio de Licor", "Comanda", "Observaciones"]],
        use_container_width=True,
        hide_index=True,
        height=600,
    )
    csv_bytes = df.drop(columns=["Disponibles"]).to_csv(index=False).encode("utf-8")
    st.download_button(
        "⬇️ Descargar respaldo CSV",
        data=csv_bytes,
        file_name="reservas_fin_de_ano_actualizado.csv",
        mime="text/csv",
    )

with tab_editar:
    st.write("Selecciona una mesa para actualizar su información en tiempo real:")
    mesa_sel = st.selectbox("Mesa a editar", options=df["Mesa"].tolist())
    row_idx = df.index[df["Mesa"] == mesa_sel][0]
    row = df.loc[row_idx]

    with st.form("form_editar_mesa"):
        col_a, col_b, col_c = st.columns(3)
        nuevo_area = col_a.selectbox(
            "Área",
            options=["VIP", "No VIP", "Libre"],
            index=["VIP", "No VIP", "Libre"].index(row["Área"]),
        )
        nueva_cap = col_b.number_input("Capacidad", min_value=1, max_value=30, value=int(row["Capacidad"]))
        nuevos_ocup = col_c.number_input("Puestos Ocupados", min_value=0, max_value=30, value=int(row["Ocupados"]))

        nueva_res = st.text_input("Habitaciones / Reserva (pax)", value=str(row["Habitaciones / Reserva"]))
        nuevo_licor = st.text_input("Servicio de Licor (Cant.)", value=str(row["Servicio de Licor"]))
        nueva_comanda = st.text_input("Comanda", value=str(row["Comanda"]))
        nuevas_obs = st.text_area("Observaciones / Alertas dietéticas", value=str(row["Observaciones"]))

        submitted = st.form_submit_button("💾 Guardar cambios", type="primary")
        if submitted:
            df.at[row_idx, "Área"] = nuevo_area
            df.at[row_idx, "Capacidad"] = nueva_cap
            df.at[row_idx, "Ocupados"] = nuevos_ocup
            df.at[row_idx, "Habitaciones / Reserva"] = nueva_res
            df.at[row_idx, "Servicio de Licor"] = nuevo_licor
            df.at[row_idx, "Comanda"] = nueva_comanda
            df.at[row_idx, "Observaciones"] = nuevas_obs
            save_data(df.drop(columns=["Disponibles"]))
            st.success(f"¡Mesa {mesa_sel} actualizada!")
            st.rerun()

with tab_alertas:
    st.markdown("### Alertas Dietéticas / Sillas Especiales / Pendientes")
    alertas = df[df["Observaciones"].str.contains("alérg|sin |int\.|bebé|extra|pend", case=False, na=False)]
    st.dataframe(
        alertas[["Mesa", "Área", "Habitaciones / Reserva", "Comanda", "Observaciones"]],
        use_container_width=True,
        hide_index=True,
    )
    st.markdown("### Mesas con Servicio de Licor")
    licores = df[df["Servicio de Licor"].str.strip() != "-"]
    st.dataframe(
        licores[["Mesa", "Área", "Habitaciones / Reserva", "Servicio de Licor", "Comanda"]],
        use_container_width=True,
        hide_index=True,
    )
