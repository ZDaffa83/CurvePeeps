import streamlit as st
import base64
from pathlib import Path
from config import (
    DEFAULT_ACTIVE_REVIEWERS,
    DEFAULT_COLORS,
    DEFAULT_REVIEWERS,
    TRANSLATIONS,
)
from graph_builder import build_fr_figure
from scraper import search_across_reviewers

st.set_page_config(page_title="CURVE Peeps", layout="wide")


def add_selected_to_graph(search_widget_key: str, options_map: dict):
    """Memindahkan item pilihan ke daftar grafik dengan warna otomatis dan status visible."""
    chosen = st.session_state.get(search_widget_key, [])
    for lbl in chosen:
        if lbl in options_map and lbl not in st.session_state.selected_items:
            item_data = dict(options_map[lbl])
            color_idx = len(st.session_state.selected_items) % len(DEFAULT_COLORS)
            item_data["color"] = DEFAULT_COLORS[color_idx]
            item_data["visible"] = True
            st.session_state.selected_items[lbl] = item_data
    st.session_state[search_widget_key] = []


def toggle_visibility(lbl: str, widget_key: str):
    """Callback untuk mengubah status tampil/sembunyi kurva di grafik."""
    if lbl in st.session_state.selected_items:
        st.session_state.selected_items[lbl]["visible"] = st.session_state[widget_key]


def update_color(lbl: str, widget_key: str):
    """Callback untuk mengubah warna garis kurva di grafik."""
    if lbl in st.session_state.selected_items:
        st.session_state.selected_items[lbl]["color"] = st.session_state[widget_key]


def delete_item(lbl: str):
    """Callback untuk menghapus satu IEM dari daftar aktif."""
    if lbl in st.session_state.selected_items:
        del st.session_state.selected_items[lbl]


def toggle_language():
    """Callback untuk mengganti bahasa antara ID dan EN."""
    st.session_state.lang = "EN" if st.session_state.lang == "ID" else "ID"


def set_default_reviewers():
    """Mengembalikan pilihan reviewer ke 5 default awal."""
    st.session_state.active_reviewer_names = list(DEFAULT_ACTIVE_REVIEWERS)


def set_all_reviewers():
    """Memilih seluruh reviewer yang tersedia."""
    st.session_state.active_reviewer_names = list(DEFAULT_REVIEWERS.keys())


# Inisialisasi Session State
if "lang" not in st.session_state:
    st.session_state.lang = "ID"

if "selected_items" not in st.session_state:
    st.session_state.selected_items = {}

if "active_reviewer_names" not in st.session_state:
    st.session_state.active_reviewer_names = list(DEFAULT_ACTIVE_REVIEWERS)

t = TRANSLATIONS[st.session_state.lang]


# =========================================================
# SIDEBAR UI (DROPDOWN REVIEWER & PENGATURAN GRAFIK)
# =========================================================
st.sidebar.header(t["sidebar_sources"])

chosen_reviewer_names = st.sidebar.multiselect(
    t["reviewer_dropdown_label"],
    options=list(DEFAULT_REVIEWERS.keys()),
    key="active_reviewer_names",
    placeholder=t["reviewer_dropdown_placeholder"],
)

btn_col1, btn_col2 = st.sidebar.columns(2)
with btn_col1:
    st.button(t["btn_default_rev"], on_click=set_default_reviewers, use_container_width=True)
with btn_col2:
    st.button(t["btn_all_rev"], on_click=set_all_reviewers, use_container_width=True)

selected_reviewers = {
    name: DEFAULT_REVIEWERS[name]
    for name in chosen_reviewer_names
    if name in DEFAULT_REVIEWERS
}

custom_url = st.sidebar.text_input(
    t["custom_url_label"],
    placeholder="https://nama.squig.link",
)
if custom_url.strip().startswith("http"):
    clean_label = custom_url.replace("https://", "").replace("http://", "").split(".")[0].capitalize()
    selected_reviewers[f"Custom ({clean_label})"] = custom_url.strip()

st.sidebar.divider()
st.sidebar.header(t["sidebar_graph_settings"])
norm_freq = st.sidebar.number_input(t["norm_freq_label"], min_value=100, max_value=5000, value=1000, step=100)
show_bands = st.sidebar.checkbox(t["show_bands_label"], value=True)


# =========================================================
# MAIN UI: HEADER & TOMBOL GANTI BAHASA
# =========================================================
LOGO_PATH = Path(__file__).parent / "Curvepeeps logo.png"

logo_col, lang_col = st.columns([8.5, 1.5], vertical_alignment="center")
with logo_col:
    if LOGO_PATH.exists():
        logo_b64 = base64.b64encode(LOGO_PATH.read_bytes()).decode()
        st.markdown(
            f'<img src="data:image/png;base64,{logo_b64}" '
            f'style="width: 260px; max-width: 100%; height: auto; display: block; '
            f'pointer-events: none; user-select: none;" alt="CURVE Peeps">',
            unsafe_allow_html=True,
        )
    else:
        st.title("CURVE Peeps")

with lang_col:
    btn_label = "🌐 EN / ID" if st.session_state.lang == "ID" else "🌐 ID / EN"
    st.button(
        btn_label,
        on_click=toggle_language,
        use_container_width=True,
        help="Switch language / Ganti bahasa (Indonesia / English)",
    )

