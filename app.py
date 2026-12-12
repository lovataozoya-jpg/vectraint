"""
VECTRAINT - Beyond the Coordinates
Linear Algebra Final Project: Vector Operations and Geometric Transformations
M-IE 25 | Class 1 | Group 6
"""
import base64
import io
import math
import os

import numpy as np
import plotly.graph_objects as go
import streamlit as st
import streamlit.components.v1 as components
from PIL import Image, ImageDraw

st.set_page_config(page_title="Vectraint", page_icon="\U0001F4D0", layout="wide")

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# ======================================================================
# EDIT THIS PART: website text and group information
# ======================================================================
WEBSITE_NAME = "VECTRAINT"
TAGLINE = "Beyond the Coordinates"
SUB_TAGLINE = "Explore vectors. Understand transformations. See mathematics differently."
FOOTER_LINE = "M-IE 25 | Class 1 | Group 6 | \u00a9 2026"

# Put each photo in the folder "photos" (same folder as app.py).
# Use the file name below, for example photos/imelda.jpg (jpg, jpeg, png, or webp).
MEMBERS = [
    {"name": "IMELDA EKA PRATIWI", "sid": "004202500059", "photo": "imelda"},
    {"name": "MUHAMMAD NICHOLASS", "sid": "004202500053", "photo": "nicholass"},
    {"name": "TRIVENA BRITNEY VICTORIA RATTU", "sid": "004202500033", "photo": "trivena"},
]

# ======================================================================
# Colors (change the CSS variables inside CSS below to change the theme)
# ======================================================================
C_A = "#D19A3A"        # vector a (gold)
C_B = "#6B1E22"        # vector b (maroon)
C_R = "#C4503F"        # result (coral red)
C_X = "#9C5B57"        # extra lines (dusty rose)
LABEL_BG = "rgba(255,249,244,0.96)"
LABEL_BORDER = "rgba(107,30,34,0.35)"
INK = "#4A0E12"
C_PLOT_MAIN = "#6B1E22"
C_PLOT_OLD = "#B58E7C"

CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Playfair+Display:wght@500;700&display=swap');
:root {
    --darkest: #3B0A0F;
    --dark: #4A0E12;
    --deep: #6B1E22;
    --rose: #9C5B57;
    --sand: #D4B8A8;
    --cream: #EFE5DC;
}
.stApp { background: linear-gradient(135deg, #F7F0EA 0%, #EFE5DC 55%, #E5D2C5 100%); }
h1, h2, h3, .serif { font-family: 'Playfair Display', Georgia, serif !important; color: var(--deep); }
[data-testid="stHeader"] { background: transparent; }

/* ---------- sidebar ---------- */
section[data-testid="stSidebar"] > div { background: linear-gradient(180deg, var(--darkest) 0%, var(--deep) 100%); }
section[data-testid="stSidebar"] p, section[data-testid="stSidebar"] span,
section[data-testid="stSidebar"] label { color: var(--cream); }
.brand { font-family: 'Playfair Display', Georgia, serif; font-size: 30px; font-weight: 700;
         color: var(--cream); letter-spacing: 3px; margin-top: 6px; }
.brand-sub { color: var(--sand); font-size: 13px; margin-bottom: 18px; }
section[data-testid="stSidebar"] [data-testid="stBaseButton-secondary"],
section[data-testid="stSidebar"] [data-testid="stBaseButton-primary"] {
    border: none; border-radius: 999px; padding: 0.7rem 1.1rem; justify-content: flex-start;
    font-weight: 600; letter-spacing: 0.5px; transition: all 0.2s ease;
}
section[data-testid="stSidebar"] [data-testid="stBaseButton-secondary"] {
    background: rgba(239, 229, 220, 0.08); color: var(--cream);
}
section[data-testid="stSidebar"] [data-testid="stBaseButton-secondary"]:hover {
    background: rgba(239, 229, 220, 0.2); color: white;
}
section[data-testid="stSidebar"] [data-testid="stBaseButton-primary"] {
    background: var(--cream); color: var(--dark); box-shadow: 0 4px 14px rgba(0,0,0,0.25);
}
section[data-testid="stSidebar"] [data-testid="stBaseButton-secondary"] p { color: var(--cream); }
section[data-testid="stSidebar"] [data-testid="stBaseButton-primary"] p { color: var(--dark); font-weight: 700; }

/* ---------- main buttons ---------- */
[data-testid="stMain"] [data-testid="stBaseButton-primary"] {
    background: linear-gradient(135deg, var(--deep), var(--rose)); border: none; color: white;
    border-radius: 999px; padding: 0.6rem 1.4rem; font-weight: 600;
    box-shadow: 0 6px 16px rgba(107, 30, 34, 0.3);
}
[data-testid="stMain"] [data-testid="stBaseButton-primary"] p { color: white; }
[data-testid="stMain"] [data-testid="stBaseButton-primary"]:hover { filter: brightness(1.1); }

/* ---------- cards ---------- */
.vcard { background: rgba(255,255,255,0.62); border: 1px solid rgba(107,30,34,0.12);
         border-radius: 22px; padding: 22px 26px; margin-bottom: 18px;
         box-shadow: 0 8px 24px rgba(74,14,18,0.08); backdrop-filter: blur(6px); }
.vcard h3 { margin-top: 0; }
.vcard p, .vcard li { color: #3B0A0F; line-height: 1.65; font-size: 16px; }
.eyebrow { font-size: 12px; letter-spacing: 3px; color: var(--rose); font-weight: 700; }
.hero-title { font-family: 'Playfair Display', Georgia, serif; font-size: 68px; line-height: 1.05;
              color: var(--deep); font-weight: 700; margin: 6px 0 4px 0; letter-spacing: 2px; }
.hero-tag { font-family: 'Playfair Display', Georgia, serif; font-size: 28px; color: var(--rose);
            font-style: italic; margin-bottom: 10px; }
.hero-sub { font-size: 17px; color: #4A0E12; line-height: 1.6; max-width: 520px; margin-bottom: 18px; }
.sec { font-family: 'Playfair Display', Georgia, serif; color: var(--deep); font-size: 22px;
       border-left: 5px solid var(--rose); padding-left: 10px; margin: 18px 0 8px 0; }
.member { background: rgba(255,255,255,0.7); border: 1px solid rgba(107,30,34,0.12); border-radius: 24px;
          padding: 24px 14px; text-align: center; box-shadow: 0 8px 24px rgba(74,14,18,0.1); }
.member img, .avatar { width: 150px; height: 150px; border-radius: 50%; object-fit: cover;
          border: 4px solid var(--sand); margin-bottom: 12px; }
.avatar { display: inline-flex; align-items: center; justify-content: center; font-size: 46px;
          font-weight: 700; color: var(--cream); background: linear-gradient(135deg, var(--deep), var(--rose)); }
.member .mname { font-weight: 700; color: var(--deep); font-size: 16px; }
.member .msid { color: var(--rose); font-size: 14px; margin-top: 4px; }
.tech { display: flex; gap: 12px; align-items: flex-start; margin-bottom: 10px; }
.tech .dot { min-width: 10px; height: 10px; border-radius: 50%; background: var(--rose); margin-top: 8px; }
.vfooter { margin-top: 30px; background: linear-gradient(135deg, var(--darkest), var(--deep));
           color: var(--cream); border-radius: 20px; padding: 18px; text-align: center; }
.vfooter b { font-family: 'Playfair Display', Georgia, serif; font-size: 20px; letter-spacing: 3px; }
.vfooter span { font-size: 13px; color: var(--sand); }

/* ---------- charts ---------- */
[data-testid="stPlotlyChart"] { background: linear-gradient(135deg, rgba(255,250,246,0.92), rgba(236,214,200,0.65));
    border: 1px solid rgba(107,30,34,0.14); border-radius: 22px; padding: 6px; overflow: hidden;
    box-shadow: 0 10px 28px rgba(74,14,18,0.12); }
</style>
"""

HERO_VISUAL = """
<style>
html, body { margin: 0; background: transparent; overflow: hidden; font-family: Georgia, serif; }
.scene { position: relative; width: 100%; height: 400px; perspective: 900px; }
.plane { position: absolute; left: 50%; top: 56%; width: 320px; height: 320px; margin: -160px 0 0 -160px;
  background:
    repeating-linear-gradient(0deg, rgba(107,30,34,0.18) 0 1px, transparent 1px 32px),
    repeating-linear-gradient(90deg, rgba(107,30,34,0.18) 0 1px, transparent 1px 32px),
    linear-gradient(135deg, rgba(212,184,168,0.85), rgba(239,229,220,0.55));
  border: 1px solid rgba(107,30,34,0.35); border-radius: 18px;
  transform: rotateX(68deg) rotateZ(-30deg); animation: spin 22s linear infinite;
  box-shadow: 0 40px 60px rgba(74,14,18,0.18); }
@keyframes spin { to { transform: rotateX(68deg) rotateZ(330deg); } }
.sphere { position: absolute; left: 50%; top: 38%; width: 150px; height: 150px; margin: -75px 0 0 -75px;
  border-radius: 50%;
  background: radial-gradient(circle at 30% 28%, #E5A79B 0%, #9C3A3F 40%, #4A0E12 100%);
  box-shadow: 0 30px 40px rgba(59,10,15,0.35); animation: float 5s ease-in-out infinite; }
@keyframes float { 0%,100% { transform: translateY(0); } 50% { transform: translateY(-18px); } }
.orbit { position: absolute; left: 50%; top: 38%; width: 290px; height: 290px; margin: -145px 0 0 -145px;
  transform-style: preserve-3d; transform: rotateX(72deg) rotateY(-14deg); }
.ring { position: absolute; inset: 0; border: 2px solid rgba(107,30,34,0.55); border-radius: 50%;
  animation: ringspin 9s linear infinite; }
.ring::after { content: ''; position: absolute; top: -7px; left: 50%; width: 14px; height: 14px; margin-left: -7px;
  border-radius: 50%; background: #C98B2B; box-shadow: 0 0 14px #C98B2B; }
@keyframes ringspin { to { transform: rotateZ(360deg); } }
.lbl { position: absolute; font-style: italic; font-weight: bold; color: #6B1E22; font-size: 20px;
  animation: float 6s ease-in-out infinite; }
.l1 { left: 10%; top: 12%; } .l2 { right: 8%; top: 20%; animation-delay: -2s; }
.l3 { right: 14%; bottom: 14%; animation-delay: -4s; font-size: 16px; }
</style>
<div class="scene">
  <div class="plane"></div>
  <div class="orbit"><div class="ring"></div></div>
  <div class="sphere"></div>
  <div class="lbl l1">y</div>
  <div class="lbl l2">x</div>
  <div class="lbl l3">v = (x, y)</div>
</div>
"""


# ======================================================================
# Small helper functions
# ======================================================================
def html(s):
    """Join the lines with one space, so Markdown does not break the HTML and sentences keep their space."""
    return " ".join(line.strip() for line in s.splitlines() if line.strip())


def section(title):
    st.markdown(f'<div class="sec">{title}</div>', unsafe_allow_html=True)


def card(inner):
    st.markdown(html(f'<div class="vcard">{inner}</div>'), unsafe_allow_html=True)


def footer():
    st.markdown(
        html(f'<div class="vfooter"><b>Vectraint</b><br><span>{FOOTER_LINE}</span></div>'),
        unsafe_allow_html=True,
    )


def num(x, digits=4):
    """Short number text. 3.0 becomes 3 and 0.33333 becomes 0.3333."""
    x = round(float(x), digits)
    if x == 0:
        x = 0.0
    return f"{x:g}"


def par(x, digits=4):
    """Number text, with brackets when negative."""
    t = num(x, digits)
    return f"({t})" if t.startswith("-") else t


def rows_tex(rows):
    return r"\begin{bmatrix}" + r" \\ ".join(rows) + r"\end{bmatrix}"


def vec_tex(v):
    return rows_tex([num(x) for x in v])


def sym_vec(template, dim):
    return rows_tex([template.replace("#", str(i + 1)) for i in range(dim)])


def matrix_tex(M, digits=3):
    return rows_tex([" & ".join(num(x, digits) for x in row) for row in M])


# ======================================================================
# Vector graph (modern tech look)
# ======================================================================
def nice_step(limit):
    raw = limit / 5.0
    mag = 10 ** math.floor(math.log10(raw))
    for m in (1, 2, 5, 10):
        if raw <= m * mag:
            return m * mag
    return 10 * mag


def rgba(hex_color, alpha):
    h = hex_color.lstrip("#")
    r, g, b = int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16)
    return f"rgba({r},{g},{b},{alpha})"


def cone_mesh(tip, direction, length, radius, color, n=24):
    """A solid arrow head (cone) as a 3D mesh. The tip of the cone is at `tip`."""
    d = np.array(direction, dtype=float)
    d = d / np.linalg.norm(d)
    helper = np.array([0.0, 0.0, 1.0]) if abs(d[2]) < 0.9 else np.array([1.0, 0.0, 0.0])
    u = np.cross(d, helper)
    u /= np.linalg.norm(u)
    v = np.cross(d, u)
    base = np.array(tip, dtype=float) - d * length
    angles = np.linspace(0, 2 * np.pi, n, endpoint=False)
    ring = np.array([base + radius * (math.cos(t) * u + math.sin(t) * v) for t in angles])
    pts = np.vstack([np.array(tip, dtype=float), ring, base])  # 0 = tip, 1..n = ring, n+1 = base center
    i, j, k = [], [], []
    for q in range(n):
        a_, b_ = 1 + q, 1 + (q + 1) % n
        i += [0, n + 1]
        j += [a_, b_]
        k += [b_, a_]
    return go.Mesh3d(x=pts[:, 0], y=pts[:, 1], z=pts[:, 2], i=i, j=j, k=k, color=color,
                     flatshading=True, hoverinfo="skip", showlegend=False,
                     lighting=dict(ambient=0.75, diffuse=0.6, specular=0.2))


def label_box(**kw):
    return dict(showarrow=False, bgcolor=LABEL_BG, bordercolor=LABEL_BORDER, borderwidth=1, borderpad=4,
                font=dict(color=INK, size=14, family="Georgia, serif"), **kw)


def draw_vectors(items, dim):
    fig = go.Figure()
    pts = [np.zeros(dim)]
    for it in items:
        origin = np.array(it.get("origin", np.zeros(dim)), dtype=float)
        pts += [origin, origin + np.array(it["vec"], dtype=float)]
    limit = max(1.0, float(np.max(np.abs(np.array(pts))))) * 1.25
    step = nice_step(limit)

    legend = dict(x=0.99, y=0.99, xanchor="right", yanchor="top", bgcolor="rgba(255,249,244,0.88)",
                  bordercolor=LABEL_BORDER, borderwidth=1, font=dict(size=13, color=INK))

    if dim == 2:
        annotations = []
        for it in items:
            origin = np.array(it.get("origin", np.zeros(2)), dtype=float)
            vec = np.array(it["vec"], dtype=float)
            tip = origin + vec
            col = it["color"]
            dashed = bool(it.get("dash"))
            hover = f"{it['name']} = ({num(vec[0])}, {num(vec[1])})"
            if not dashed:
                # glow under the vector
                fig.add_trace(go.Scatter(x=[origin[0], tip[0]], y=[origin[1], tip[1]], mode="lines",
                                         line=dict(color=rgba(col, 0.18), width=14), hoverinfo="skip",
                                         showlegend=False))
                # dotted guide lines to the axes
                if abs(tip[0]) > 1e-9 and abs(tip[1]) > 1e-9:
                    fig.add_trace(go.Scatter(x=[tip[0], tip[0], None, tip[0], 0], y=[tip[1], 0, None, tip[1], tip[1]],
                                             mode="lines", line=dict(color=rgba(col, 0.55), width=1.5, dash="dot"),
                                             hoverinfo="skip", showlegend=False))
            fig.add_trace(go.Scatter(
                x=[origin[0], tip[0]], y=[origin[1], tip[1]], mode="lines", name=it["name"],
                line=dict(color=col, width=2.5 if dashed else 4.5, dash="dash" if dashed else "solid"),
                hovertext=[hover, hover], hoverinfo="text", showlegend=not dashed))
            if not dashed and np.linalg.norm(vec) > 1e-9:
                annotations.append(dict(x=tip[0], y=tip[1], ax=origin[0], ay=origin[1], xref="x", yref="y",
                                        axref="x", ayref="y", showarrow=True, arrowhead=2, arrowsize=1.6,
                                        arrowwidth=4.5, arrowcolor=col, text=""))
                if it.get("label"):
                    n = np.linalg.norm(vec)
                    annotations.append(label_box(x=tip[0], y=tip[1], xref="x", yref="y", text=f"<b><i>{it['label']}</i></b>",
                                                 xshift=26 * vec[0] / n, yshift=26 * vec[1] / n))
        # axes with arrow heads and labels
        for (x0, y0, x1, y1, name) in [(-limit, 0, limit, 0, "x"), (0, -limit, 0, limit, "y")]:
            annotations.append(dict(x=x1, y=y1, ax=x0, ay=y0, xref="x", yref="y", axref="x", ayref="y",
                                    showarrow=True, arrowhead=2, arrowsize=1.3, arrowwidth=2, arrowcolor=C_B, text=""))
            annotations.append(dict(x=x1 if name == "x" else 0, y=0 if name == "x" else y1, xref="x", yref="y",
                                    showarrow=False, text=f"<b><i>{name}</i></b>", font=dict(size=16, color=C_B),
                                    xshift=14 if name == "x" else 14, yshift=-14 if name == "x" else -4))
        fig.add_trace(go.Scatter(x=[0], y=[0], mode="markers", marker=dict(size=9, color=C_B, line=dict(color="white", width=2)),
                                 hoverinfo="skip", showlegend=False))
        axis = dict(range=[-limit * 1.08, limit * 1.08], dtick=step, showgrid=True, gridcolor="rgba(107,30,34,0.10)",
                    zeroline=False, showline=False, tickfont=dict(size=11, color=C_X), ticks="")
        fig.update_xaxes(**axis)
        fig.update_yaxes(scaleanchor="x", scaleratio=1, **axis)
        fig.update_layout(height=540, annotations=annotations, plot_bgcolor="rgba(255,250,246,0.55)")
    else:
        L = limit
        # floor plane and grid
        fig.add_trace(go.Mesh3d(x=[-L, L, L, -L], y=[-L, -L, L, L], z=[0, 0, 0, 0], i=[0, 0], j=[1, 2], k=[2, 3],
                                color="#D4B8A8", opacity=0.22, hoverinfo="skip", showlegend=False))
        ticks = np.arange(-math.floor(L / step) * step, L + 1e-9, step)
        gx, gy, gz = [], [], []
        for t in ticks:
            gx += [t, t, None, -L, L, None]
            gy += [-L, L, None, t, t, None]
            gz += [0, 0, None, 0, 0, None]
        fig.add_trace(go.Scatter3d(x=gx, y=gy, z=gz, mode="lines", line=dict(color="rgba(156,91,87,0.30)", width=1.5),
                                   hoverinfo="skip", showlegend=False))
        ann = []
        # axes with arrow heads
        for ax_name, d in [("x", (1, 0, 0)), ("y", (0, 1, 0)), ("z", (0, 0, 1))]:
            d = np.array(d, dtype=float)
            a0, a1 = -L * d, L * d
            fig.add_trace(go.Scatter3d(x=[a0[0], a1[0]], y=[a0[1], a1[1]], z=[a0[2], a1[2]], mode="lines",
                                       line=dict(color=C_B, width=4), hoverinfo="skip", showlegend=False))
            fig.add_trace(cone_mesh(a1, d, 0.09 * L, 0.035 * L, C_B))
            ann.append(dict(x=a1[0] * 1.07, y=a1[1] * 1.07, z=a1[2] * 1.07, showarrow=False, text=f"<b><i>{ax_name}</i></b>",
                            font=dict(size=18, color=C_B, family="Georgia, serif")))
        for it in items:
            origin = np.array(it.get("origin", np.zeros(3)), dtype=float)
            vec = np.array(it["vec"], dtype=float)
            tip = origin + vec
            col = it["color"]
            dashed = bool(it.get("dash"))
            hover = f"{it['name']} = ({num(vec[0])}, {num(vec[1])}, {num(vec[2])})"
            if not dashed:
                fig.add_trace(go.Scatter3d(x=[origin[0], tip[0]], y=[origin[1], tip[1]], z=[origin[2], tip[2]],
                                           mode="lines", line=dict(color=rgba(col, 0.25), width=16),
                                           hoverinfo="skip", showlegend=False))
                # dotted drop lines to the floor and to the axes
                fig.add_trace(go.Scatter3d(
                    x=[tip[0], tip[0], None, tip[0], tip[0], None, tip[0], 0],
                    y=[tip[1], tip[1], None, tip[1], 0, None, tip[1], tip[1]],
                    z=[tip[2], 0, None, 0, 0, None, 0, 0],
                    mode="lines", line=dict(color=rgba(col, 0.6), width=3, dash="dot"),
                    hoverinfo="skip", showlegend=False))
            fig.add_trace(go.Scatter3d(
                x=[origin[0], tip[0]], y=[origin[1], tip[1]], z=[origin[2], tip[2]], mode="lines", name=it["name"],
                line=dict(color=col, width=4 if dashed else 8, dash="dash" if dashed else "solid"),
                hovertext=[hover, hover], hoverinfo="text", showlegend=not dashed))
            n = np.linalg.norm(vec)
            if not dashed and n > 1e-9:
                fig.add_trace(cone_mesh(tip, vec, min(0.11 * L, 0.45 * n), 0.04 * L, col))
                if it.get("label"):
                    ann.append(label_box(x=tip[0], y=tip[1], z=tip[2], text=f"<b><i>{it['label']}</i></b>", yshift=22))
        hidden = dict(visible=False, range=[-L * 1.15, L * 1.15])
        fig.update_layout(height=620, scene=dict(
            xaxis=hidden, yaxis=hidden, zaxis=hidden, aspectmode="cube", bgcolor="rgba(0,0,0,0)",
            camera=dict(eye=dict(x=1.55, y=1.35, z=0.95)), annotations=ann))

    fig.update_layout(template="plotly_white", paper_bgcolor="rgba(0,0,0,0)", legend=legend,
                      margin=dict(l=10, r=10, t=10, b=10), font=dict(color=INK), hoverlabel=dict(bgcolor=LABEL_BG, font_color=INK))
    return fig


# ======================================================================
# Vector calculations (formula, steps, result, graph items)
# ======================================================================
def compute(op, a, b, k):
    dim = len(a)
    A = {"name": "a", "label": "a", "vec": a, "color": C_A}
    B = {"name": "b", "label": "b", "vec": b, "color": C_B} if b is not None else None
    info = {"formula": "", "steps": [], "result": "", "notes": [], "items": [A], "error": None}
    two = r"\vec a=" + vec_tex(a) + (r",\quad \vec b=" + vec_tex(b) if b is not None else "")
    if B:
        info["items"].append(B)
    rng = range(dim)

    if op == "Vector Addition":
        r = a + b
        info["formula"] = r"\vec a+\vec b=" + sym_vec("a_#+b_#", dim)
        info["steps"] = [
            ("Write the two vectors.", two),
            ("Add the matching components.",
             r"\vec a+\vec b=" + rows_tex([f"{par(a[i])}+{par(b[i])}" for i in rng])),
            ("Calculate each row.", r"\vec a+\vec b=" + vec_tex(r)),
        ]
        info["result"] = r"\vec a+\vec b=" + vec_tex(r)
        info["notes"] = ["The result is the diagonal of the parallelogram made by a and b."]
        info["items"] += [{"name": "a + b", "label": "a + b", "vec": r, "color": C_R},
                          {"name": "b moved to the tip of a", "vec": b, "origin": a, "color": C_B, "dash": True}]

    elif op == "Vector Subtraction":
        r = a - b
        info["formula"] = r"\vec a-\vec b=" + sym_vec("a_#-b_#", dim)
        info["steps"] = [
            ("Write the two vectors.", two),
            ("Subtract the matching components.",
             r"\vec a-\vec b=" + rows_tex([f"{par(a[i])}-{par(b[i])}" for i in rng])),
            ("Calculate each row.", r"\vec a-\vec b=" + vec_tex(r)),
        ]
        info["result"] = r"\vec a-\vec b=" + vec_tex(r)
        info["notes"] = ["The result points from the tip of b to the tip of a."]
        info["items"] += [{"name": "a \u2212 b", "label": "a \u2212 b", "vec": r, "color": C_R},
                          {"name": "a - b (from tip of b to tip of a)", "vec": r, "origin": b,
                           "color": C_R, "dash": True}]

    elif op == "Scalar Multiplication":
        r = k * a
        info["formula"] = r"k\vec a=" + sym_vec("k\\,a_#", dim)
        info["steps"] = [
            ("Write the scalar and the vector.", r"k=" + num(k) + r",\quad \vec a=" + vec_tex(a)),
            ("Multiply every component by k.",
             r"k\vec a=" + rows_tex([f"{par(k)}\\cdot{par(a[i])}" for i in rng])),
            ("Calculate each row.", r"k\vec a=" + vec_tex(r)),
        ]
        info["result"] = r"k\vec a=" + vec_tex(r)
        info["notes"] = ["If k is negative, the arrow turns around. If |k| is bigger than 1, it gets longer."]
        info["items"].append({"name": f"{num(k)}a", "label": f"{num(k)}a", "vec": r, "color": C_R})

    elif op == "Dot Product":
        d = float(np.dot(a, b))
        info["formula"] = r"\vec a\cdot\vec b=" + "+".join(f"a_{i+1}b_{i+1}" for i in rng)
        info["steps"] = [
            ("Write the two vectors.", two),
            ("Multiply the matching components.",
             r"\vec a\cdot\vec b=" + " + ".join(f"{par(a[i])}\\cdot{par(b[i])}" for i in rng)),
            ("Add the products.",
             r"\vec a\cdot\vec b=" + " + ".join(par(a[i] * b[i]) for i in rng) + "=" + num(d)),
        ]
        info["result"] = r"\vec a\cdot\vec b=" + num(d)
        if d > 1e-9:
            info["notes"] = ["The result is positive, so the angle between the vectors is smaller than 90\u00b0."]
        elif d < -1e-9:
            info["notes"] = ["The result is negative, so the angle between the vectors is bigger than 90\u00b0."]
        else:
            info["notes"] = ["The result is zero, so the vectors are perpendicular (90\u00b0)."]

    elif op == "Cross Product":
        a1, a2, a3 = a
        b1, b2, b3 = b
        r = np.cross(a, b)
        info["formula"] = (r"\vec a\times\vec b=" +
                           rows_tex([r"a_2b_3-a_3b_2", r"a_3b_1-a_1b_3", r"a_1b_2-a_2b_1"]))
        info["steps"] = [
            ("Write the two 3D vectors.", two),
            ("Put the numbers into the formula.", r"\vec a\times\vec b=" + rows_tex([
                f"{par(a2)}\\cdot{par(b3)}-{par(a3)}\\cdot{par(b2)}",
                f"{par(a3)}\\cdot{par(b1)}-{par(a1)}\\cdot{par(b3)}",
                f"{par(a1)}\\cdot{par(b2)}-{par(a2)}\\cdot{par(b1)}"])),
            ("Calculate each row.", r"\vec a\times\vec b=" + vec_tex(r)),
        ]
        info["result"] = r"\vec a\times\vec b=" + vec_tex(r)
        info["notes"] = [
            "The result is a new vector. It is perpendicular to both a and b (right-hand rule).",
            f"Check: (a \u00d7 b) \u00b7 a = {num(np.dot(r, a))} and (a \u00d7 b) \u00b7 b = {num(np.dot(r, b))}. Both must be 0.",
            f"The length |a \u00d7 b| = {num(np.linalg.norm(r))} is the area of the parallelogram made by a and b.",
        ]
        info["items"].append({"name": "a \u00d7 b", "label": "a \u00d7 b", "vec": r, "color": C_R})

    elif op == "Vector Magnitude":
        sq = float(np.dot(a, a))
        m = math.sqrt(sq)
        info["formula"] = r"\lvert\vec a\rvert=\sqrt{" + "+".join(f"a_{i+1}^2" for i in rng) + "}"
        info["steps"] = [
            ("Write the vector.", r"\vec a=" + vec_tex(a)),
            ("Square each component.",
             r"\lvert\vec a\rvert=\sqrt{" + "+".join(par(a[i]) + "^2" for i in rng) + "}"),
            ("Add the squares.", r"\lvert\vec a\rvert=\sqrt{" + num(sq) + "}"),
            ("Take the square root.", r"\lvert\vec a\rvert=" + num(m)),
        ]
        info["result"] = r"\lvert\vec a\rvert=" + num(m)
        info["notes"] = ["The magnitude is the length of the arrow."]

    elif op == "Angle between Vectors":
        na, nb = float(np.linalg.norm(a)), float(np.linalg.norm(b))
        if na < 1e-9 or nb < 1e-9:
            info["error"] = "The angle is not defined when one vector is the zero vector."
            return info
        d = float(np.dot(a, b))
        c = float(np.clip(d / (na * nb), -1, 1))
        th = math.degrees(math.acos(c))
        info["formula"] = r"\cos\theta=\dfrac{\vec a\cdot\vec b}{\lvert\vec a\rvert\,\lvert\vec b\rvert}"
        info["steps"] = [
            ("Write the two vectors.", two),
            ("Find the dot product.", r"\vec a\cdot\vec b=" + num(d)),
            ("Find both magnitudes.",
             r"\lvert\vec a\rvert=" + num(na) + r",\quad \lvert\vec b\rvert=" + num(nb)),
            ("Put the numbers into the formula.",
             r"\cos\theta=\dfrac{" + num(d) + "}{" + num(na) + r"\cdot " + num(nb) + "}=" + num(c)),
            ("Use the inverse cosine.", r"\theta=\arccos(" + num(c) + ")=" + num(th, 2) + r"^\circ"),
        ]
        info["result"] = r"\theta=" + num(th, 2) + r"^\circ"

    elif op == "Projection":
        bb = float(np.dot(b, b))
        if bb < 1e-9:
            info["error"] = "You cannot project onto the zero vector."
            return info
        d = float(np.dot(a, b))
        s = d / bb
        p = s * b
        info["formula"] = (r"\operatorname{proj}_{\vec b}\vec a="
                           r"\dfrac{\vec a\cdot\vec b}{\vec b\cdot\vec b}\,\vec b")
        info["steps"] = [
            ("Write the two vectors.", two),
            ("Find the two dot products.", r"\vec a\cdot\vec b=" + num(d) + r",\quad \vec b\cdot\vec b=" + num(bb)),
            ("Divide them to get the scale.", r"\dfrac{" + num(d) + "}{" + num(bb) + "}=" + num(s)),
            ("Multiply b by the scale.",
             r"\operatorname{proj}_{\vec b}\vec a=" + num(s) + r"\cdot" + vec_tex(b) + "=" + vec_tex(p)),
        ]
        info["result"] = r"\operatorname{proj}_{\vec b}\vec a=" + vec_tex(p)
        info["notes"] = ["The projection is the \u201cshadow\u201d of a on the line of b. The dashed line is the part of a that is perpendicular to b."]
        info["items"] += [{"name": "projection of a on b", "label": "proj", "vec": p, "color": C_R},
                          {"name": "a \u2212 projection", "vec": a - p, "origin": p, "color": C_X, "dash": True}]
    return info


def vector_input(label, dim, defaults, key):
    st.markdown(f"**{label}**")
    names = ["x", "y", "z"][:dim]
    cols = st.columns(dim)
    vals = []
    for i, col in enumerate(cols):
        with col:
            vals.append(st.number_input(names[i], value=float(defaults[i]), step=1.0, key=f"{key}_{names[i]}"))
    return np.array(vals, dtype=float)


# ======================================================================
# Image transformation helpers
# ======================================================================
def make_sample_image():
    img = Image.new("RGB", (300, 300), "#FBF6F2")
    d = ImageDraw.Draw(img)
    d.rectangle([60, 40, 120, 260], fill="#6B1E22")
    d.rectangle([60, 40, 240, 100], fill="#6B1E22")
    d.rectangle([60, 130, 200, 180], fill="#C98B2B")
    d.rectangle([0, 0, 299, 299], outline="#3B0A0F", width=3)
    return img


def apply_transform(img, M):
    """M is 3x3 in normal math axes (x right, y up), origin at the image center."""
    w, h = img.size
    cw, ch = 2 * w, 2 * h
    flip = np.diag([1.0, -1.0, 1.0])
    m_pix = flip @ M @ flip
    to_src = np.array([[1, 0, -w / 2], [0, 1, -h / 2], [0, 0, 1]], dtype=float)
    to_canvas = np.array([[1, 0, cw / 2], [0, 1, ch / 2], [0, 0, 1]], dtype=float)
    full = to_canvas @ m_pix @ to_src
    if abs(np.linalg.det(full)) < 1e-9:
        return None
    inv = np.linalg.inv(full)
    out = img.convert("RGBA").transform(
        (cw, ch), Image.AFFINE,
        (inv[0, 0], inv[0, 1], inv[0, 2], inv[1, 0], inv[1, 1], inv[1, 2]),
        resample=Image.BICUBIC)
    bg = Image.new("RGB", (cw, ch), "white")
    bg.paste(out, mask=out.split()[3])
    return bg


def transformation_inputs(name, prefix):
    """Show the sliders for one transformation. Return (M 3x3, params, general matrix text)."""
    k = f"{prefix}_{name}"
    M = np.eye(3)
    if name == "Rotation":
        angle = st.number_input("Angle \u03b8 (degrees, counterclockwise)", value=45.0, step=5.0, key=k + "_angle")
        t = math.radians(angle)
        c, s = math.cos(t), math.sin(t)
        M = np.array([[c, -s, 0], [s, c, 0], [0, 0, 1]])
        params = {"Angle \u03b8": f"{num(angle)}\u00b0"}
        general = r"R(\theta)=\begin{bmatrix}\cos\theta&-\sin\theta&0\\ \sin\theta&\cos\theta&0\\ 0&0&1\end{bmatrix}"
    elif name == "Scaling":
        c1, c2 = st.columns(2)
        sx = c1.number_input("Scale factor sx", value=1.5, step=0.1, key=k + "_sx")
        sy = c2.number_input("Scale factor sy", value=1.0, step=0.1, key=k + "_sy")
        M = np.array([[sx, 0, 0], [0, sy, 0], [0, 0, 1]])
        params = {"sx": num(sx), "sy": num(sy)}
        general = r"S=\begin{bmatrix}s_x&0&0\\ 0&s_y&0\\ 0&0&1\end{bmatrix}"
    elif name == "Reflection":
        axis = st.radio("Reflect across", ["x-axis", "y-axis", "line y = x"], horizontal=True, key=k + "_axis")
        mats = {"x-axis": [[1, 0, 0], [0, -1, 0], [0, 0, 1]],
                "y-axis": [[-1, 0, 0], [0, 1, 0], [0, 0, 1]],
                "line y = x": [[0, 1, 0], [1, 0, 0], [0, 0, 1]]}
        M = np.array(mats[axis], dtype=float)
        params = {"Reflect across": axis}
        general = r"\text{Reflection across the " + axis + r"}:\ " + matrix_tex(M)
    elif name == "Shearing":
        c1, c2 = st.columns(2)
        shx = c1.number_input("Shear shx", value=0.5, step=0.1, key=k + "_shx")
        shy = c2.number_input("Shear shy", value=0.0, step=0.1, key=k + "_shy")
        M = np.array([[1, shx, 0], [shy, 1, 0], [0, 0, 1]])
        params = {"shx": num(shx), "shy": num(shy)}
        general = r"H=\begin{bmatrix}1&sh_x&0\\ sh_y&1&0\\ 0&0&1\end{bmatrix}"
    else:  # Translation
        c1, c2 = st.columns(2)
        tx = c1.number_input("Move right tx (pixels)", value=80.0, step=10.0, key=k + "_tx")
        ty = c2.number_input("Move up ty (pixels)", value=40.0, step=10.0, key=k + "_ty")
        M = np.array([[1, 0, tx], [0, 1, ty], [0, 0, 1]], dtype=float)
        params = {"tx": num(tx), "ty": num(ty)}
        general = r"T=\begin{bmatrix}1&0&t_x\\ 0&1&t_y\\ 0&0&1\end{bmatrix}"
    return M, params, general


def shape_plot(M, w, h):
    """Small plot: the image rectangle before and after the transformation, on a grid."""
    corners = np.array([[-w / 2, -h / 2, 1], [w / 2, -h / 2, 1], [w / 2, h / 2, 1],
                        [-w / 2, h / 2, 1], [-w / 2, -h / 2, 1]], dtype=float).T
    new = M @ corners
    fig = go.Figure()
    fig.add_trace(go.Scatter(x=corners[0], y=corners[1], mode="lines", name="Before",
                             line=dict(color=C_X, width=3, dash="dash"), fill="toself",
                             fillcolor="rgba(156,91,87,0.10)"))
    fig.add_trace(go.Scatter(x=new[0], y=new[1], mode="lines", name="After",
                             line=dict(color=C_B, width=4.5), fill="toself", fillcolor="rgba(107,30,34,0.20)"))
    fig.add_trace(go.Scatter(x=[corners[0][3]], y=[corners[1][3]], mode="markers", name="Top-left corner (before)",
                             marker=dict(size=12, color=C_X, line=dict(color="white", width=2))))
    fig.add_trace(go.Scatter(x=[new[0][3]], y=[new[1][3]], mode="markers", name="Top-left corner (after)",
                             marker=dict(size=13, color=C_A, symbol="diamond", line=dict(color="white", width=2))))
    lim = max(float(np.max(np.abs(np.hstack([corners[:2], new[:2]])))), 1.0) * 1.2
    step = nice_step(lim)
    axis = dict(range=[-lim, lim], dtick=step, showgrid=True, gridcolor="rgba(107,30,34,0.10)",
                zeroline=True, zerolinecolor=C_B, zerolinewidth=2, showline=False,
                tickfont=dict(size=11, color=C_X), ticks="")
    fig.update_xaxes(**axis)
    fig.update_yaxes(scaleanchor="x", scaleratio=1, **axis)
    fig.update_layout(template="plotly_white", paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(255,250,246,0.55)",
                      height=480, margin=dict(l=10, r=10, t=10, b=10), font=dict(color=INK),
                      legend=dict(orientation="h", y=-0.12, bgcolor="rgba(255,249,244,0.88)",
                                  bordercolor=LABEL_BORDER, borderwidth=1))
    return fig


# ======================================================================
# Page 1: HOME
# ======================================================================
def go_to(page):
    st.session_state.page = page


def home_page():
    left, right = st.columns([1.1, 1])
    with left:
        st.markdown(html(f"""
            <div class="eyebrow">LINEAR ALGEBRA LEARNING PLATFORM</div>
            <div class="hero-title">{WEBSITE_NAME}</div>
            <div class="hero-tag">{TAGLINE}</div>
            <div class="hero-sub">{SUB_TAGLINE}</div>
        """), unsafe_allow_html=True)
        b1, b2 = st.columns(2)
        with b1:
            st.button("Vector Operations \u2192", key="cta_vec", type="primary", width="stretch",
                      on_click=go_to, args=("vector",))
        with b2:
            st.button("Geometric Transformation \u2192", key="cta_geo", type="primary", width="stretch",
                      on_click=go_to, args=("transform",))
    with right:
        if hasattr(st, "iframe"):
            st.iframe(HERO_VISUAL, height=410)
        else:  # older Streamlit versions
            components.html(HERO_VISUAL, height=410)

    card("""<h3>About Vectraint</h3>
        <p>Vectraint is an interactive learning platform designed to help users understand two basic topics
        in linear algebra: vectors and geometric transformations. Users type in numbers or move sliders,
        and the result appears right away. Every result comes with the formula and the steps, so it is
        easy to check how the answer was found.</p>""")

    card("""<h3>Project Overview</h3>
        <p>Vectraint was built as the final project of a Linear Algebra course. It has two main parts.
        The first, <b>Vector Operations and Visualization</b>, covers eight vector operations in 2D and 3D,
        each drawn on a graph. The second, <b>Geometric Transformations</b>, lets users upload an image and
        change it with rotation, scaling, reflection, shearing, and translation.</p>""")

    card("""<h3>Project Objectives</h3>
        <ul>
        <li>Show how vector operations work through clear steps and graphs.</li>
        <li>Show how a matrix can move, turn, stretch, or flip an image.</li>
        <li>Connect the math with Python code in one working app.</li>
        <li>Put the app online so anyone can open and use it.</li>
        </ul>""")

    c1, c2 = st.columns(2)
    with c1:
        card("""<h3>What is a Vector?</h3>
            <p>A vector is a quantity that has both size and direction. It can be pictured as an arrow.
            The length of the arrow is its size, and the way it points is its direction.</p>
            <p>A vector is written as a list of numbers, for example <b>v = (3, 4)</b>. This means 3 units
            to the right and 4 units up. In 3D, one more number is added for height.</p>
            <p>Vectors can be added, subtracted, scaled, and compared by the angle between them.
            They are used in physics, computer graphics, games, and data science.</p>""")
    with c2:
        card("""<h3>What is a Geometric Transformation?</h3>
            <p>A geometric transformation changes the position, size, or shape of an object.
            The object can be a point, a shape, or a whole image.</p>
            <p>In linear algebra, this is done with a matrix. Every point of the image is multiplied by
            the matrix, and the result is the new position of that point.</p>
            <p>The five transformations in this app:</p>
            <ul>
            <li><b>Rotation:</b> turns the image around a point</li>
            <li><b>Scaling:</b> makes it bigger or smaller</li>
            <li><b>Reflection:</b> flips it like a mirror</li>
            <li><b>Shearing:</b> slants it sideways</li>
            <li><b>Translation:</b> moves it to a new place</li>
            </ul>""")
    footer()


# ======================================================================
# Page 2: VECTOR OPERATIONS
# ======================================================================
def vector_page():
    st.markdown('<h1>Vector Operations</h1>', unsafe_allow_html=True)
    st.write("Enter the vector components, choose an operation, and follow the formula, the steps, and the graph.")

    ops = ["Vector Addition", "Vector Subtraction", "Scalar Multiplication", "Dot Product",
           "Cross Product", "Vector Magnitude", "Angle between Vectors", "Projection"]
    c1, c2 = st.columns([2, 1])
    with c1:
        op = st.selectbox("Operation", ops)
    with c2:
        if op == "Cross Product":
            dim = 3
            st.info("Cross product needs 3D vectors.")
        else:
            dim = 3 if st.radio("Dimension", ["2D", "3D"], horizontal=True) == "3D" else 2

    left, right = st.columns([1.05, 1])
    with left:
        section("1. Input vector components")
        a = vector_input("Vector a", dim, [3, 2, 1], "a")
        needs_b = op not in ("Scalar Multiplication", "Vector Magnitude")
        b = vector_input("Vector b", dim, [1, 4, 2], "b") if needs_b else None
        k = st.number_input("Scalar k", value=2.0, step=0.5) if op == "Scalar Multiplication" else None

        info = compute(op, a, b, k)
        if info["error"]:
            st.error(info["error"])
        else:
            section("2. Formula")
            st.latex(info["formula"])
            section("3. Step-by-step calculation")
            for i, (text, tex) in enumerate(info["steps"], 1):
                st.markdown(f"**Step {i}.** {text}")
                st.latex(tex)
            section("4. Final result")
            st.latex(info["result"])
            for n in info["notes"]:
                st.caption(n)
    with right:
        section("5. Graph (" + ("3D" if dim == 3 else "2D") + ")")
        st.plotly_chart(draw_vectors(info["items"], dim))
        if dim == 3:
            st.caption("Tip: drag the graph to rotate it. Scroll to zoom.")
    footer()


# ======================================================================
# Page 3: GEOMETRIC TRANSFORMATION
# ======================================================================
def transformation_page():
    st.markdown('<h1>Geometric Transformation</h1>', unsafe_allow_html=True)
    st.write("Upload an image, choose a transformation, and type the parameters. "
             "The center of the image is the origin (0, 0).")

    section("1. Upload image")
    up = st.file_uploader("PNG or JPG", type=["png", "jpg", "jpeg"], label_visibility="collapsed")
    if up is not None:
        img = Image.open(up)
        img.thumbnail((400, 400))
    else:
        st.info("No image uploaded yet. A sample image is used.")
        img = make_sample_image()

    section("2. Choose transformation")
    all_names = ["Rotation", "Scaling", "Reflection", "Shearing", "Translation"]
    mode = st.radio("Mode", ["Single transformation", "Composition (combine several)"], horizontal=True)
    if mode == "Single transformation":
        names = [st.selectbox("Transformation", all_names)]
        prefix = "single"
    else:
        names = st.multiselect("Choose transformations. They are applied in the order you pick them.",
                               all_names, default=["Rotation", "Translation"])
        prefix = "comp"
    if not names:
        st.warning("Choose at least one transformation.")
        footer()
        return

    section("3. Set parameters")
    mats, all_params, generals = [], [], []
    for n in names:
        with st.container(border=True):
            st.markdown(f"**{n}**")
            M, p, g = transformation_inputs(n, prefix)
        mats.append(M)
        all_params.append((n, p))
        generals.append(g)
    total = np.eye(3)
    for M in mats:
        total = M @ total  # first chosen is applied first

    result = apply_transform(img, total)
    section("4. Original image and result")
    c1, c2 = st.columns(2)
    with c1:
        st.markdown("**Original image**")
        st.image(apply_transform(img, np.eye(3)), width="stretch")
    with c2:
        st.markdown("**Transformed image**")
        if result is None:
            st.error("This matrix cannot be inverted, so the image cannot be drawn. Change the parameters.")
        else:
            st.image(result, width="stretch")
            buf = io.BytesIO()
            result.save(buf, format="PNG")
            st.download_button("Download result image (PNG)", buf.getvalue(),
                               file_name="vectraint_result.png", mime="image/png")

    section("5. Parameters")
    rows = {"Transformation": [], "Parameter": [], "Value": []}
    for n, p in all_params:
        for key, val in p.items():
            rows["Transformation"].append(n)
            rows["Parameter"].append(key)
            rows["Value"].append(str(val))
    st.table(rows)

    section("6. Transformation matrix (3\u00d73)")
    for i, (n, g) in enumerate(zip(names, generals)):
        st.markdown(f"**{n}**: general form, then your numbers")
        st.latex(g)
        st.latex(r"M_{" + str(i + 1) + r"}=" + matrix_tex(mats[i]))
    if len(names) > 1:
        order = " ".join(f"M_{{{i}}}" for i in range(len(names), 0, -1))
        st.markdown("**Composition.** The first chosen transformation is applied first, so it is on the right.")
        st.latex(r"M_{total}=" + order + "=" + matrix_tex(total))
    st.markdown("**How the matrix moves each point** (homogeneous coordinates):")
    st.latex(r"\begin{bmatrix}x'\\ y'\\ 1\end{bmatrix}=" + matrix_tex(total)
             + r"\begin{bmatrix}x\\ y\\ 1\end{bmatrix}")
    with st.expander("Why is every matrix 3\u00d73? (homogeneous coordinates)"):
        st.write(
            "A normal 2\u00d72 matrix always keeps the origin (0, 0) in place, so it can rotate, scale, "
            "reflect, and shear, but it cannot move the image. Translation needs something extra. "
            "So we add a third coordinate that is always 1, and we use 3\u00d73 matrices. "
            "The last column can then hold the movement (tx, ty). We show all five transformations in "
            "the same 3\u00d73 form, so they are consistent and can be combined by multiplication.")
        st.latex(r"\begin{bmatrix}1&0&t_x\\ 0&1&t_y\\ 0&0&1\end{bmatrix}"
                 r"\begin{bmatrix}x\\ y\\ 1\end{bmatrix}="
                 r"\begin{bmatrix}x+t_x\\ y+t_y\\ 1\end{bmatrix}")

    section("7. Visualization on a grid")
    st.plotly_chart(shape_plot(total, img.size[0], img.size[1]))
    st.caption("The rectangle is the outline of your image. The dashed one is before, the solid one is after. "
               "The circle and the diamond follow the top-left corner.")
    footer()


# ======================================================================
# Page 4: ABOUT US
# ======================================================================
def photo_html(basename, name):
    for ext in ("jpg", "jpeg", "png", "webp"):
        path = os.path.join(BASE_DIR, "photos", f"{basename}.{ext}")
        if os.path.exists(path):
            try:
                img = Image.open(path).convert("RGB")
                s = min(img.size)
                img = img.crop(((img.width - s) // 2, (img.height - s) // 2,
                                (img.width + s) // 2, (img.height + s) // 2)).resize((300, 300))
                buf = io.BytesIO()
                img.save(buf, format="JPEG", quality=88)
                b64 = base64.b64encode(buf.getvalue()).decode()
                return f'<img src="data:image/jpeg;base64,{b64}" alt="{name}">'
            except Exception:
                break
    initials = "".join(w[0] for w in name.split()[:2])
    return f'<div class="avatar">{initials}</div>'


def about_page():
    st.markdown('<h1>About Us</h1>', unsafe_allow_html=True)
    card("""<h3>Industrial Engineering, President University</h3>
        <p>We are students of the Industrial Engineering study program at President University.</p>
        <p>We made Vectraint as our final project of Linear Algebra course.</p>""")

    st.markdown('<h2 class="serif">Members Profile</h2>', unsafe_allow_html=True)
    cols = st.columns(len(MEMBERS))
    for col, m in zip(cols, MEMBERS):
        with col:
            st.markdown(html(f"""<div class="member">{photo_html(m['photo'], m['name'])}
                <div class="mname">{m['name']}</div>
                <div class="msid">SID: {m['sid']}</div></div>"""), unsafe_allow_html=True)

    st.markdown('<h2 class="serif" style="margin-top:24px;">Technology Used</h2>', unsafe_allow_html=True)
    techs = [
        ("Python", "Implement mathematical operations and computational procedures."),
        ("Visual Studio Code", "Develop, edit, test, and debug Python code."),
        ("Streamlit", "Develop an interactive web application."),
        ("GitHub", "Store and manage source code and supporting files."),
        ("Streamlit Community Cloud", "Deploy the web application and make it accessible online."),
    ]
    items = " ".join(f'<div class="tech"><div class="dot"></div><div><b>{t}</b><br> {d}</div></div>' for t, d in techs)
    card(items)
    footer()


# ======================================================================
# Main: sidebar menu
# ======================================================================
st.markdown(CSS, unsafe_allow_html=True)

if "page" not in st.session_state:
    st.session_state.page = "home"

PAGES = [
    ("home", "HOME", ":material/home:"),
    ("vector", "VECTOR OPERATIONS", ":material/north_east:"),
    ("transform", "GEOMETRIC TRANSFORMATION", ":material/transform:"),
    ("about", "ABOUT US", ":material/groups:"),
]

with st.sidebar:
    st.markdown(f'<div class="brand">{WEBSITE_NAME}</div><div class="brand-sub">{TAGLINE}</div>',
                unsafe_allow_html=True)
    for key, label, icon in PAGES:
        st.button(label, key=f"nav_{key}", icon=icon, width="stretch",
                  type="primary" if st.session_state.page == key else "secondary",
                  on_click=go_to, args=(key,))
    st.markdown("---")
    st.caption(FOOTER_LINE)

page = st.session_state.page
if page == "home":
    home_page()
elif page == "vector":
    vector_page()
elif page == "transform":
    transformation_page()
else:
    about_page()
