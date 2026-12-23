import io
import json
import zipfile
from datetime import datetime
from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(
    page_title="STRUCTURA-AI | Engineering Intelligence",
    page_icon="🏗️",
    layout="wide",
    initial_sidebar_state="expanded",
)

NAVY = "#101C2C"
NAVY2 = "#1B3045"
TEAL = "#55D6BE"
AMBER = "#E6A85C"
BG = "#F3F6F9"

st.markdown("""
<style>
.stApp { background: #F3F6F9; }
[data-testid="stSidebar"] { background: #101C2C; }
[data-testid="stSidebar"] * { color: #EAF1F7; }
[data-testid="stSidebar"] [data-testid="stRadio"] label { color: #EAF1F7; }
.hero {
    background: linear-gradient(120deg,#101C2C,#173B45);
    padding: 28px 32px; border-radius: 16px; color: white;
    margin-bottom: 20px;
}
.hero h1 { color: white; margin: 0; font-size: 2.15rem; }
.hero p { color: #C5D5E2; margin: 8px 0 0 0; }
.metric-card {
    background: white; border: 1px solid #DFE6ED;
    border-radius: 13px; padding: 17px 19px;
}
.metric-label { color: #64748B; font-size: .85rem; }
.metric-value { color: #101C2C; font-size: 1.8rem; font-weight: 750; }
.metric-note { color: #64748B; font-size: .78rem; margin-top: 3px; }
.section-note { color: #64748B; font-size: .88rem; }
div.stButton > button[kind="primary"] {
    background: #173B45; border-color: #173B45;
}
</style>
""", unsafe_allow_html=True)

ROOT = Path(__file__).resolve().parent
DATA_DIR = ROOT / "data"
DATA_DIR.mkdir(exist_ok=True)

DECISIONS = [
    ("Steel chord and collector stiffness", "OPEN"),
    ("Deck selection by zone", "OPEN"),
    ("Canonical load lineage and factor basis", "OPEN"),
    ("Q4 material stiffness inputs", "OPEN"),
    ("Pier spring model", "OPEN"),
    ("Mesh convergence", "OPEN"),
    ("Quarter-point shear recovery", "OPEN"),
    ("Serviceability acceptance", "OPEN"),
    ("Independent displacement benchmark", "PARTIAL"),
]

def metric_card(label, value, note=""):
    st.markdown(
        f'<div class="metric-card"><div class="metric-label">{label}</div>'
        f'<div class="metric-value">{value}</div>'
        f'<div class="metric-note">{note}</div></div>',
        unsafe_allow_html=True,
    )

def csv_bytes(df):
    return df.to_csv(index=False).encode("utf-8")

def json_bytes(obj):
    return json.dumps(obj, indent=2, default=str).encode("utf-8")

def evidence_files():
    files = []
    for folder in [DATA_DIR, ROOT / "evidence", ROOT / "reports"]:
        if folder.exists():
            files.extend(p for p in folder.rglob("*") if p.is_file())
    return files

def make_zip(uploaded):
    buffer = io.BytesIO()
    with zipfile.ZipFile(buffer, "w", zipfile.ZIP_DEFLATED) as archive:
        for item in uploaded:
            archive.writestr(item.name, item.getvalue())
    buffer.seek(0)
    return buffer.getvalue()

def make_pdf(title, body):
    try:
        from reportlab.lib.pagesizes import A4
        from reportlab.lib.styles import getSampleStyleSheet
        from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
        from reportlab.lib.units import mm
        from xml.sax.saxutils import escape

        buffer = io.BytesIO()
        doc = SimpleDocTemplate(
            buffer, pagesize=A4,
            rightMargin=18*mm, leftMargin=18*mm,
            topMargin=18*mm, bottomMargin=18*mm
        )
        styles = getSampleStyleSheet()
        story = [
            Paragraph("STRUCTURA-AI", styles["Title"]),
            Paragraph(escape(title), styles["Heading2"]),
            Spacer(1, 8),
        ]
        for line in body.splitlines():
            if line.strip():
                story.append(Paragraph(escape(line), styles["BodyText"]))
                story.append(Spacer(1, 5))
        doc.build(story)
        return buffer.getvalue()
    except ImportError:
        return None

st.sidebar.markdown("## 🏗️ STRUCTURA-AI")
st.sidebar.caption("PHYSICAL ENGINEERING INTELLIGENCE")
st.sidebar.divider()

