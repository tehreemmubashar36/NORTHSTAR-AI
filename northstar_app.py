import asyncio
import uuid

import streamlit as st
from langgraph.types import Command

from graph.workflow import build_graph


# ==================================================
# NORTHSTAR | PAGE CONFIGURATION
# ==================================================

st.set_page_config(
    page_title="NORTHSTAR | Intelligent Travel Systems",
    page_icon="🧭",
    layout="wide",
    initial_sidebar_state="expanded",
)


# ==================================================
# NORTHSTAR | VISUAL IDENTITY
# ==================================================

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Manrope:wght@400;500;600;700;800&display=swap');

:root {
    --ns-bg: #071321;
    --ns-sidebar: #091A2B;
    --ns-panel: #0D2033;
    --ns-panel-2: #122A42;
    --ns-panel-3: #183650;
    --ns-blue: #78A9D3;
    --ns-blue-light: #B5D3EF;
    --ns-text: #E8F0F8;
    --ns-muted: #91A8BE;
    --ns-border: #29445F;
    --ns-green: #70C2A2;
    --ns-red: #D77F8C;
}

.stApp {
    background:
        radial-gradient(ellipse at 85% 0%, rgba(42, 91, 132, .20), transparent 34%),
        linear-gradient(145deg, #071321 0%, #09192A 55%, #0B1D30 100%);
    color: var(--ns-text);
    font-family: 'DM Sans', sans-serif;
}

.block-container {
    max-width: 1500px;
    padding: 1.5rem 3rem 3rem;
}

h1, h2, h3, h4 {
    font-family: 'Manrope', sans-serif !important;
    color: var(--ns-text) !important;
    letter-spacing: -.5px;
}

p, label, li {
    color: var(--ns-text);
    font-family: 'DM Sans', sans-serif;
}

[data-testid="stCaptionContainer"] {
    color: var(--ns-muted) !important;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #091A2B 0%, #0B2034 100%);
    border-right: 1px solid var(--ns-border);
}
[data-testid="stSidebar"] .block-container {
    padding: 1.8rem 1.15rem;
}

/* New brand and page composition */
.ns-topbar {
    display: flex;
    align-items: center;
    justify-content: space-between;
    padding: 5px 0 22px;
    border-bottom: 1px solid rgba(91, 130, 164, .28);
    margin-bottom: 25px;
}
.ns-logo {
    font-family: 'Manrope', sans-serif;
    font-weight: 800;
    font-size: 1.45rem;
    letter-spacing: 3.5px;
    color: #C2DCF3;
}
.ns-logo-sub {
    color: #829DB7;
    font-size: .62rem;
    letter-spacing: 2.3px;
    margin-top: 2px;
}
.ns-status {
    color: #9FC6E8;
    font-size: .68rem;
    font-weight: 700;
    letter-spacing: 1.7px;
    text-align: right;
}
.ns-status-sub {
    color: #8199B0;
    font-size: .72rem;
    margin-top: 4px;
    text-align: right;
}
.ns-hero {
    position: relative;
    overflow: hidden;
    background: linear-gradient(112deg, #102B45 0%, #0D2238 56%, #163752 100%);
    border: 1px solid #31516E;
    border-radius: 19px;
    padding: 36px 40px;
    margin: 0 0 28px;
}
.ns-hero:after {
    content: "N";
    position: absolute;
    right: 35px;
    top: -68px;
    font-family: 'Manrope', sans-serif;
    font-size: 18rem;
    line-height: 1;
    font-weight: 800;
    color: rgba(157, 194, 226, .045);
    pointer-events: none;
}
.ns-eyebrow {
    color: #8FB9DE;
    font-size: .68rem;
    font-weight: 700;
    letter-spacing: 2.8px;
    margin-bottom: 13px;
}
.ns-hero-title {
    color: #F0F6FC;
    font-family: 'Manrope', sans-serif;
    font-size: clamp(2rem, 4vw, 3.25rem);
    font-weight: 800;
    letter-spacing: -1.8px;
    line-height: 1.12;
}
.ns-hero-copy {
    color: #ADC2D6;
    font-size: .96rem;
    line-height: 1.8;
    max-width: 670px;
    margin-top: 14px;
}
.ns-kicker {
    color: #8FB9DE;
    font-size: .68rem;
    font-weight: 700;
    letter-spacing: 2px;
    text-transform: uppercase;
    margin-bottom: 7px;
}
.ns-panel {
    background: linear-gradient(145deg, rgba(18, 42, 66, .96), rgba(12, 31, 49, .96));
    border: 1px solid var(--ns-border);
    border-radius: 14px;
    padding: 20px;
}
.ns-side-note {
    color: #9CB2C7;
    font-size: .86rem;
    line-height: 1.7;
}
.ns-number {
    color: #B9D8F3;
    font-family: 'Manrope', sans-serif;
    font-size: 1.7rem;
    font-weight: 800;
}
.ns-footer {
    color: #718BA4;
    font-size: .68rem;
    letter-spacing: 2px;
    text-align: center;
    padding: 18px 0 5px;
}

/* Forms and controls */
[data-testid="stForm"] {
    background: rgba(13, 32, 51, .92);
    border: 1px solid var(--ns-border);
    border-radius: 15px;
    padding: 23px 24px;
}
.stTextInput input,
.stNumberInput input,
.stTextArea textarea {
    background: #091A2B !important;
    color: var(--ns-text) !important;
    border: 1px solid #35536F !important;
    border-radius: 8px !important;
}
.stTextInput input:focus,
.stNumberInput input:focus,
.stTextArea textarea:focus {
    border-color: var(--ns-blue) !important;
    box-shadow: 0 0 0 1px var(--ns-blue) !important;
}
.stSelectbox div[data-baseweb="select"] > div {
    background: #091A2B;
    border-color: #35536F;
    color: var(--ns-text);
    border-radius: 8px;
}
.stButton > button,
.stFormSubmitButton > button {
    background: linear-gradient(120deg, #315F88, #477DA9);
    color: #FFFFFF !important;
    border: 1px solid #6598C2;
    border-radius: 8px;
    min-height: 43px;
    font-weight: 700;
    letter-spacing: .35px;
    transition: all .18s ease;
}
.stButton > button:hover,
.stFormSubmitButton > button:hover {
    background: linear-gradient(120deg, #477DA9, #6095C0);
    border-color: #B2D3F0;
    transform: translateY(-1px);
}

/* Result cards, tabs, expanders */
[data-testid="stMetric"] {
    background: linear-gradient(145deg, #122A42, #10243A);
    border: 1px solid #304D69;
    border-radius: 12px;
    padding: 17px;
}
[data-testid="stMetricValue"] {
    color: #B9D8F3 !important;
}
[data-testid="stMetricLabel"] {
    color: #9CB2C7 !important;
}
[data-testid="stExpander"] {
    background: rgba(13, 32, 51, .86);
    border: 1px solid var(--ns-border);
    border-radius: 10px;
}
.stTabs [data-baseweb="tab-list"] {
    gap: 7px;
    border-bottom: 1px solid var(--ns-border);
}
.stTabs [data-baseweb="tab"] {
    background: #10243A;
    color: #9CB2C7;
    border-radius: 7px 7px 0 0;
    padding: 10px 15px;
}
.stTabs [aria-selected="true"] {
    background: #193650 !important;
    color: #C2DDF5 !important;
    border-bottom: 2px solid #83B5DF;
}
[data-testid="stAlert"] {
    border-radius: 9px;
}
[data-testid="stJson"] {
    background: #091A2B;
    border: 1px solid var(--ns-border);
    border-radius: 9px;
}
hr {
    border-color: #29445F !important;
}
footer {
    visibility: hidden;
}
::-webkit-scrollbar { width: 8px; }
::-webkit-scrollbar-track { background: #071321; }
::-webkit-scrollbar-thumb { background: #35536F; border-radius: 8px; }
::-webkit-scrollbar-thumb:hover { background: #6598C2; }

@media (max-width: 850px) {
    .block-container { padding: 1rem; }
    .ns-hero { padding: 25px; }
    .ns-hero:after { display: none; }
}
</style>
""", unsafe_allow_html=True)


# ==================================================
# TEXT NORMALIZATION
# ==================================================

def readable_text(value):
    """Convert LangChain content blocks into readable Markdown."""
    if isinstance(value, str):
        return value

    if isinstance(value, list):
        parts = []
        for item in value:
            if isinstance(item, dict):
                if item.get("type") == "text":
                    parts.append(str(item.get("text", "")))
            elif isinstance(item, str):
                parts.append(item)
        return "\n\n".join(part for part in parts if part)

    if isinstance(value, dict):
        if "text" in value:
            return str(value["text"])

    return str(value) if value is not None else ""


# ==================================================
# NORTHSTAR HEADER
# ==================================================

st.markdown("""
<div class="ns-topbar">
    <div>
        <div class="ns-logo">NORTHSTAR</div>
        <div class="ns-logo-sub">INTELLIGENT TRAVEL SYSTEMS</div>
    </div>
    <div>
        <div class="ns-status">● INTELLIGENCE SYSTEM ONLINE</div>
        <div class="ns-status-sub">MULTI-AGENT PLANNING ENVIRONMENT</div>
    </div>
</div>

<div class="ns-hero">
    <div class="ns-eyebrow">A MORE INTELLIGENT WAY TO EXPLORE</div>
    <div class="ns-hero-title">Go beyond the<br>usual itinerary.</div>
    <div class="ns-hero-copy">
        Coordinate specialist AI agents, destination intelligence and
        structured travel research to shape a journey around your plans.
    </div>
</div>
""", unsafe_allow_html=True)

st.markdown("### Journey planning")
st.caption("Define your travel requirements. NORTHSTAR will coordinate the planning workflow.")


# ==================================================
# SIDEBAR
# ==================================================

with st.sidebar:
    st.markdown("""
    <div class="ns-logo">NORTHSTAR</div>
    <div class="ns-logo-sub">TRAVEL INTELLIGENCE</div>
    """, unsafe_allow_html=True)

    st.write("")
    st.caption("SYSTEM OVERVIEW")
    st.markdown("**Planning architecture**")
    st.success("01  ·  LangGraph agents")
    st.success("02  ·  MCP tool integration")
    st.success("03  ·  Supervisor coordination")
    st.success("04  ·  Safety guardrails")
    st.success("05  ·  Human review")
    st.info("06  ·  Memory & observability")

    st.divider()
    st.caption("INTELLIGENCE ENGINE")
    st.caption("Gemini  ·  LangGraph  ·  MCP")
    st.markdown(
        "<div style='color:#718BA4;font-size:.65rem;"
        "letter-spacing:1.5px;margin-top:22px;'>"
        "NORTHSTAR SYSTEMS</div>",
        unsafe_allow_html=True,
    )


# ==================================================
# LANGGRAPH WORKFLOW
# ==================================================

@st.cache_resource
def get_workflow():
    return build_graph()


# ==================================================
# SESSION STATE
# ==================================================

defaults = {
    "pending_review": False,
    "review_thread_id": None,
    "review_original": "",
    "review_data": {},
    "completed_result": None,
}

for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value


# ==================================================
# TRAVEL INPUT FORM
# ==================================================

form_col, info_col = st.columns([1.65, 0.85], gap="large")

with form_col:
    st.markdown('<div class="ns-kicker">01 / Trip configuration</div>', unsafe_allow_html=True)
    st.markdown("### Tell us about your journey")

    with st.form("travel_planning_form"):
        col1, col2 = st.columns(2)

        with col1:
            destination = st.text_input(
                "Destination",
                placeholder="e.g. Istanbul",
            )
            departure_city = st.text_input(
                "Departure City",
                placeholder="e.g. Islamabad",
            )
            days = st.number_input(
                "Trip Duration (Days)",
                min_value=1,
                max_value=90,
                value=5,
            )

        with col2:
            total_budget = st.number_input(
                "Total Travel Budget (USD)",
                min_value=1.0,
                value=1000.0,
                step=100.0,
            )
            travelers = st.number_input(
                "Number of Travelers",
                min_value=1,
                max_value=30,
                value=2,
            )
            travel_style = st.selectbox(
                "Travel Style",
                [
                    "Cultural",
                    "Adventure",
                    "Luxury",
                    "Budget",
                    "Relaxation",
                    "Business",
                    "Family",
                ],
            )

        preferences = st.text_area(
            "Additional Preferences",
            placeholder="Historical places, local food, museums, shopping...",
            height=105,
        )

        submitted = st.form_submit_button(
            "GENERATE MY TRAVEL PLAN  →",
            use_container_width=True,
        )

with info_col:
    st.markdown('<div class="ns-kicker">02 / Planning intelligence</div>', unsafe_allow_html=True)
    st.markdown("""
    <div class="ns-panel">
        <div style="color:#B9D8F3;font-family:Manrope,sans-serif;
        font-size:1.05rem;font-weight:800;">A coordinated journey</div>
        <p class="ns-side-note">
            Your request is processed through specialist planning
            agents, supported by structured MCP travel tools.
        </p>
        <hr>
        <div class="ns-kicker">SPECIALIST AGENTS</div>
        <div class="ns-side-note">
            Destination intelligence<br>
            Accommodation planning<br>
            Transportation planning<br>
            Activities & experiences<br>
            Chief travel synthesis
        </div>
        <hr>
        <div class="ns-kicker">REVIEW BEFORE FINALIZATION</div>
        <p class="ns-side-note">
            You remain in control. Review the generated itinerary,
            make edits, and approve or reject it before final output.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.write("")
    st.markdown("""
    <div class="ns-panel">
        <div class="ns-kicker">SYSTEM CAPABILITIES</div>
        <div class="ns-number">05</div>
        <div class="ns-side-note">Specialist planning roles</div>
        <br>
        <div class="ns-number">03</div>
        <div class="ns-side-note">Integrated MCP travel tools</div>
    </div>
    """, unsafe_allow_html=True)


# ==================================================
# DISPLAY FINAL RESULTS
# ==================================================

def display_completed_result(result, request):

    if result.get("guardrail_status") == "blocked":
        st.error("Input Guardrail: Request blocked")
        st.warning(
            result.get(
                "guardrail_message",
                "Request failed validation.",
            )
        )
        return

    if result.get("approval_status") == "rejected":
        st.error("Human Review: Itinerary rejected.")
        st.warning(
            result.get(
                "approval_message",
                "Workflow stopped.",
            )
        )
        return

    if result.get("output_guardrail_status") == "warning":
        st.warning("Output Guardrail: Review the warnings below.")
        for warning in result.get("output_guardrail_warnings", []):
            st.write("- " + warning)
    else:
        st.success("Output Guardrail: Final report checks passed.")

    st.success("Travel planning workflow completed successfully!")

    st.markdown('<div class="ns-kicker">SUPERVISOR INTELLIGENCE</div>', unsafe_allow_html=True)
    with st.expander(
        "Chief Supervisor · Delegation & Execution Plan",
        expanded=True,
    ):
        st.markdown(
            readable_text(
                result.get(
                    "supervisor_result",
                    "No supervisor plan returned.",
                )
            )
        )

    st.divider()
    st.markdown('<div class="ns-kicker">CONNECTED TOOL INTELLIGENCE</div>', unsafe_allow_html=True)
    st.markdown("## MCP research results")

    mcp_col1, mcp_col2, mcp_col3 = st.columns(3)

    with mcp_col1:
        st.metric("MCP Tools", "3")
    with mcp_col2:
        st.metric("Travelers", request["travelers"])
    with mcp_col3:
        st.metric("Estimated Budget", f"${request['total_budget']:,.2f}")

    with st.expander("MCP Intelligence · Tool Results", expanded=True):
        st.subheader("Destination Guide")
        st.json(result.get("mcp_guide", {}))
        st.subheader("Budget Calculation")
        st.json(result.get("mcp_budget", {}))
        st.subheader("Packing Checklist")
        st.json(result.get("mcp_packing", {}))

    st.divider()
    st.markdown('<div class="ns-kicker">SPECIALIST OUTPUTS</div>', unsafe_allow_html=True)
    st.markdown("## Your travel intelligence")

    tab1, tab2, tab3, tab4, tab5 = st.tabs([
        "Final Itinerary",
        "Destination",
        "Accommodation",
        "Transportation",
        "Activities",
    ])

    with tab1:
        st.markdown("### Your personalized travel plan")
        st.markdown(
            readable_text(
                result.get(
                    "final_itinerary",
                    "No final itinerary was returned.",
                )
            )
        )

    with tab2:
        st.markdown("### Destination Intelligence")
        st.markdown(
            readable_text(result.get("destination_result", "No result returned."))
        )

    with tab3:
        st.markdown("### Accommodation Recommendations")
        st.markdown(
            readable_text(result.get("accommodation_result", "No result returned."))
        )

    with tab4:
        st.markdown("### Transportation Planning")
        st.markdown(
            readable_text(result.get("transportation_result", "No result returned."))
        )

    with tab5:
        st.markdown("### Activities and Experiences")
        st.markdown(
            readable_text(result.get("activities_result", "No result returned."))
        )

    st.divider()
    st.caption("NORTHSTAR · HUMAN-IN-THE-LOOP ARCHITECTURE")


# ==================================================
# EXECUTE MULTI-AGENT WORKFLOW
# ==================================================

if submitted:

    if not destination.strip():
        st.error("Please enter a destination.")
        st.stop()

    daily_budget = total_budget / (days * travelers)

    request = {
        "destination": destination.strip(),
        "departure_city": departure_city.strip(),
        "days": int(days),
        "duration": int(days),
        "trip_duration": int(days),
        "budget": float(total_budget),
        "total_budget": float(total_budget),
        "daily_budget_per_person": float(daily_budget),
        "travelers": int(travelers),
        "travel_style": travel_style,
        "preferences": preferences.strip(),
    }

    st.session_state.pending_review = False
    st.session_state.completed_result = None
    st.session_state.review_data = {}

    thread_id = uuid.uuid4().hex

    config = {
        "configurable": {
            "thread_id": thread_id
        }
    }

    st.divider()
    st.markdown('<div class="ns-kicker">03 / Agent execution</div>', unsafe_allow_html=True)
    st.markdown("## Coordinating your travel intelligence")

    try:
        with st.spinner(
            "NORTHSTAR agents are collaborating on your travel plan..."
        ):
            graph = get_workflow()
            result = asyncio.run(
                graph.ainvoke(
                    {"request": request},
                    config=config,
                )
            )

        if result.get("guardrail_status") == "blocked":
            st.error("Input Guardrail: Request blocked")
            st.warning(
                result.get(
                    "guardrail_message",
                    "Request failed validation.",
                )
            )

        elif result.get("__interrupt__"):
            interrupt_data = result["__interrupt__"][0].value

            original_itinerary = readable_text(
                interrupt_data.get("itinerary", "")
            )

            st.session_state.pending_review = True
            st.session_state.review_thread_id = thread_id
            st.session_state.review_original = original_itinerary

            st.session_state.review_data = {
                "request": request,
                "supervisor_result": result.get("supervisor_result", ""),
                "mcp_guide": result.get("mcp_guide", {}),
                "mcp_budget": result.get("mcp_budget", {}),
                "mcp_packing": result.get("mcp_packing", {}),
                "destination_result": result.get("destination_result", ""),
                "accommodation_result": result.get("accommodation_result", ""),
                "transportation_result": result.get("transportation_result", ""),
                "activities_result": result.get("activities_result", ""),
            }

            st.rerun()

        else:
            st.error("Workflow did not reach the human review checkpoint.")
            st.json(result)

    except Exception as error:
        st.error("The travel planning workflow encountered an error.")
        st.exception(error)


# ==================================================
# HUMAN-IN-THE-LOOP REVIEW WORKSPACE
# ==================================================

if st.session_state.pending_review:

    st.divider()

    st.markdown('<div class="ns-kicker">04 / Human decision required</div>', unsafe_allow_html=True)
    st.markdown("## Review your proposed journey")

    st.success("Your AI-generated itinerary is ready for your review.")

    st.markdown("""
    <div class="ns-panel">
        <div style="color:#B9D8F3;font-family:Manrope,sans-serif;
        font-size:1rem;font-weight:800;">Your decision matters</div>
        <p class="ns-side-note">
            Read the complete proposed itinerary below. You can edit
            the plan before approving it, or reject it to stop finalization.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("### Complete AI-generated itinerary")
    with st.container(border=True):
        st.markdown(st.session_state.review_original)

    st.divider()
    st.markdown("### Edit itinerary")

    edited_itinerary = st.text_area(
        "Modify the complete itinerary before approval:",
        value=st.session_state.review_original,
        height=600,
        key="human_review_editor",
    )

    st.caption("Your changes are submitted to LangGraph when you approve.")

    approve_col, reject_col = st.columns(2)

    with approve_col:
        approve = st.button(
            "APPROVE & FINALIZE",
            use_container_width=True,
        )

    with reject_col:
        reject = st.button(
            "REJECT ITINERARY",
            use_container_width=True,
        )

    if approve or reject:
        try:
            graph = get_workflow()

            config = {
                "configurable": {
                    "thread_id": st.session_state.review_thread_id
                }
            }

            if reject:
                decision = {
                    "action": "reject"
                }
            else:
                changed = (
                    edited_itinerary
                    != st.session_state.review_original
                )

                decision = {
                    "action": "edit" if changed else "approve",
                    "edited_itinerary": (
                        edited_itinerary if changed else None
                    ),
                }

            with st.spinner("Finalizing the NORTHSTAR workflow..."):
                final_result = asyncio.run(
                    graph.ainvoke(
                        Command(resume=decision),
                        config=config,
                    )
                )

            st.session_state.pending_review = False
            st.session_state.review_thread_id = None

            st.session_state.completed_result = {
                "result": final_result,
                "request": st.session_state.review_data["request"],
            }

            st.rerun()

        except Exception as error:
            st.error("Human review could not be processed.")
            st.exception(error)


# ==================================================
# FINAL APPROVED RESULTS
# ==================================================

if st.session_state.completed_result:

    completed = st.session_state.completed_result

    st.divider()
    st.markdown('<div class="ns-kicker">05 / Final travel report</div>', unsafe_allow_html=True)
    st.markdown("## Your finalized journey")

    display_completed_result(
        completed["result"],
        completed["request"],
    )


# ==================================================
# FOOTER
# ==================================================

st.markdown("""
<div class="ns-footer">
    NORTHSTAR &nbsp;·&nbsp; INTELLIGENT TRAVEL SYSTEMS
</div>
""", unsafe_allow_html=True)
