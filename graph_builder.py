import numpy as np
import plotly.graph_objects as go
from config import FREQUENCY_BANDS, TRANSLATIONS
from scraper import fetch_fr_curve

HOVER_BG_OPACITY = 0.25
def normalize_at_freq(freqs: np.ndarray, dbs: np.ndarray, norm_hz: float = 1000.0, target_db: float = 60.0) -> np.ndarray:
    if len(freqs) == 0:
        return dbs
    idx = (np.abs(freqs - norm_hz)).argmin()
    return dbs + (target_db - dbs[idx])


def add_frequency_band_overlay(fig: go.Figure):
    fig.add_shape(
        type="rect",
        xref="paper",
        yref="paper",
        x0=0,
        x1=1,
        y0=0.93,
        y1=1.0,
        fillcolor="rgba(255, 255, 255, 0.04)",
        line_width=0,
        layer="below",
    )

    fig.add_shape(
        type="line",
        xref="paper",
        yref="paper",
        x0=0,
        x1=1,
        y0=0.93,
        y1=0.93,
        line=dict(color="rgba(160, 160, 160, 0.3)", width=1),
        layer="below",
    )

    for idx, (f_start, f_end, label) in enumerate(FREQUENCY_BANDS):
        if idx % 2 == 1:
            fig.add_vrect(
                x0=f_start,
                x1=f_end,
                fillcolor="rgba(255, 255, 255, 0.02)",
                layer="below",
                line_width=0,
            )

        if f_start > 20:
            fig.add_vline(
                x=f_start,
                line_width=1,
                line_dash="dot",
                line_color="rgba(160, 160, 160, 0.3)",
                layer="below",
            )

        mid_log = np.log10(np.sqrt(f_start * f_end))
        fig.add_annotation(
            x=mid_log,
            y=0.968,
            xref="x",
            yref="paper",
            text=label,
            showarrow=False,
            font=dict(size=11, color="rgba(215, 215, 215, 0.9)"),
        )


def build_fr_figure(selected_items: dict, norm_freq: int, show_bands: bool, lang: str = "ID"):
    t = TRANSLATIONS.get(lang, TRANSLATIONS["ID"])
    fig = go.Figure()
    downloadable_files = []
    hover_opacity: float = HOVER_BG_OPACITY

    if show_bands:
        add_frequency_band_overlay(fig)

    for _, item in selected_items.items():
        freqs, avg_db, raw_txt = fetch_fr_curve(item["base_url"], item["prefix"])
        if freqs is not None:
            short_name = f"{item['prefix']} ({item['reviewer']})"
            downloadable_files.append((short_name, raw_txt))

            if item.get("visible", True):
                norm_db = normalize_at_freq(freqs, avg_db, norm_hz=norm_freq, target_db=60.0)
                line_color = item.get("color", "#38BDF8")
                fig.add_trace(
                    go.Scatter(
                        x=freqs,
                        y=norm_db,
                        mode="lines",
                        name=short_name,
                        line=dict(width=2.3, color=line_color),
                        hovertemplate="<b>%{fullData.name}</b><br>Freq: %{x:.0f} Hz<br>SPL: %{y:.2f} dB<extra></extra>",
                    )
                )

    fig.update_layout(
        xaxis_type="log",
        xaxis=dict(
            title="Frequency (Hz)",
            range=[np.log10(20), np.log10(20000)],
            tickvals=[20, 30, 50, 100, 200, 300, 500, 1000, 2000, 3000, 5000, 10000, 20000],
            ticktext=["20", "30", "50", "100", "200", "300", "500", "1k", "2k", "3k", "5k", "10k", "20k"],
            gridcolor="rgba(128,128,128,0.2)",
            fixedrange=True,
        ),
        yaxis=dict(
            title=t["yaxis_title"].format(hz=norm_freq),
            range=[35, 86],
            dtick=5,
            gridcolor="rgba(128,128,128,0.2)",
            fixedrange=True,
        ),
         hovermode="x unified",
        hoverlabel=dict(
            bgcolor=f"rgba(18, 18, 18, {hover_opacity})",
            bordercolor="rgba(255, 255, 255, 0.22)",
            font=dict(size=12, color="#F8FAFC"),
            align="left",
        ),
        height=550,
        margin=dict(l=40, r=20, t=45, b=40),
        legend=dict(orientation="h", yanchor="bottom", y=1.03, xanchor="left", x=0),
    )

    return fig, downloadable_files