pages = [
    "Command Center",
    "Structural Calculator",
    "Evidence Explorer",
    "Decision Register",
    "AI Benchmark Lab",
    "Report Studio",
]
page = st.sidebar.radio("WORKSPACE", pages, label_visibility="visible")

st.sidebar.divider()
st.sidebar.markdown("**PROJECT STATUS**")
st.sidebar.warning("Preliminary — engineering validation open")
st.sidebar.caption("PLE official benchmark: Pending")
st.sidebar.caption(f"Dashboard updated: {datetime.now():%d %b %Y}")

# ---------------- COMMAND CENTER ----------------
if page == "Command Center":
    st.markdown("""
    <div class="hero">
      <h1>STRUCTURA-AI</h1>
      <p>Engineering Intelligence · Computational Research · Evidence-Based Verification</p>
    </div>
    """, unsafe_allow_html=True)

    st.subheader("Engineering research overview")
    st.caption("Research status based on the recorded Phase 5 assessment.")

    cols = st.columns(4)
    with cols[0]:
        metric_card("Evidence records", "96", "Consolidated Phase 1–5 inventory")
    with cols[1]:
        metric_card("Open decisions", "8", "Require engineering resolution")
    with cols[2]:
        metric_card("Partial decisions", "1", "Independent displacement benchmark")
    with cols[3]:
        metric_card("PLE score", "Pending", "No official measured result yet")

    st.markdown("")
    left, right = st.columns([1.4, 1])
    with left:
        st.subheader("Research validation")
        st.warning("PRELIMINARY — ENGINEERING VALIDATION OPEN")
        st.write(
            "Computational workflows and evidence audits have been completed. "
            "The results have not established an approved structural design."
        )
        st.metric(
            "Aggregate W-line reaction difference",
            "6.237432%",
            "Above the 5% screening criterion",
            delta_color="inverse",
        )
        st.progress(4 / 9, text="Engineering decision register: 1 partial, 8 open")
    with right:
        st.subheader("Research scope")
        st.markdown("""
        - Wind diaphragm shear analysis
        - Q4 finite-element modeling
        - Displacement and reaction checks
        - Mesh and transformation verification
        - Evidence consolidation
        - Engineering decision tracking
        """)

    st.subheader("Validation priorities")
    priorities = pd.DataFrame([
        ("Load lineage and factors", "Open", "High"),
        ("Material and deck properties", "Open", "High"),
        ("Pier spring model", "Open", "High"),
        ("Mesh convergence", "Open", "High"),
        ("Serviceability acceptance", "Open", "High"),
        ("Independent displacement benchmark", "Partial", "Medium"),
    ], columns=["Validation item", "Status", "Priority"])
    st.dataframe(priorities, hide_index=True, use_container_width=True)

    st.info(
        "Research dashboard only. Results are preliminary computational evidence, "
        "not construction documents, certified designs, or professional approval."
    )

# ---------------- STRUCTURAL CALCULATOR ----------------
elif page == "Structural Calculator":
    st.title("Structural Calculator")
    st.caption("Interactive axial stress calculation — simplified educational tool.")

    a, b = st.columns(2)
    with a:
        load = st.number_input("Axial load (kN)", min_value=0.0, value=200.0, step=10.0)
        area = st.number_input("Cross-sectional area (mm²)", min_value=0.1, value=10000.0)
    with b:
        factor = st.number_input("Load multiplier", min_value=0.0, value=1.0, step=0.1)
        allowable = st.number_input("Reference stress (MPa)", min_value=0.0, value=20.0)

    applied_load = load * factor
    stress = applied_load * 1000 / area
    c1, c2, c3 = st.columns(3)
    with c1:
        metric_card("Factored load", f"{applied_load:,.2f} kN")
    with c2:
        metric_card("Axial stress", f"{stress:,.3f} MPa")
    with c3:
        metric_card("Reference ratio", f"{stress / allowable:.3f}" if allowable else "N/A")

    st.subheader("Calculation trace")
    trace = (
        f"Input load = {load:.3f} kN\n"
        f"Load multiplier = {factor:.3f}\n"
        f"Factored load = {applied_load:.3f} kN\n"
        f"Area = {area:.3f} mm²\n"
        f"Stress = (P × 1000) / A = {stress:.5f} MPa"
    )
    st.code(trace)
    st.download_button(
        "⬇ Download calculation",
        trace,
        file_name="structura_axial_calculation.txt",
        mime="text/plain",
        use_container_width=True,
    )

    if allowable > 0:
        st.subheader("Stress versus reference value")
        plot_df = pd.DataFrame({
            "Category": ["Calculated stress", "User-entered reference"],
            "Stress (MPa)": [stress, allowable],
        })
        fig = px.bar(
            plot_df, x="Category", y="Stress (MPa)",
            color="Category", title="Axial stress comparison"
        )
        fig.update_layout(showlegend=False)
        st.plotly_chart(fig, use_container_width=True)

    st.warning(
        "This calculator does not assess buckling, eccentricity, bending, "
        "connections, material resistance, load combinations, or code compliance."
    )


