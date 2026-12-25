from __future__ import annotations
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

import numpy as np
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st
from sklearn.ensemble import RandomForestRegressor
from causalai.data_service import load_demo_dataset, prepare_uploaded_csv, profile_dataset, dataframe_sha256
from causalai.anomaly import run_isolation_forest
from causalai.reporting import build_report, report_json

st.set_page_config(page_title="CausalAI | Industrial Intelligence", page_icon="◈", layout="wide", initial_sidebar_state="expanded")

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Space+Grotesk:wght@500;600;700&display=swap');
:root{--ink:#17212b;--muted:#667482;--line:#dce3e8;--paper:#f5f7f8;--teal:#126b70;--soft:#eaf3f2}
html,body,[class*="css"]{font-family:'DM Sans',sans-serif;color:var(--ink)}
.stApp{background:var(--paper)}
[data-testid="stSidebar"]{background:#fff;border-right:1px solid var(--line)}
[data-testid="stSidebar"] *{color:#23313c}
.block-container{padding-top:1.8rem;max-width:1500px}
.hero{background:#fff;border:1px solid var(--line);padding:26px 30px;border-radius:16px;margin-bottom:18px}
.eyebrow{font-size:11px;font-weight:700;letter-spacing:.16em;text-transform:uppercase;color:var(--teal)}
.hero h1{font-family:'Space Grotesk',sans-serif;font-size:34px;letter-spacing:-1.2px;margin:6px 0 4px}
.hero p{color:var(--muted);margin:0;max-width:850px}
.metric{background:#fff;border:1px solid var(--line);border-radius:13px;padding:17px 18px;min-height:112px}
.metric-label{font-size:12px;color:var(--muted);font-weight:600;text-transform:uppercase;letter-spacing:.07em}
.metric-value{font-family:'Space Grotesk',sans-serif;font-size:29px;font-weight:700;margin-top:7px}
.metric-note{font-size:11px;color:var(--muted);margin-top:2px}
.panel{background:#fff;border:1px solid var(--line);border-radius:14px;padding:18px 20px}
.note{background:#fff8e9;border-left:3px solid #c58b2c;padding:12px 15px;border-radius:7px;color:#66502a;font-size:13px}
.small-muted{color:var(--muted);font-size:12px}
[data-testid="stDataFrame"]{border:1px solid var(--line);border-radius:10px}
.stButton>button,.stDownloadButton>button{border-radius:8px;border:1px solid #126b70;font-weight:600}
footer{visibility:hidden}
</style>
""", unsafe_allow_html=True)

if "dataset" not in st.session_state:
    st.session_state.dataset = load_demo_dataset(ROOT)
    st.session_state.dataset_name = "causal_industrial_demo.csv · included synthetic dataset"
    st.session_state.dataset_hash = dataframe_sha256(st.session_state.dataset)
if "analysis" not in st.session_state:
    st.session_state.analysis = None

with st.sidebar:
    st.markdown("<div style='font-family:Space Grotesk;font-size:22px;font-weight:700'>◈ CausalAI</div><div class='small-muted'>INDUSTRIAL CAUSAL INTELLIGENCE</div>", unsafe_allow_html=True)
    st.divider()
    page = st.radio("WORKSPACE", ["Overview", "Dataset Studio", "Anomaly Lab", "Relationship Explorer", "Scenario Lab", "Investigation Report", "Project Notes"], label_visibility="visible")
    st.divider()
    st.markdown("**ACTIVE DATASET**")
    st.caption(st.session_state.dataset_name)
    st.caption(f"{len(st.session_state.dataset):,} records · {st.session_state.dataset.shape[1]} fields")
    st.markdown("<div class='small-muted'>Research prototype · Local processing</div>", unsafe_allow_html=True)

frame = st.session_state.dataset
profile = profile_dataset(frame)


def hero(kicker, title, description):
    st.markdown(f"<div class='hero'><div class='eyebrow'>{kicker}</div><h1>{title}</h1><p>{description}</p></div>", unsafe_allow_html=True)


def metric(label, value, note):
    st.markdown(f"<div class='metric'><div class='metric-label'>{label}</div><div class='metric-value'>{value}</div><div class='metric-note'>{note}</div></div>", unsafe_allow_html=True)

if page == "Overview":
    hero("OPERATIONS INTELLIGENCE / 01", "Understand the signals behind machine behaviour.", "A research prototype for industrial data profiling, anomaly screening, relationship exploration and transparent investigation workflows.")
    if "synthetic" in st.session_state.dataset_name:
        st.markdown("<div class='note'><b>DEMO DATA:</b> The active dataset is synthetic. It is suitable for demonstrating the workflow, not for claiming real-world industrial performance.</div>", unsafe_allow_html=True)
    cols=st.columns(4)
    with cols[0]: metric("Observations", f"{profile['rows']:,}", "Rows in active dataset")
    with cols[1]: metric("Variables", profile["columns"], f"{profile['numeric_columns']} numeric fields")
    with cols[2]: metric("Missing cells", f"{profile['missing_cells']:,}", "Across all columns")
    with cols[3]: metric("Duplicate rows", f"{profile['duplicate_rows']:,}", "Exact duplicate records")
    st.markdown("### Investigation workspace")
    a,b=st.columns([1.3,1])
    with a:
        if "timestamp" in frame and "machine_temp_c" in frame:
            plot=px.line(frame,x="timestamp",y="machine_temp_c",title="Machine temperature · observed timeline",labels={"timestamp":"Time","machine_temp_c":"Temperature (°C)"})
            plot.update_layout(height=350,margin=dict(l=10,r=10,t=50,b=10),paper_bgcolor="white",plot_bgcolor="white")
            st.plotly_chart(plot,use_container_width=True)
        else:
            st.info("No timestamp and machine_temp_c pair found. Use Dataset Studio to inspect available fields.")
    with b:
        st.markdown("<div class='panel'><b>Workflow status</b><p class='small-muted'>Prototype modules available in this local build</p></div>",unsafe_allow_html=True)
        for name,desc in [("01 · Dataset Studio","Upload, inspect and validate a CSV."),("02 · Anomaly Lab","Run a reproducible Isolation Forest baseline."),("03 · Relationship Explorer","Inspect numerical associations without causal claims."),("04 · Scenario Lab","Explore model-based temperature scenarios."),("05 · Investigation Report","Export a structured analysis summary.")]:
            st.markdown(f"**{name}**  \n<span class='small-muted'>{desc}</span>",unsafe_allow_html=True)
            st.divider()
    st.markdown("### Recent data preview")
    st.dataframe(frame.head(8),use_container_width=True,hide_index=True)

elif page == "Dataset Studio":
    hero("DATA MANAGEMENT / 02","Dataset Studio","Bring an industrial CSV into the workspace, review its structure and inspect data-quality indicators before analysis.")
    upload=st.file_uploader("Upload a CSV dataset",type=["csv"],help="CSV processing is local to this application session.")
    c1,c2=st.columns([1,1])
    with c1:
        if st.button("Load included demo dataset",use_container_width=True):
            st.session_state.dataset=load_demo_dataset(ROOT); st.session_state.dataset_name="causal_industrial_demo.csv · included synthetic dataset"; st.session_state.dataset_hash=dataframe_sha256(st.session_state.dataset); st.session_state.analysis=None; st.rerun()
    with c2:
        if upload is not None and st.button("Use uploaded dataset",type="primary",use_container_width=True):
            try:
                new_frame=prepare_uploaded_csv(upload)
                st.session_state.dataset=new_frame; st.session_state.dataset_name=upload.name; st.session_state.dataset_hash=dataframe_sha256(new_frame); st.session_state.analysis=None; st.success("Dataset loaded into the current session."); st.rerun()
            except Exception as exc: st.error(f"Could not load CSV: {exc}")
    frame=st.session_state.dataset; profile=profile_dataset(frame)
    st.markdown("### Data quality summary")
    cols=st.columns(4)
    for col,label,value in zip(cols,["Rows","Columns","Missing cells","Duplicate rows"],[f"{profile['rows']:,}",profile['columns'],profile['missing_cells'],profile['duplicate_rows']]):
        with col: metric(label,value,"Current dataset")
    st.markdown("### Column inventory")
    inventory=pd.DataFrame({"column":frame.columns,"dtype":[str(t) for t in frame.dtypes],"missing":frame.isna().sum().values,"unique":frame.nunique(dropna=True).values})
    st.dataframe(inventory,use_container_width=True,hide_index=True)
    st.markdown("### Descriptive statistics")
    if not profile["summary"].empty: st.dataframe(profile["summary"].round(3),use_container_width=True)
    st.markdown("### Preview")
    st.dataframe(frame.head(30),use_container_width=True,hide_index=True)
    st.download_button("Download active dataset",frame.to_csv(index=False).encode(),file_name="causalai_active_dataset.csv",mime="text/csv")

elif page == "Anomaly Lab":
    hero("MODEL WORKBENCH / 03","Anomaly Lab","Screen unusual operating observations with a reproducible Isolation Forest baseline. An anomaly is a review signal, not a root-cause diagnosis.")
    frame=st.session_state.dataset
    c1,c2,c3=st.columns([1,1,1])
    with c1: contamination=st.slider("Expected anomaly fraction",0.01,0.20,0.04,0.01)
    with c2: seed=st.number_input("Random seed",min_value=0,max_value=999999,value=42,step=1)
    with c3: st.markdown("<div class='small-muted'>MODEL</div><b>Isolation Forest · 250 estimators</b>",unsafe_allow_html=True)
    if st.button("Run anomaly analysis",type="primary"):
        try:
            result,config=run_isolation_forest(frame,contamination,seed)
            st.session_state.analysis={"frame":result,"config":config}
            st.success("Anomaly analysis completed.")
        except Exception as exc: st.error(str(exc))
    analysis=st.session_state.analysis
    if analysis:
        result=analysis["frame"]; flagged=result[result.anomaly_flag==1]
        a,b,c=st.columns(3)
        with a: metric("Flagged observations",f"{len(flagged):,}","Model-identified outliers")
        with b: metric("Flag rate",f"{result.anomaly_flag.mean()*100:.2f}%","Depends on configured contamination")
        with c: metric("Features",len(analysis["config"]["features"]),"Numeric inputs used")
        if "timestamp" in result:
            ycol="anomaly_score"
            chart=px.scatter(result,x="timestamp",y=ycol,color=result.anomaly_flag.astype(str),color_discrete_map={"0":"#9aa7b2","1":"#c26b3f"},title="Anomaly score across observations",labels={"anomaly_flag":"Flag","timestamp":"Time","anomaly_score":"Anomaly score"})
            chart.update_layout(height=370,margin=dict(l=10,r=10,t=50,b=10),paper_bgcolor="white",plot_bgcolor="white")
            st.plotly_chart(chart,use_container_width=True)
        else:
            chart=px.histogram(result,x="anomaly_score",color=result.anomaly_flag.astype(str),nbins=35,title="Distribution of anomaly scores")
            st.plotly_chart(chart,use_container_width=True)
        st.markdown("### Flagged observations")
        st.dataframe(flagged.sort_values("anomaly_score",ascending=False).head(100),use_container_width=True,hide_index=True)
        st.download_button("Export scored dataset",result.to_csv(index=False).encode(),file_name="causalai_anomaly_results.csv",mime="text/csv")
        st.caption(f"Configuration: {analysis['config']}")
    else: st.info("Configure the model and select Run anomaly analysis to generate results.")

elif page == "Relationship Explorer":
    hero("EXPLORATORY ANALYSIS / 04","Relationship Explorer","Explore pairwise numerical associations and inspect the known synthetic mechanism. Association plots are descriptive and do not identify causal direction.")
    numeric=frame.select_dtypes(include="number")
    if numeric.shape[1]>=2:
        corr=numeric.corr(numeric_only=True)
        fig=px.imshow(corr,zmin=-1,zmax=1,color_continuous_scale="RdBu_r",text_auto=".2f",aspect="auto",title="Pearson correlation matrix")
        fig.update_layout(height=620,paper_bgcolor="white")
        st.plotly_chart(fig,use_container_width=True)
        cols=st.columns(2)
        with cols[0]: xcol=st.selectbox("X variable",numeric.columns,index=0)
        with cols[1]: ycol=st.selectbox("Y variable",numeric.columns,index=min(1,len(numeric.columns)-1))
        scatter=px.scatter(frame,x=xcol,y=ycol,opacity=.55,title=f"{xcol} vs {ycol}",trendline="ols" if len(frame)>2 else None)
        scatter.update_layout(height=400,paper_bgcolor="white",plot_bgcolor="white")
        st.plotly_chart(scatter,use_container_width=True)
    else: st.warning("At least two numeric columns are required to explore associations.")
    st.markdown("### Known synthetic mechanism")
    st.markdown("<div class='note'>This reference graph describes the synthetic data generator only. It is not inferred from the currently uploaded dataset and must not be presented as a discovered causal graph.</div>",unsafe_allow_html=True)
    dag=ROOT/"assets"/"diagrams"/"known_synthetic_dag.png"
    if dag.exists(): st.image(str(dag),caption="Known generating structure for the included synthetic demonstration dataset",use_container_width=True)

elif page == "Scenario Lab":
    hero("MODEL-BASED EXPLORATION / 05","Scenario Lab","Compare predicted machine temperature under alternative cooling-efficiency inputs using a transparent regression baseline.")
    required=["ambient_temp_c","load_ratio","maintenance_recent","cooling_efficiency","machine_temp_c"]
    if not all(c in frame.columns for c in required):
        st.warning("Scenario Lab requires these columns: "+", ".join(required))
    else:
        st.markdown("The model is fitted to the active dataset. This is a predictive scenario projection, not an identified causal effect.")
        baseline=frame[required].dropna()
        if len(baseline)<20: st.warning("At least 20 complete observations are recommended for this demonstration.")
        else:
            X=baseline[["ambient_temp_c","load_ratio","maintenance_recent","cooling_efficiency"]]; y=baseline.machine_temp_c
            model=RandomForestRegressor(n_estimators=180,min_samples_leaf=5,random_state=42,n_jobs=-1).fit(X,y)
            med=X.median().to_frame().T
            c1,c2=st.columns(2)
            with c1: cool_a=st.slider("Scenario A · cooling efficiency",0.1,1.0,0.55,0.01)
            with c2: cool_b=st.slider("Scenario B · cooling efficiency",0.1,1.0,0.85,0.01)
            sa=med.copy(); sb=med.copy(); sa["cooling_efficiency"]=cool_a; sb["cooling_efficiency"]=cool_b
            pa=float(model.predict(sa)[0]); pb=float(model.predict(sb)[0])
            a,b,c=st.columns(3)
            with a: metric("Scenario A",f"{pa:.2f} °C","Model prediction")
            with b: metric("Scenario B",f"{pb:.2f} °C","Model prediction")
            with c: metric("Predicted difference",f"{pa-pb:+.2f} °C","A minus B")
            st.dataframe(pd.DataFrame([{"scenario":"A","cooling_efficiency":cool_a,"predicted_temperature_c":pa},{"scenario":"B","cooling_efficiency":cool_b,"predicted_temperature_c":pb}]),use_container_width=True,hide_index=True)
            st.markdown("<div class='note'>Predictions are conditional on the fitted model and observed data distribution. They do not establish what would happen under a real intervention unless causal identification assumptions are justified.</div>",unsafe_allow_html=True)

elif page == "Investigation Report":
    hero("EVIDENCE & TRACEABILITY / 06","Investigation Report","Generate a structured, downloadable summary of the active dataset and the latest anomaly analysis.")
    analysis=st.session_state.analysis
    report_frame=analysis["frame"] if analysis else frame
    config=analysis["config"] if analysis else {"algorithm":"Not executed"}
    report=build_report(report_frame,st.session_state.dataset_name,st.session_state.dataset_hash,config)
    a,b=st.columns([1,1])
    with a: metric("Dataset rows",f"{len(report_frame):,}","Records included in report")
    with b: metric("Anomaly flags",report["analysis"]["anomaly_count"],"0 until anomaly analysis is run")
    st.markdown("### Report preview")
    st.json(report,expanded=True)
    st.download_button("Download investigation report · JSON",report_json(report),file_name="causalai_investigation_report.json",mime="application/json",type="primary")
    st.download_button("Download report summary · CSV",pd.DataFrame([{"dataset":st.session_state.dataset_name,"rows":len(report_frame),"anomaly_count":report["analysis"]["anomaly_count"],"anomaly_rate_pct":report["analysis"]["anomaly_rate_pct"],"dataset_sha256":st.session_state.dataset_hash}]).to_csv(index=False),file_name="causalai_report_summary.csv",mime="text/csv")

else:
    hero("PROJECT INFORMATION / 07","Research prototype, clearly bounded.","CausalAI brings together practical data exploration and baseline modelling while preserving the distinction between predictive signals and causal evidence.")
    st.markdown("### Available in this build")
    st.markdown("- CSV upload and local dataset inspection\n- Data quality profile and descriptive statistics\n- Isolation Forest anomaly screening\n- Correlation and bivariate relationship exploration\n- Known synthetic data-generating graph reference\n- Model-based temperature scenario comparison\n- JSON and CSV investigation exports")
    st.markdown("### Research capabilities not represented as completed services")
    st.markdown("- General-purpose PC / NOTEARS / PCMCI causal discovery pipeline\n- Identified treatment-effect estimation with adjustment diagnostics\n- Bootstrap graph stability and formal graph recovery evaluation\n- Multi-user authentication, persistent database and audit service\n- Real-time industrial streaming or machine-control integration")
    st.markdown("### Responsible-use boundary")
    st.markdown("CausalAI is a research and decision-support prototype. It does not control machinery, certify equipment safety or autonomously confirm physical root causes. Human review and independent validation are required before operational use.")
    st.markdown("### Dataset fingerprint")
    st.code(st.session_state.dataset_hash)

st.markdown("<div style='padding:22px 0 8px;color:#71808c;font-size:11px;border-top:1px solid #dce3e8;margin-top:30px'>CAUSALAI · RESEARCH PROTOTYPE · LOCAL SESSION PROCESSING · NOT AN INDUSTRIAL CONTROL SYSTEM</div>",unsafe_allow_html=True)
