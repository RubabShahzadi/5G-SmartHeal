
import streamlit as st
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px

from network_simulator import NetworkSimulator
from self_healing import SelfHealing
from precoding import PrecodingModel


# =====================================================
# PAGE CONFIGURATION
# =====================================================

st.set_page_config(
    page_title="5G SmartHeal | NOC",
    page_icon="📡",
    layout="wide",
    initial_sidebar_state="collapsed"
)


# =====================================================
# SESSION STATE
# =====================================================

if "simulator" not in st.session_state:
    st.session_state.simulator = NetworkSimulator()

if "healer" not in st.session_state:
    st.session_state.healer = SelfHealing(
        st.session_state.simulator
    )

if "precoder" not in st.session_state:
    st.session_state.precoder = PrecodingModel()

if "history" not in st.session_state:
    st.session_state.history = []

if "logs" not in st.session_state:
    st.session_state.logs = []

if "show_controls" not in st.session_state:
    st.session_state.show_controls = True


simulator = st.session_state.simulator
healer = st.session_state.healer
precoder = st.session_state.precoder


# =====================================================
# PREMIUM DESIGN SYSTEM
# =====================================================

st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

:root {
    --bg: #070d18;
    --panel: #101b2b;
    --panel2: #142338;
    --border: #20344d;
    --cyan: #20c9f2;
    --blue: #4388ff;
    --green: #32d69a;
    --red: #ff6478;
    --yellow: #f5c45c;
    --muted: #8295ae;
    --white: #f1f6ff;
}