# ---------------- EVIDENCE EXPLORER ----------------
elif page == "Evidence Explorer":
    st.title("Evidence Explorer")
    st.caption(
        "Browse the downloaded Phase 1–5 evidence, inspect actual CSV measurements, "
        "generate engineering plots, and download the source data."
    )

    st.info(
        "Research status: PRELIMINARY — ENGINEERING VALIDATION OPEN. "
        "Plots and statistics are exploratory evidence, not engineering approval."
    )

    phase_names = {
        "Phase 1 — Direct Wind": 1,
        "Phase 2 — Torsion": 2,
        "Phase 3 — Mesh Analysis": 3,
        "Phase 4 — Engineering Checks": 4,
        "Phase 5 — Final Assessment": 5,
    }

    selected_phase = st.selectbox(
        "1. Select evidence phase",
        list(phase_names.keys()),
        key="evidence_phase_selector",
    )

    phase_number = phase_names[selected_phase]
    output_dir = (
        DATA_DIR
        / f"phase{phase_number}"
        / "structura-ai-repo"
        / "outputs"
    )

    if not output_dir.exists():
        st.warning(f"No downloaded output folder was found for {selected_phase}.")
        st.caption(f"Expected folder: {output_dir}")
    else:
        phase_files = sorted(
            [p for p in output_dir.rglob("*") if p.is_file()],
            key=lambda p: str(p).lower(),
        )

        csv_files = [p for p in phase_files if p.suffix.lower() == ".csv"]

        st.subheader("Phase evidence inventory")
        c1, c2, c3 = st.columns(3)
        c1.metric("Files in phase output", len(phase_files))
        c2.metric("CSV evidence files", len(csv_files))
        c3.metric(
            "Total file size",
            f"{sum(p.stat().st_size for p in phase_files) / (1024 * 1024):.2f} MB",
        )

        if csv_files:
            relative_csv = {
                str(p.relative_to(output_dir)): p for p in csv_files
            }

            selected_csv_name = st.selectbox(
                "2. Select an evidence CSV",
                list(relative_csv.keys()),
                key=f"evidence_csv_phase_{phase_number}",
            )
            csv_path = relative_csv[selected_csv_name]

            st.markdown(f"**Selected file:** `{selected_csv_name}`")

            try:
                df = pd.read_csv(csv_path)
            except Exception as exc:
                st.error(f"Could not read this CSV: {exc}")
                df = None

            if df is not None:
                st.subheader("CSV data table")

                numeric_columns = df.select_dtypes(include="number").columns.tolist()
                total_missing = int(df.isna().sum().sum())

                m1, m2, m3, m4 = st.columns(4)
                m1.metric("Rows", f"{len(df):,}")
                m2.metric("Columns", f"{len(df.columns):,}")
                m3.metric("Numerical columns", len(numeric_columns))
                m4.metric("Missing values", f"{total_missing:,}")

                with st.expander("Actual CSV column names", expanded=True):
                    st.write(list(df.columns))

                st.markdown("**Search the full CSV table**")

                search_key = f"csv_search_{phase_number}_{selected_csv_name}"
                search_col, clear_col = st.columns([5, 1])

                with clear_col:
                    if st.button(
                        "Clear Search",
                        key=f"clear_{phase_number}_{selected_csv_name}",
                        use_container_width=True,
                    ):
                        st.session_state[search_key] = ""

                with search_col:
                    search_text = st.text_input(
                        "Search across all columns",
                        placeholder="Enter a node, wall line, value, or other text...",
                        key=search_key,
                    )
                filtered_df = df
                if search_text.strip():
                    mask = df.astype(str).apply(
                        lambda col: col.str.contains(
                            search_text.strip(),
                            case=False,
                            regex=False,
                            na=False,
                        )
                    ).any(axis=1)
                    filtered_df = df.loc[mask]

                st.caption(
                    f"Showing {len(filtered_df):,} of {len(df):,} rows. "
                    "Use the table's scroll bars to inspect all displayed columns and rows."
                )

                st.dataframe(
                    filtered_df,
                    use_container_width=True,
                    hide_index=True,
                    height=480,
                )

                st.download_button(
                    "Download original CSV",
                    data=csv_path.read_bytes(),
                    file_name=csv_path.name,
                    mime="text/csv",
                    key=f"download_original_{phase_number}_{selected_csv_name}",
                )

                st.download_button(
                    "Download currently displayed table",
                    data=filtered_df.to_csv(index=False).encode("utf-8"),
                    file_name=f"{csv_path.stem}_filtered.csv",
                    mime="text/csv",
                    key=f"download_filtered_{phase_number}_{selected_csv_name}",
                )

                if numeric_columns:
                    st.subheader("Numerical summary")
                    summary = (
                        df[numeric_columns]
                        .describe()
                        .T
                        .rename(
                            columns={
                                "count": "Count",
                                "mean": "Mean",
                                "std": "Standard deviation",
                                "min": "Minimum",
                                "25%": "25th percentile",
                                "50%": "Median",
                                "75%": "75th percentile",
                                "max": "Maximum",
                            }
                        )
                    )
                    st.dataframe(
                        summary,
                        use_container_width=True,
                    )

                    st.download_button(
                        "Download numerical summary CSV",
                        data=summary.to_csv().encode("utf-8"),
                        file_name=f"{csv_path.stem}_numerical_summary.csv",
                        mime="text/csv",
                        key=f"download_summary_{phase_number}_{selected_csv_name}",
                    )
                else:
                    st.info(
                        "This CSV has no columns recognized as numerical. "
                        "The original table is still available for inspection and download."
                    )

                # ------------------------------------------------
                # ENGINEERING PLOT BUILDER
                # ------------------------------------------------
                st.divider()
                st.subheader("Engineering plot builder")
                st.caption(
                    "Choose the engineering purpose and map the plot to the actual "
                    "columns in this CSV. No measurements or column names are fabricated."
                )

                plot_purpose = st.selectbox(
                    "3. Choose plot purpose",
                    [
                        "Custom engineering plot",
                        "Nodal displacement",
                        "Reaction comparison",
                        "Mesh convergence",
                        "Equilibrium residual",
                        "Element stiffness comparison",
                    ],
                    key=f"plot_purpose_{phase_number}_{selected_csv_name}",
                )

                if len(df.columns) >= 1:
                    all_columns = df.columns.tolist()

                    # Choose an initial Y column from available numeric columns.
                    default_y = numeric_columns[0] if numeric_columns else all_columns[0]

                    x_col = st.selectbox(
                        "X-axis column",
                        all_columns,
                        key=f"x_axis_{phase_number}_{selected_csv_name}",
                    )

                    y_options = numeric_columns if numeric_columns else all_columns
                    y_default_index = (
                        y_options.index(default_y)
                        if default_y in y_options
                        else 0
                    )

                    y_col = st.selectbox(
                        "Y-axis column",
                        y_options,
                        index=y_default_index,
                        key=f"y_axis_{phase_number}_{selected_csv_name}",
                    )

                    chart_type = st.selectbox(
                        "Chart type",
                        ["Line", "Scatter", "Bar", "Histogram"],
                        key=f"chart_type_{phase_number}_{selected_csv_name}",
                    )

                    color_options = ["None"] + [
                        c for c in all_columns if c not in [x_col, y_col]
                    ]
                    color_col = st.selectbox(
                        "Optional grouping / series column",
                        color_options,
                        key=f"color_axis_{phase_number}_{selected_csv_name}",
                    )

                    purpose_titles = {
                        "Custom engineering plot": "Custom engineering plot",
                        "Nodal displacement": "Nodal displacement plot",
                        "Reaction comparison": "Reaction comparison plot",
                        "Mesh convergence": "Mesh convergence plot",
                        "Equilibrium residual": "Equilibrium residual plot",
                        "Element stiffness comparison": "Element stiffness comparison plot",
                    }

                    st.caption(
                        f"Plot category: {purpose_titles[plot_purpose]}. "
                        "Confirm that the selected columns represent the intended quantities."
                    )

                    plot_state_key = f"generated_plot_{phase_number}_{selected_csv_name}"

                    if st.button(
                        "Generate engineering plot",
                        key=f"generate_plot_{phase_number}_{selected_csv_name}",
                    ):
                        st.session_state.pop(plot_state_key, None)
                        try:
                            plot_df = df.copy()

                            # Preserve engineering mesh ordering when applicable.
                            if plot_purpose == "Mesh convergence":
                                mesh_labels = {"L1": 1, "L2": 2, "L3": 3}
                                observed = (
                                    plot_df[x_col]
                                    .dropna()
                                    .astype(str)
                                    .str.strip()
                                    .str.upper()
                                )
                                if observed.isin(mesh_labels).any():
                                    plot_df["_mesh_order"] = (
                                        plot_df[x_col]
                                        .astype(str)
                                        .str.strip()
                                        .str.upper()
                                        .map(mesh_labels)
                                    )
                                    plot_df = plot_df.sort_values(
                                        "_mesh_order", na_position="last"
                                    )

                            purpose_titles = {
                                "Custom engineering plot": "Custom engineering plot",
                                "Nodal displacement": "Nodal displacement plot",
                                "Reaction comparison": "Reaction comparison plot",
                                "Mesh convergence": "Mesh convergence plot",
                                "Equilibrium residual": "Equilibrium residual plot",
                                "Element stiffness comparison": "Element stiffness comparison plot",
                            }

                            if chart_type == "Histogram":
                                fig = px.histogram(
                                    plot_df,
                                    x=x_col,
                                    color=None if color_col == "None" else color_col,
                                    title=purpose_titles[plot_purpose],
                                )
                            elif chart_type == "Line":
                                fig = px.line(
                                    plot_df,
                                    x=x_col,
                                    y=y_col,
                                    color=None if color_col == "None" else color_col,
                                    markers=True,
                                    title=purpose_titles[plot_purpose],
                                )
                            elif chart_type == "Bar":
                                fig = px.bar(
                                    plot_df,
                                    x=x_col,
                                    y=y_col,
                                    color=None if color_col == "None" else color_col,
                                    title=purpose_titles[plot_purpose],
                                )
                            else:
                                fig = px.scatter(
                                    plot_df,
                                    x=x_col,
                                    y=y_col,
                                    color=None if color_col == "None" else color_col,
                                    title=purpose_titles[plot_purpose],
                                )

                            fig.update_layout(
                                xaxis_title=str(x_col),
                                yaxis_title=str(y_col) if chart_type != "Histogram" else "Count",
                                legend_title_text="" if color_col == "None" else str(color_col),
                            )

                            st.session_state[plot_state_key] = fig

                        except Exception as exc:
                            st.error(f"Could not generate this plot: {exc}")

                    # Redisplay the last generated chart after Streamlit reruns.
                    if plot_state_key in st.session_state:
                        saved_fig = st.session_state[plot_state_key]
                        st.plotly_chart(
                            saved_fig,
                            use_container_width=True,
                        )

                        st.download_button(
                            "Download interactive plot (HTML)",
                            data=saved_fig.to_html(
                                full_html=True,
                                include_plotlyjs=True,
                            ).encode("utf-8"),
                            file_name=f"{csv_path.stem}_{plot_purpose.lower().replace(' ', '_')}.html",
                            mime="text/html",
                            key=f"download_plot_{phase_number}_{selected_csv_name}",
                        )


        else:
            st.warning("No CSV files were found in this phase's outputs folder.")

        # --------------------------------------------------------
        # OTHER PHASE FILES
        # --------------------------------------------------------
        with st.expander("Other evidence files in this phase"):
            non_csv_files = [p for p in phase_files if p.suffix.lower() != ".csv"]
            if non_csv_files:
                for file_path in non_csv_files:
                    st.write(
                        f"`{file_path.relative_to(output_dir)}` "
                        f"— {file_path.stat().st_size:,} bytes"
                    )

                    if file_path.suffix.lower() in [".md", ".txt", ".json"]:
                        if st.button(
                            f"Preview {file_path.name}",
                            key=f"preview_{phase_number}_{file_path.name}",
                        ):
                            try:
                                st.code(
                                    file_path.read_text(
                                        encoding="utf-8",
                                        errors="replace",
                                    )[:20000],
                                    language=(
                                        "json"
                                        if file_path.suffix.lower() == ".json"
                                        else "text"
                                    ),
                                )
                            except Exception as exc:
                                st.error(str(exc))
            else:
                st.caption("No non-CSV files in this phase output folder.")

    # Supplementary upload area retained for user-provided evidence.
    st.divider()
    st.subheader("Supplementary evidence upload")
    uploaded_files = st.file_uploader(
        "Upload additional evidence files",
        type=["csv", "json", "txt", "md", "pdf", "xlsx"],
        accept_multiple_files=True,
        key="supplementary_evidence_upload",
    )

    if uploaded_files:
        for uploaded in uploaded_files:
            st.write(f"**{uploaded.name}** — {uploaded.size:,} bytes")
            if uploaded.name.lower().endswith(".csv"):
                try:
                    uploaded_df = pd.read_csv(uploaded)
                    st.dataframe(
                        uploaded_df,
                        use_container_width=True,
                        hide_index=True,
                    )
                except Exception as exc:
                    st.error(f"Could not preview uploaded CSV: {exc}")