st.caption(t["app_caption"])


# =========================================================
# MAIN UI: PENCARIAN IEM
# =========================================================
query = st.text_input(
    t["search_label"],
    placeholder=t["search_placeholder"],
)

if query.strip():
    with st.spinner(t["spinner_search"]):
        matches, errors = search_across_reviewers(selected_reviewers, query)

    if errors:
        with st.expander(t["conn_errors"].format(count=len(errors))):
            for e in errors:
                st.write(f"- {e}")

    if not matches:
        st.warning(t["no_matches"].format(query=query))
    else:
        options_map = {
            f"{m['full_name']}  —  [{m['reviewer']}] ({m['prefix']})": m
            for m in matches
        }
        search_widget_key = f"search_dropdown_{query.strip().lower()}"

        st.multiselect(
            t["results_label"].format(count=len(matches)),
            options=list(options_map.keys()),
            key=search_widget_key,
            placeholder=t["results_placeholder"],
        )

        st.button(
            t["add_btn"],
            type="primary",
            disabled=len(st.session_state.get(search_widget_key, [])) == 0,
            on_click=add_selected_to_graph,
            args=(search_widget_key, options_map),
        )


# =========================================================
# MAIN UI: GRAFIK UTAMA (DI ATAS) & KONTROL IEM (DI BAWAH)
# =========================================================
if st.session_state.selected_items:
    st.divider()

    # 1. RENDER GRAFIK TERLEBIH DAHULU
    with st.spinner(t["spinner_fr"]):
        fig, downloadable_files = build_fr_figure(
            selected_items=st.session_state.selected_items,
            norm_freq=norm_freq,
            show_bands=show_bands,
            lang=st.session_state.lang,
        )

    st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": True})

    # 2. KONTROL DAFTAR IEM AKTIF (HIDE, WARNA, HAPUS) DI BAWAH GRAFIK
    st.divider()
    header_col1, header_col2 = st.columns([5, 1])
    with header_col1:
        st.subheader(t["active_header"])
    with header_col2:
        if st.button(t["clear_all_btn"], use_container_width=True):
            st.session_state.selected_items = {}
            st.rerun()

    for idx, (lbl, item) in enumerate(list(st.session_state.selected_items.items())):
        c_vis, c_col, c_name, c_del = st.columns([0.6, 0.7, 8.0, 0.7], vertical_alignment="center")

        vis_key = f"vis_{lbl}"
        clr_key = f"clr_{lbl}"
        is_vis = item.get("visible", True)
        current_color = item.get("color", DEFAULT_COLORS[idx % len(DEFAULT_COLORS)])

        with c_vis:
            st.checkbox(
                "Visible",
                value=is_vis,
                key=vis_key,
                label_visibility="collapsed",
                help=t["vis_help"],
                on_change=toggle_visibility,
                args=(lbl, vis_key),
            )

        with c_col:
            st.color_picker(
                "Color",
                value=current_color,
                key=clr_key,
                label_visibility="collapsed",
                help=t["color_help"],
                on_change=update_color,
                args=(lbl, clr_key),
            )

        with c_name:
            display_text = f"**{item['prefix']}** — *{item['reviewer']}*"
            if not is_vis:
                display_text = f"~~{item['prefix']} — {item['reviewer']}~~ {t['hidden_tag']}"
            st.markdown(display_text)

        with c_del:
            st.button(
                "✕",
                key=f"del_btn_{lbl}",
                help=t["del_help"],
                on_click=delete_item,
                args=(lbl,),
            )

    # 3. TOMBOL UNDUH FILE .TXT MENTAH
    if downloadable_files:
        st.divider()
        st.caption(t["download_caption"])
        cols = st.columns(min(len(downloadable_files), 4))
        for idx, (fname, content) in enumerate(downloadable_files):
            safe_fname = "".join(c if c.isalnum() or c in " -_()" else "_" for c in fname) + ".txt"
            with cols[idx % 4]:
                st.download_button(
                    label=t["download_btn"].format(name=fname),
                    data=content,
                    file_name=safe_fname,
                    mime="text/plain",
                    key=f"dl_{idx}_{safe_fname}",
                )

# =========================================================
# FOOTER: COPYRIGHT & DATA ATTRIBUTION (TEXT ONLY)
# =========================================================
st.divider()
if st.session_state.lang == "ID":
    st.caption(
        "© 2026 **CURVE Peeps**. Dibuat sebagai alat bantu independen untuk perbandingan FR IEM.  \n"
        "**Kredit & Atribusi Data:** Seluruh data pengukuran *Frequency Response* (FR) dan kurva target "
        "merupakan hak milik masing-masing *reviewer* dan database sumber melalui ekosistem "
        "[Squiglink](https://squig.link)."
    )
else:
    st.caption(
        "© 2026 **CURVE Peeps**. Built as an independent tool for IEM frequency response comparison.  \n"
        "**Data Attribution & Credits:** All Frequency Response (FR) measurements and target curves "
        "belong to their respective reviewers and source databases via the "
        "[Squiglink](https://squig.link) ecosystem."
    )