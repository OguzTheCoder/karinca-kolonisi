"""Senaryo 4 için Streamlit giriş noktası."""

from os import getenv

import pydeck as pdk
import streamlit as st
from streamlit.errors import StreamlitSecretNotFoundError

from core.ant_algorithm import ACOParameters, ACOResult, find_route
from core.geoapify import Geoapify, GeoapifyError
from data.demo import DEMO_STOPS, demo_distance_matrix
from data.stores import load_osm_stops


def geoapify_key() -> str:
    if key := getenv("GEOAPIFY_API_KEY"):
        return key
    try:
        return str(st.secrets.get("GEOAPIFY_API_KEY", ""))
    except StreamlitSecretNotFoundError:
        return ""


def show_demo_result(result: ACOResult) -> None:
    st.metric("Bulunan en kısa örnek mesafe", f"{result.distance:.2f} birim")
    visits = [
        {"Sıra": order, "Mağaza": stop.name, "X": stop.x, "Y": stop.y}
        for order, stop in enumerate((DEMO_STOPS[index] for index in result.route), 1)
    ]

    st.subheader("Örnek rota şeması")
    st.vega_lite_chart(
        data=visits,
        spec={
            "height": 290,
            "encoding": {
                "x": {"field": "X", "type": "quantitative"},
                "y": {"field": "Y", "type": "quantitative"},
            },
            "layer": [
                {
                    "mark": {"type": "line", "color": "#167A66", "strokeWidth": 2.5},
                    "encoding": {"order": {"field": "Sıra", "type": "quantitative"}},
                },
                {
                    "mark": {"type": "circle", "color": "#167A66", "size": 90},
                    "encoding": {
                        "tooltip": [
                            {"field": "Sıra", "type": "quantitative"},
                            {"field": "Mağaza", "type": "nominal"},
                        ],
                    },
                },
            ],
        },
    )

def show_route_map(geometry: dict, markers: list[dict]) -> None:
    view = pdk.data_utils.compute_view([marker["position"] for marker in markers])
    view.zoom = max(1, view.zoom - 1)
    st.subheader("Sürüş rotası")
    st.pydeck_chart(
        pdk.Deck(
            layers=[
                pdk.Layer("GeoJsonLayer", geometry, get_line_color=[22, 122, 102], line_width_min_pixels=4),
                pdk.Layer(
                    "ScatterplotLayer", markers, get_position="position", get_fill_color=[22, 122, 102],
                    radius_min_pixels=6, pickable=True,
                ),
            ],
            initial_view_state=view,
            map_style=pdk.map_styles.LIGHT,
            tooltip={"text": "{name}"},
        )
    )
    st.caption("Rota: [Geoapify](https://www.geoapify.com/) · Konum verisi: [© OpenStreetMap katkıcıları](https://www.openstreetmap.org/copyright)")


def show_route_details(result: ACOResult, names: list[str], unit: str) -> None:
    st.dataframe(
        [{"Sıra": order, "Mağaza": name} for order, name in enumerate(names, 1)],
        hide_index=True,
    )
    distance_column = f"Mesafe ({unit})"
    st.subheader("İterasyonlara göre en iyi mesafe")
    st.line_chart(
        [
            {"İterasyon": index, distance_column: distance}
            for index, distance in enumerate(result.best_by_iteration, start=1)
        ],
        x="İterasyon",
        y=distance_column,
    )


def main() -> None:
    st.set_page_config(page_title="Muratpaşa Kargo Rotası", layout="wide")
    st.title("Muratpaşa Kargo Rotası")
    use_geoapify = st.sidebar.selectbox("Veri kaynağı", ("Demo", "Geoapify")) == "Geoapify"
    stops = load_osm_stops() if use_geoapify else []
    names = [name for name, _ in stops] if use_geoapify else [stop.name for stop in DEMO_STOPS]
    if use_geoapify:
        st.caption(f"{len(stops)} OSM durağı · Geoapify sürüş mesafeleri")
        if len(stops) < 2:
            st.info("Canlı rota için en az iki mağazanın koordinatı gerekli.")
            return
    else:
        st.caption("Demo · 20 kurgusal mağaza · Örnek mesafeler")
    defaults = ACOParameters()

    with st.sidebar.form("aco_parameters"):
        st.header("Algoritma ayarları")
        ants = st.slider("Karınca sayısı", 1, 100, defaults.ants)
        iterations = st.slider("İterasyon sayısı", 1, 300, defaults.iterations)
        alpha = st.slider("Alfa (feromon etkisi)", 0.0, 5.0, defaults.alpha, 0.1)
        beta = st.slider("Beta (mesafe etkisi)", 0.0, 5.0, defaults.beta, 0.1)
        evaporation = st.slider("Buharlaşma oranı", 0.05, 0.95, defaults.evaporation, 0.05)
        submitted = st.form_submit_button("Rotayı hesapla")

    if submitted:
        parameters = ACOParameters(
            ants=ants,
            iterations=iterations,
            alpha=alpha,
            beta=beta,
            evaporation=evaporation,
        )
        if use_geoapify:
            try:
                client = Geoapify(geoapify_key())
                with st.spinner("Sürüş matrisi ve rota hesaplanıyor"):
                    matrix = client.driving_matrix([coordinate for _, coordinate in stops])
                    result = find_route(matrix, parameters)
                    ordered_stops = [stops[index] for index in result.route]
                    geometry = client.driving_route([coordinate for _, coordinate in ordered_stops])
            except GeoapifyError as error:
                st.error(str(error))
                return
            st.metric("ACO rota mesafesi", f"{result.distance / 1000:.2f} km")
            show_route_map(geometry, [{"name": name, "position": coordinate} for name, coordinate in ordered_stops])
            show_route_details(result, [name for name, _ in ordered_stops], "m")
        else:
            with st.spinner("Rota hesaplanıyor"):
                result = find_route(demo_distance_matrix(), parameters)
            show_demo_result(result)
            show_route_details(result, [names[index] for index in result.route], "birim")
    else:
        st.subheader("Teslimat noktaları")
        st.dataframe([{"Mağaza": name} for name in names], hide_index=True)


if __name__ == "__main__":
    main()