# ---------------- DECISION REGISTER ----------------
elif page == "Decision Register":
    st.title("Engineering Decision Register")
    st.caption("Track engineering validation items. Edits are downloadable; they do not approve a design.")

    initial = pd.DataFrame(DECISIONS, columns=["Engineering decision", "Status"])
    if "decision_table" not in st.session_state:
        st.session_state.decision_table = initial.copy()

    current = st.session_state.decision_table.copy()
    counts = {
        "OPEN": int((current["Status"] == "OPEN").sum()),
        "PARTIAL": int((current["Status"] == "PARTIAL").sum()),
        "RESOLVED": int((current["Status"] == "RESOLVED").sum()),
        "ALL": len(current),
    }

    if "decision_filter" not in st.session_state:
        st.session_state.decision_filter = "ALL"

    st.markdown("### Filter by status")
    c1, c2, c3, c4, c5 = st.columns(5)
    filters = [
        (c1, "OPEN", "Open"),
        (c2, "PARTIAL", "Partial"),
        (c3, "RESOLVED", "Resolved"),
        (c4, "ALL", "All"),
    ]
    for col, key, label in filters:
        with col:
            if st.button(
                f"{label} ({counts[key]})",
                key=f"decision_filter_{key.lower()}",
                type="primary" if st.session_state.decision_filter == key else "secondary",
                use_container_width=True,
            ):
                st.session_state.decision_filter = key

    with c5:
        if st.button("Reset to Original", key="decision_reset", use_container_width=True):
            st.session_state.decision_table = initial.copy()
            st.session_state.decision_filter = "ALL"
            if "decision_editor_v2" in st.session_state:
                del st.session_state["decision_editor_v2"]
            st.rerun()

    current = st.session_state.decision_table.copy()
    selected_filter = st.session_state.decision_filter
    if selected_filter == "ALL":
        visible = current.copy()
    else:
        visible = current[current["Status"] == selected_filter].copy()

    st.caption(f"Showing {len(visible)} of {len(current)} decisions · Filter: {selected_filter}")
    if selected_filter == "ALL":
        edited = st.data_editor(
            visible,
            use_container_width=True,
            hide_index=True,
            num_rows="dynamic",
            column_config={
                "Status": st.column_config.SelectboxColumn(
                    "Status", options=["OPEN", "PARTIAL", "RESOLVED", "NOT APPLICABLE"]
                )
            },
            key="decision_editor_v2",
        )
        st.session_state.decision_table = edited.copy()
    else:
        st.dataframe(visible, use_container_width=True, hide_index=True)

    complete = st.session_state.decision_table.copy()
    st.markdown("### Current register summary")
    m1, m2, m3, m4 = st.columns(4)
    m1.metric("Open", int((complete["Status"] == "OPEN").sum()))
    m2.metric("Partial", int((complete["Status"] == "PARTIAL").sum()))
    m3.metric("Resolved", int((complete["Status"] == "RESOLVED").sum()))
    m4.metric("Total decisions", len(complete))

    st.download_button(
        "⬇ Export complete decision register (CSV)",
        csv_bytes(complete),
        file_name="structura_engineering_decisions.csv",
        mime="text/csv",
        use_container_width=True,
    )
    st.download_button(
        "⬇ Export complete decision register (JSON)",
        json_bytes(complete.to_dict(orient="records")),
        file_name="structura_engineering_decisions.json",
        mime="application/json",
        use_container_width=True,
    )
    st.warning(
        "Changing a status here updates this dashboard session and its exports only. "
        "It does not alter the source research register or constitute engineering sign-off."
    )