.stApp {
    background:
        radial-gradient(ellipse at 15% 0%, #102b48 0%, transparent 35%),
        radial-gradient(ellipse at 90% 15%, #10263c 0%, transparent 30%),
        var(--bg);
    color: var(--white);
    font-family: 'Inter', sans-serif;
}

#MainMenu, footer, header {
    visibility: hidden;
}

[data-testid="stSidebar"] {
    display: none;
}

.block-container {
    max-width: 1600px;
    padding: 1.5rem 3rem 3rem;
}

h1, h2, h3, h4 {
    color: var(--white) !important;
    font-family: 'Inter', sans-serif !important;
}

p, label {
    color: #a9bad0;
}

div[data-testid="stMetric"] {
    display: none;
}

.stMarkdown {
    color: #dce7f5;
}

hr {
    border-color: var(--border);
}

div[data-testid="stAlert"] {
    border-radius: 12px;
}

.stButton > button {
    background: linear-gradient(100deg, #147ce8, #0bb9d6);
    border: 1px solid #26bde8;
    color: white;
    border-radius: 10px;
    font-weight: 700;
    min-height: 43px;
    transition: all .2s ease;
}

.stButton > button:hover {
    color: white;
    border: 1px solid #6ae5ff;
    box-shadow: 0 0 20px #0ba9d455;
}

.stSlider [data-baseweb="slider"] {
    color: var(--cyan);
}

div[data-testid="stDataFrame"] {
    border: 1px solid var(--border);
    border-radius: 12px;
    overflow: hidden;
}

.topbar {
    background: linear-gradient(110deg, #132b43, #101b2b 70%);
    border: 1px solid #294661;
    border-radius: 17px;
    padding: 19px 24px;
    margin-bottom: 28px;
    box-shadow: 0 12px 35px #00000025;
}

.brand {
    font-size: 25px;
    font-weight: 800;
    color: #ffffff;
    letter-spacing: -.8px;
}

.brand span {
    color: var(--cyan);
}

.brand-sub {
    font-size: 10px;
    letter-spacing: 2px;
    color: #8ca6c3;
    margin-top: 4px;
}

.online {
    color: var(--green);
    font-size: 12px;
    font-weight: 700;
}

.eyebrow {
    color: var(--cyan);
    font-size: 10px;
    font-weight: 700;
    letter-spacing: 2px;
    margin-bottom: 7px;
}

.page-title {
    font-size: 29px;
    font-weight: 800;
    letter-spacing: -1px;
    color: #f4f8ff;
}

.page-subtitle {
    color: #849bb6;
    font-size: 12px;
    margin-top: 7px;
}

.section-heading {
    font-size: 16px;
    font-weight: 700;
    color: #edf5ff;
    margin: 27px 0 14px;
}

.section-description {
    font-size: 11px;
    color: #8096b1;
    margin-top: -8px;
    margin-bottom: 15px;
}

.kpi-card {
    background: linear-gradient(145deg, #15283e, #101b2c);
    border: 1px solid #263f5b;
    border-radius: 15px;
    padding: 19px;
    min-height: 125px;
    position: relative;
    overflow: hidden;
}

.kpi-card:after {
    content: "";
    position: absolute;
    width: 75px;
    height: 75px;
    border-radius: 50%;
    right: -25px;
    top: -25px;
    background: #20c9f214;
}

.kpi-label {
    font-size: 10px;
    color: #91a8c2;
    letter-spacing: 1px;
    font-weight: 700;
}

.kpi-value {
    font-size: 30px;
    font-weight: 800;
    color: #f5f9ff;
    margin-top: 13px;
}

.kpi-note {
    color: #29c7e9;
    font-size: 10px;
    margin-top: 5px;
}

.cell-card {
    background: linear-gradient(145deg, #15283e, #101b2c);
    border: 1px solid #29415c;
    border-radius: 15px;
    padding: 19px;
    min-height: 190px;
}

.cell-title {
    color: #eff6ff;
    font-size: 15px;
    font-weight: 700;
}

.cell-value {
    color: #ffffff;
    font-size: 27px;
    font-weight: 800;
    margin-top: 19px;
}

.cell-caption {
    font-size: 10px;
    color: #8399b4;
}

.cell-status {
    font-size: 10px;
    font-weight: 800;
    letter-spacing: 1px;
    margin-top: 8px;
}

.healthy {
    color: var(--green);
}

.warning {
    color: var(--yellow);
}

.congested {
    color: var(--red);
}

.panel {
    background: linear-gradient(145deg, #14263b, #101b2b);
    border: 1px solid #253e59;
    border-radius: 15px;
    padding: 20px;
}

.panel-title {
    color: #edf5ff;
    font-size: 14px;
    font-weight: 700;
    margin-bottom: 5px;
}

.panel-subtitle {
    color: #849bb6;
    font-size: 10px;
}

.log-entry {
    background: #0b1928;
    border: 1px solid #203751;
    border-radius: 8px;
    padding: 10px 12px;
    color: #b9cbe0;
    font-size: 11px;
    margin-top: 8px;
}

.footer {
    text-align: center;
    color: #607993;
    font-size: 10px;
    letter-spacing: 1px;
    padding: 20px;
}

</style>
""", unsafe_allow_html=True)


# =====================================================
# HELPER FUNCTIONS
# =====================================================

def section(title, description=None):
    st.markdown(
        f'<div class="section-heading">{title}</div>',
        unsafe_allow_html=True
    )

    if description:
        st.markdown(
            f'<div class="section-description">{description}</div>',
            unsafe_allow_html=True
        )


def get_status_class(status):
    return {
        "Healthy": "healthy",
        "Warning": "warning",
        "Congested": "congested"
    }.get(status, "healthy")


def get_efficiency(users, capacity):
    return precoder.calculate_efficiency(
        users, capacity
    ) * 100


def get_throughput(users, capacity, base):
    return precoder.calculate_effective_throughput(
        base, users, capacity
    )


def make_chart_layout(fig, height=320):
    fig.update_layout(
        height=height,
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(
            family="Inter",
            color="#b6c7dc",
            size=11
        ),
        margin=dict(l=12, r=12, t=45, b=12),
        title_font=dict(
            size=14,
            color="#eff6ff"
        ),
        legend=dict(
            bgcolor="rgba(0,0,0,0)",
            font=dict(size=10)
        ),
        xaxis=dict(
            gridcolor="#26394f",
            zerolinecolor="#26394f"
        ),
        yaxis=dict(
            gridcolor="#26394f",
            zerolinecolor="#26394f"
        )
    )
    return fig


# =====================================================
# HEADER
# =====================================================

st.markdown("""
<div class="topbar">
<table style="width:100%;border:0;border-collapse:collapse;">
<tr>
<td style="border:0;padding:0;">
<div class="brand">📡 5G <span>SmartHeal</span></div>
<div class="brand-sub">
INTELLIGENT NETWORK OPERATIONS CENTER
</div>
</td>
<td style="border:0;text-align:right;padding:0;">
<div class="online">● SYSTEM ONLINE</div>
<div style="color:#8199b5;font-size:10px;margin-top:6px;">
SIMULATION ENVIRONMENT &nbsp; | &nbsp; PROTOTYPE 1.0
</div>
</td>
</tr>
</table>
</div>
""", unsafe_allow_html=True)


# =====================================================
# PAGE TITLE
# =====================================================

st.markdown("""
<div class="eyebrow">NETWORK INTELLIGENCE PLATFORM</div>
<div class="page-title">Network Command Center</div>
<div class="page-subtitle">
Monitor network health, analyze cell performance and coordinate
autonomous recovery operations.
</div>
""", unsafe_allow_html=True)


# =====================================================
# GET NETWORK DATA
# =====================================================

df = simulator.get_network_status()

total_users = int(df["Users"].sum())
total_capacity = int(df["Capacity"].sum())

utilization = (
    total_users / total_capacity * 100
    if total_capacity > 0 else 0
)

congested_count = int(
    (df["Status"] == "Congested").sum()
)

warning_count = int(
    (df["Status"] == "Warning").sum()
)

healthy_count = int(
    (df["Status"] == "Healthy").sum()
)


# =====================================================
# KPI OVERVIEW
# =====================================================

section("01 / Network Performance", "Real-time-style simulated network indicators")

k1, k2, k3, k4 = st.columns(4)

kpi_data = [
    (k1, "CONNECTED USERS", f"{total_users:,}", "Total active network users"),
    (k2, "NETWORK CAPACITY", f"{total_capacity:,}", "Maximum supported users"),
    (k3, "CONGESTED CELLS", str(congested_count), "Cells requiring recovery"),
    (k4, "NETWORK UTILIZATION", f"{utilization:.1f}%", "Overall capacity usage")
]

for col, label, value, note in kpi_data:
    with col:
        st.markdown(f"""
        <div class="kpi-card">
            <div class="kpi-label">{label}</div>
            <div class="kpi-value">{value}</div>
            <div class="kpi-note">↗ {note}</div>
        </div>
        """, unsafe_allow_html=True)


# =====================================================
# CELL MONITORING
# =====================================================

section("02 / Small Cell Monitoring", "Individual base station health and capacity")

cell_columns = st.columns(3)

for i, (_, cell) in enumerate(df.iterrows()):

    status_class = get_status_class(cell["Status"])

    with cell_columns[i]:

        st.markdown(f"""
        <div class="cell-card">
            <div class="cell-title">
                📡 {cell['Cell']}
            </div>
            <div class="cell-status {status_class}">
                ● {cell['Status'].upper()}
            </div>
            <div class="cell-value">
                {cell['Users']}
                <span class="cell-caption">
                    / {cell['Capacity']} USERS
                </span>
            </div>
            <div class="cell-caption">
                Capacity utilization: {cell['Utilization (%)']:.1f}%
            </div>
        </div>
        """, unsafe_allow_html=True)

        st.progress(
            min(cell["Utilization (%)"] / 100, 1.0)
        )

        efficiency = get_efficiency(
            cell["Users"], cell["Capacity"]
        )

        throughput = get_throughput(
            cell["Users"],
            cell["Capacity"],
            100
        )

        m1, m2 = st.columns(2)

        m1.metric("Signal efficiency", f"{efficiency:.1f}%")
        m2.metric("Est. throughput", f"{throughput:.1f} Mbps")


# =====================================================
# TRAFFIC CONTROLS
# =====================================================

section("03 / Traffic Configuration", "Adjust simulated traffic demand")

with st.expander("⚙️ Open Network Traffic Controls", expanded=True):

    control_columns = st.columns(3)

    for i, (cell_name, cell) in enumerate(
        simulator.get_cells().items()
    ):

        with control_columns[i]:

            users = st.slider(
                f"{cell_name} — Connected Users",
                min_value=0,
                max_value=200,
                value=int(cell["users"]),
                key=f"traffic_{cell_name}"
            )

            simulator.update_users(cell_name, users)


# Refresh after user adjustments
df = simulator.get_network_status()


# =====================================================
# ANALYTICS
# =====================================================

section("04 / Network Analytics", "Capacity distribution and signal performance")

left, right = st.columns(2)

with left:

    fig = px.bar(
        df,
        x="Cell",
        y="Utilization (%)",
        color="Status",
        text="Utilization (%)",
        color_discrete_map={
            "Healthy": "#32d69a",
            "Warning": "#f5c45c",
            "Congested": "#ff6478"
        },
        title="Cell Capacity Utilization"
    )

    fig.add_hline(
        y=100,
        line_dash="dash",
        line_color="#ff6478",
        annotation_text="Capacity threshold"
    )

    fig.update_yaxes(range=[0, 210])

    fig.update_traces(
        textposition="outside",
        textfont_size=10
    )

    make_chart_layout(fig)

    st.plotly_chart(
        fig,
        use_container_width=True,
        config={"displayModeBar": False}
    )


with right:

    throughput_values = [
        get_throughput(
            row["Users"],
            row["Capacity"],
            100
        )
        for _, row in df.iterrows()
    ]

    efficiency_values = [
        get_efficiency(
            row["Users"],
            row["Capacity"]
        )
        for _, row in df.iterrows()
    ]

    signal_df = pd.DataFrame({
        "Cell": df["Cell"],
        "Estimated Throughput": throughput_values,
        "Signal Efficiency": efficiency_values
    })

    fig2 = go.Figure()

    fig2.add_trace(go.Bar(
        x=signal_df["Cell"],
        y=signal_df["Estimated Throughput"],
        name="Throughput",
        marker_color="#20c9f2"
    ))

    fig2.add_trace(go.Scatter(
        x=signal_df["Cell"],
        y=signal_df["Signal Efficiency"],
        name="Signal Efficiency (%)",
        mode="lines+markers",
        yaxis="y2",
        line=dict(color="#32d69a", width=3)
    ))

    fig2.update_layout(
        title="Signal and Throughput Analysis",
        yaxis=dict(title="Throughput (Mbps)"),
        yaxis2=dict(
            title="Efficiency (%)",
            overlaying="y",
            side="right",
            range=[0, 110]
        )
    )

    make_chart_layout(fig2)

    st.plotly_chart(
        fig2,
        use_container_width=True,
        config={"displayModeBar": False}
    )


# =====================================================
# NETWORK TOPOLOGY
# =====================================================

section("05 / Network Topology", "Simulated connectivity between neighboring small cells")

topology_left, topology_right = st.columns([1.8, 1])

with topology_left:

    fig3 = go.Figure()

    positions = {
        "Cell A": (0, 1),
        "Cell B": (1.5, 0),
        "Cell C": (3, 1)
    }

    # Network connections
    fig3.add_trace(go.Scatter(
        x=[0, 1.5, None, 1.5, 3],
        y=[1, 0, None, 0, 1],
        mode="lines",
        line=dict(
            color="#298bb5",
            width=3,
            dash="dot"
        ),
        hoverinfo="skip",
        showlegend=False
    ))

    for _, cell in df.iterrows():

        x, y = positions[cell["Cell"]]

        color = {
            "Healthy": "#32d69a",
            "Warning": "#f5c45c",
            "Congested": "#ff6478"
        }[cell["Status"]]

        fig3.add_trace(go.Scatter(
            x=[x],
            y=[y],
            mode="markers+text",
            text=[
                f"{cell['Cell']}<br>"
                f"{cell['Users']} Users"
            ],
            textposition="bottom center",
            marker=dict(
                size=45,
                color=color,
                line=dict(
                    color="#eaf5ff",
                    width=2
                )
            ),
            name=cell["Cell"],
            hovertemplate=(
                f"{cell['Cell']}<br>"
                f"Users: {cell['Users']}<br>"
                f"Status: {cell['Status']}<extra></extra>"
            )
        ))

    fig3.update_layout(
        height=340,
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font_color="#dce7f5",
        xaxis=dict(visible=False, range=[-0.5, 3.5]),
        yaxis=dict(visible=False, range=[-0.3, 1.8]),
        showlegend=False,
        margin=dict(l=10, r=10, t=20, b=50)
    )

    st.plotly_chart(
        fig3,
        use_container_width=True,
        config={"displayModeBar": False}
    )


with topology_right:

    st.markdown("""
    <div class="panel">
        <div class="panel-title">Network Health Summary</div>
        <div class="panel-subtitle">Current cell distribution</div>
    </div>
    """, unsafe_allow_html=True)

    st.write("")

    st.metric("Healthy Cells", healthy_count)
    st.metric("Warning Cells", warning_count)
    st.metric("Congested Cells", congested_count)

    st.markdown("""
    <div class="panel">
        <div class="panel-title">Network Architecture</div>
        <div class="panel-subtitle">
            Three interconnected simulated 5G small cells.
        </div>
        <br>
        <div class="cell-caption">
            ● Cell A &nbsp; ● Cell B &nbsp; ● Cell C
        </div>
    </div>
    """, unsafe_allow_html=True)


# =====================================================
# SELF HEALING CENTER
# =====================================================

section("06 / Autonomous Self-Healing", "Congestion detection and capacity-aware recovery")

recovery_left, recovery_right = st.columns([1, 1.5])

with recovery_left:

    st.markdown("""
    <div class="panel">
        <div class="panel-title">⚡ Recovery Controller</div>
        <div class="panel-subtitle">
            Execute the simplified autonomous recovery algorithm.
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.write("")

    congested_cells = healer.detect_congestion()

    if congested_cells:
        st.error(
            "Congestion detected: " + ", ".join(congested_cells)
        )
    else:
        st.success("No congested cells detected.")

    if st.button(
        "EXECUTE SELF-HEALING RECOVERY",
        type="primary",
        use_container_width=True
    ):

        before = simulator.get_network_status()

        logs = healer.recover_network()

        after = simulator.get_network_status()

        st.session_state.logs = logs

        st.session_state.history.append({
            "Before": before.to_dict("records"),
            "After": after.to_dict("records")
        })

        st.rerun()


with recovery_right:

    st.markdown("""
    <div class="panel">
        <div class="panel-title">Recovery Event Monitor</div>
        <div class="panel-subtitle">
            Events generated by the recovery controller.
        </div>
    </div>
    """, unsafe_allow_html=True)

    if st.session_state.logs:

        for log in st.session_state.logs:

            st.markdown(
                f'<div class="log-entry">› {log}</div>',
                unsafe_allow_html=True
            )

    else:

        st.info(
            "Awaiting recovery events. "
            "Execute the recovery controller to begin."
        )


# =====================================================
# RECOVERY PERFORMANCE
# =====================================================

if st.session_state.history:

    section(
        "07 / Recovery Performance",
        "Comparison of cell utilization before and after recovery"
    )

    latest = st.session_state.history[-1]

    before = pd.DataFrame(latest["Before"])
    after = pd.DataFrame(latest["After"])

    comparison = pd.DataFrame({
        "Cell": before["Cell"],
        "Before Recovery": before["Utilization (%)"],
        "After Recovery": after["Utilization (%)"]
    })

    fig4 = px.bar(
        comparison,
        x="Cell",
        y=["Before Recovery", "After Recovery"],
        barmode="group",
        color_discrete_sequence=[
            "#ff6478",
            "#32d69a"
        ],
        title="Network Utilization Before vs After Recovery"
    )

    make_chart_layout(fig4)

    st.plotly_chart(
        fig4,
        use_container_width=True,
        config={"displayModeBar": False}
    )


# =====================================================
# FOOTER
# =====================================================

st.markdown("""
<div class="footer">
    5G SMARTHEAL &nbsp; • &nbsp; NETWORK INTELLIGENCE PLATFORM
    <br><br>
    ACADEMIC RESEARCH PROTOTYPE · SIMULATED NETWORK ENVIRONMENT
    <br>
    Not connected to live 5G infrastructure.
</div>
""", unsafe_allow_html=True)