# ---------------- AI BENCHMARK LAB ----------------
elif page == "AI Benchmark Lab":
    st.title("AI Benchmark Laboratory")
    st.caption("PLE benchmark tracking and model comparison.")

    st.info(
        "Official PLE benchmark results are pending. No model accuracy, score, "
        "or cost is inferred or fabricated."
    )

    benchmark_file = st.file_uploader(
        "Import actual benchmark results (CSV)",
        type=["csv"],
        key="benchmark_upload",
    )
    if benchmark_file:
        try:
            df = pd.read_csv(benchmark_file)
            st.success("Benchmark file loaded.")
            st.dataframe(df, use_container_width=True)
            st.download_button(
                "Download imported results",
                csv_bytes(df),
                file_name="structura_benchmark_results.csv",
                mime="text/csv",
            )
            numeric = df.select_dtypes(include="number").columns.tolist()
            if numeric:
                metric = st.selectbox("Numeric metric to visualize", numeric)
                if "model" in [c.lower() for c in df.columns]:
                    model_col = next(c for c in df.columns if c.lower() == "model")
                    fig = px.bar(df, x=model_col, y=metric, title=metric + " by model")
                    st.plotly_chart(fig, use_container_width=True)
        except Exception as exc:
            st.error(f"Could not read benchmark CSV: {exc}")

    st.subheader("Required benchmark comparison fields")
    st.dataframe(pd.DataFrame(columns=[
        "model", "tasks_completed", "tasks_total", "accuracy",
        "runtime_seconds", "cost_usd", "run_id"
    ]), use_container_width=True)
    st.caption(
        "Populate this comparison using actual evaluation output from the official runner. "
        "Do not treat the blank template as measured results."
    )

# ---------------- REPORT STUDIO ----------------
elif page == "Report Studio":
    st.title("Report Studio")
    st.caption("Build, preview, and export a structured engineering research report.")

    title = st.text_input(
        "Report title",
        "STRUCTURA-AI Preliminary Research Status",
    )

    st.markdown("### Report sections")
    st.caption("Select the sections to include in the preview and downloads.")

    c1, c2 = st.columns(2)
    with c1:
        include_overview = st.checkbox("Project Overview", value=True)
        include_phases = st.checkbox("Computational Phase Results", value=True)
        include_findings = st.checkbox("Recorded Phase 5 Findings", value=True)
    with c2:
        include_decisions = st.checkbox("Engineering Decision Register", value=True)
        include_limitations = st.checkbox("Limitations and Disclaimer", value=True)
        include_notes = st.checkbox("Additional Report Notes", value=True)

    notes = st.text_area(
        "Additional report notes",
        "This report summarizes computational research status. "
        "It is not an approved structural design.",
        height=100,
        disabled=not include_notes,
    )

    generated = datetime.now()
    status = "PRELIMINARY — ENGINEERING VALIDATION OPEN"

    open_count = sum(1 for _, s in DECISIONS if s == "OPEN")
    partial_count = sum(1 for _, s in DECISIONS if s == "PARTIAL")
    resolved_count = sum(1 for _, s in DECISIONS if s == "RESOLVED")

    report = [
        "# STRUCTURA-AI — ENGINEERING RESEARCH REPORT",
        "",
        f"**Report:** {title}",
        f"**Generated:** {generated:%Y-%m-%d %H:%M:%S}",
        f"**Overall Status:** {status}",
        "",
        "---",
        "",
        "## 1. Executive Summary",
        "",
        "STRUCTURA-AI is a computational engineering research project "
        "focused on structural analysis, evidence consolidation, and "
        "independent verification.",
        "",
        f"**Current project status: {status}.**",
        "",
    ]

    included = ["Executive Summary"]

    if include_overview:
        included.append("Project Overview")
        report += [
            "## 2. Project Overview",
            "",
            "- **Project:** Northern Divide Data Campus",
            "- **Risk Category:** III",
            "- **Exposure Category:** C",
            "- **Governing action:** Wind",
            "- **Research status:** Preliminary",
            "- **Engineering validation:** Open",
            "- **Official PLE benchmark:** Pending",
            "",
        ]

    if include_phases:
        included.append("Computational Phase Results")
        report += [
            "## 3. Computational Phase Results",
            "",
            "| Phase | Computational Status | Engineering Status |",
            "|---|---|---|",
            "| Phase 1 — Direct Wind | COMPLETE | OPEN |",
            "| Phase 2 — Torsion | COMPLETE | OPEN |",
            "| Phase 3 — Mesh Analysis | COMPLETE | OPEN |",
            "| Phase 4 — Engineering Checks | COMPLETE | OPEN |",
            "| Phase 5 — Final Assessment | COMPLETE | OPEN |",
            "",
            "Computational completion does not constitute engineering approval.",
            "",
        ]

    if include_findings:
        included.append("Recorded Phase 5 Findings")
        report += [
            "## 4. Recorded Phase 5 Findings",
            "",
            "- **Evidence consolidated:** 96 files across Phases 1–4.",
            "- **W07 Phase 3 L2 maximum displacement:** 0.0893278854 in at node 10.",
            "- **W07 Phase 4 independent L3 maximum displacement:** 0.1026577887 in at node 17.",
            "- **Aggregate W-line reaction difference:** 6.237432%.",
            "- **Screening criterion:** 5%.",
            "- **Independent displacement comparison:** PARTIAL.",
            "",
            "The L2 and L3 displacement results use different mesh levels "
            "and are not a direct like-for-like comparison. The aggregate "
            "reaction difference exceeds the 5% screening criterion.",
            "",
        ]

    if include_decisions:
        included.append("Engineering Decision Register")
        report += [
            "## 5. Engineering Decision Register",
            "",
            f"**Status totals:** {open_count} OPEN · {partial_count} PARTIAL · {resolved_count} RESOLVED",
            "",
            "| Engineering Decision | Status |",
            "|---|---|",
        ]
        for name, decision_status in DECISIONS:
            report.append(f"| {name} | {decision_status} |")
        report.append("")

    if include_limitations:
        included.append("Limitations and Disclaimer")
        open_items = [name for name, s in DECISIONS if s == "OPEN"]
        partial_items = [name for name, s in DECISIONS if s == "PARTIAL"]

        report += [
            "## 6. Outstanding Validation Items",
            "",
        ]
        report += [f"- {item}" for item in open_items]
        if partial_items:
            report += ["", "**PARTIAL validation:**"]
            report += [f"- {item}" for item in partial_items]

        report += [
            "",
            "## 7. Limitations and Disclaimer",
            "",
            "- Steel bar areas remain unassigned.",
            "- Deck selection by zone remains unresolved.",
            "- Canonical load lineage and factor basis remain unresolved.",
            "- Q4 material stiffness inputs require validation.",
            "- Pier spring model approval remains open.",
            "- Mesh convergence and quarter-point shear recovery remain open.",
            "- Serviceability acceptance remains open.",
            "",
            "**This is preliminary computational research evidence. It is not "
            "an approved structural design, construction document, certification, "
            "or professional engineering approval.**",
            "",
        ]

    if include_notes:
        included.append("Additional Report Notes")
        report += [
            "## 8. Additional Report Notes",
            "",
            notes.strip() if notes.strip() else "No additional notes supplied.",
            "",
        ]

    report_text = "\n".join(report).strip() + "\n"

    st.divider()
    st.markdown("### Live report preview")
    st.caption(
        f"{len(included)} sections included · {len(report_text):,} characters"
    )

    with st.container(border=True):
        st.markdown(report_text)

    with st.expander("View raw Markdown source"):
        st.code(report_text, language="markdown")

    st.divider()
    st.markdown("### Export report")
    st.caption("All formats use the same content shown in the preview.")

    a, b, c = st.columns(3)
    with a:
        st.download_button(
            "⬇ Download Markdown",
            report_text,
            file_name="STRUCTURA_AI_research_report.md",
            mime="text/markdown",
            type="primary",
            use_container_width=True,
        )
    with b:
        st.download_button(
            "⬇ Download JSON",
            json_bytes({
                "title": title,
                "generated": generated.isoformat(),
                "status": status,
                "included_sections": included,
                "report_text": report_text,
            }),
            file_name="STRUCTURA_AI_research_report.json",
            mime="application/json",
            use_container_width=True,
        )
    with c:
        pdf = make_pdf(title, report_text)
        if pdf:
            st.download_button(
                "⬇ Download PDF",
                pdf,
                file_name="STRUCTURA_AI_research_report.pdf",
                mime="application/pdf",
                use_container_width=True,
            )
        else:
            st.warning("Install reportlab to enable PDF generation.")

    st.caption(
        "Generated reports are preliminary research summaries, "
        "not engineering certifications."
    )

st.divider()
st.caption(
    f"STRUCTURA-AI Engineering Intelligence Platform · "
    f"Research demonstration · {datetime.now():%Y}"
)
