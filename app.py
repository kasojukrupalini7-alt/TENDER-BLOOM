import streamlit as st
import pandas as pd
from datetime import date

st.set_page_config(page_title="TENDER BLOOM", page_icon="🏛️", layout="wide")

st.markdown("""
<style>
.stApp { background: #F7F8F6; }
h1, h2, h3 { color: #172B3A; }
[data-testid="stSidebar"] { background: #172B3A; }
[data-testid="stSidebar"] * { color: white; }
div.stButton > button, div.stFormSubmitButton > button {
    background: #287A61; color: white; border-radius: 8px; border: none;
}
div.stButton > button:hover, div.stFormSubmitButton > button:hover { background: #1D5D49; color: white; }
div[data-testid="stMetric"] { background: white; padding: 16px; border-radius: 10px; border: 1px solid #E5E9E7; }
</style>
""", unsafe_allow_html=True)

if "tenders" not in st.session_state:
    st.session_state.tenders = [
        {"Tender ID": "TB-2026-001", "Title": "Road Construction and Maintenance", "Department": "Public Works", "Location": "Telangana", "Estimated Value": "₹25 Lakhs", "Deadline": "30 December 2026", "Status": "Open"},
        {"Tender ID": "TB-2026-002", "Title": "Government School Building Repairs", "Department": "Education", "Location": "Andhra Pradesh", "Estimated Value": "₹15 Lakhs", "Deadline": "5 January 2027", "Status": "Open"},
        {"Tender ID": "TB-2026-003", "Title": "Hospital Medical Equipment Supply", "Department": "Health", "Location": "Hyderabad", "Estimated Value": "₹10 Lakhs", "Deadline": "12 January 2027", "Status": "Open"},
        {"Tender ID": "TB-2026-004", "Title": "Government Office IT Equipment", "Department": "Information Technology", "Location": "Telangana", "Estimated Value": "₹20 Lakhs", "Deadline": "20 January 2027", "Status": "Open"},
    ]
if "saved" not in st.session_state:
    st.session_state.saved = []

st.sidebar.title("🏛️ TENDER BLOOM")
st.sidebar.caption("Tender Intelligence Platform")
role = st.sidebar.selectbox("Choose dashboard", ["Home", "Business / Contractor", "Government Official"])
st.sidebar.divider()
st.sidebar.info("Prototype only. Sample tender records and simulated AI outputs are clearly identified.")

st.markdown("# 🏛️ TENDER BLOOM")
st.markdown("**Discover opportunities. Simplify procurement. Build with confidence.**")
st.caption("An AI-assisted government tender discovery and procurement management platform.")
st.divider()

if role == "Home":
    st.title("Welcome to TENDER BLOOM")
    st.write("A single platform designed to make government tender discovery, bid preparation and procurement management easier for businesses and public departments.")
    left, right = st.columns(2)
    with left:
        st.subheader("🏢 For Businesses & Contractors")
        st.write("Find relevant tenders, review eligibility requirements, organise documents and prepare stronger bids.")
        st.info("Select Business / Contractor in the sidebar to explore this dashboard.")
    with right:
        st.subheader("🏛️ For Government Officials")
        st.write("Create tender notices, review submissions, compare bids and monitor procurement activities.")
        st.info("Select Government Official in the sidebar to explore this dashboard.")
    st.divider()
    st.subheader("Platform highlights")
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Sample Tenders", len(st.session_state.tenders))
    c2.metric("User Dashboards", "2")
    c3.metric("Tender Search", "Available")
    c4.metric("AI Assistance", "Demo")
    st.caption("All records shown in this prototype are illustrative sample data, not live government tender listings.")

elif role == "Business / Contractor":
    st.title("🏢 Business / Contractor Dashboard")
    st.caption("Discover tenders and organise your bid preparation.")
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Available Tenders", len([t for t in st.session_state.tenders if t["Status"] == "Open"]))
    c2.metric("Saved Tenders", len(st.session_state.saved))
    c3.metric("Applications", "3")
    c4.metric("Document Readiness", "75%")
    st.divider()
    st.subheader("🔎 Find Government Tenders")
    q1, q2 = st.columns(2)
    with q1:
        keyword = st.text_input("Search by keyword, department or location")
    with q2:
        department_filter = st.selectbox("Filter by department", ["All Departments", "Public Works", "Education", "Health", "Information Technology"])
    filtered = [t for t in st.session_state.tenders if keyword.lower() in str(t).lower() and (department_filter == "All Departments" or t["Department"] == department_filter)]
    if not filtered:
        st.warning("No matching sample tenders found. Try another search.")
    for tender in filtered:
        with st.container(border=True):
            st.subheader(tender["Title"])
            a, b, c = st.columns(3)
            a.write(f"**Tender ID:** {tender['Tender ID']}\n\n**Department:** {tender['Department']}")
            b.write(f"**Location:** {tender['Location']}\n\n**Estimated value:** {tender['Estimated Value']}")
            c.write(f"**Deadline:** {tender['Deadline']}\n\n**Status:** {tender['Status']}")
            if st.button("Save Tender", key=f"save_{tender['Tender ID']}"):
                if tender["Tender ID"] not in st.session_state.saved:
                    st.session_state.saved.append(tender["Tender ID"])
                st.success("Tender saved to your shortlist.")
    st.divider()
    st.subheader("📄 Tender Document Analyzer – Demo")
    uploaded = st.file_uploader("Upload a tender document (PDF)", type=["pdf"])
    if uploaded:
        st.success(f"{uploaded.name} uploaded.")
        st.info("Demo limitation: the file is uploaded in this session, but PDF text extraction and automated analysis are not connected yet.")
    st.subheader("✅ Eligibility Checklist – Demo")
    st.write("Use this checklist to review common bid requirements. Actual requirements vary by tender.")
    for item in ["Business registration documents", "Required experience and work completion certificates", "Financial statements and turnover proof", "Tax registration and statutory certificates", "Tender fee / EMD details checked", "Technical and financial bid formats prepared"]:
        st.checkbox(item, key=f"elig_{item}")
    st.divider()
    st.subheader("🤖 AI Tender Assistant – Simulated")
    question = st.text_input("Ask a tender-related question", placeholder="Example: What should I check before submitting a bid?")
    if st.button("Ask Tender Assistant") and question:
        st.info("Simulated response: Review the eligibility criteria, scope of work, technical specifications, experience requirements, EMD, required certificates and submission deadline. Confirm every point against the original official tender document.")
    st.subheader("My Saved Tenders")
    if st.session_state.saved:
        st.write(", ".join(st.session_state.saved))
    else:
        st.caption("You have not saved any tenders yet.")

elif role == "Government Official":
    st.title("🏛️ Government Official Dashboard")
    st.caption("Manage tender notices and review procurement activity.")
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Published Tenders", len(st.session_state.tenders))
    c2.metric("Received Bids", "28")
    c3.metric("Under Review", "8")
    c4.metric("Ongoing Projects", "6")
    st.divider()
    st.subheader("📝 Create a Tender Notice – Demo")
    with st.form("tender_form"):
        title = st.text_input("Tender title")
        department = st.selectbox("Department", ["Public Works", "Education", "Health", "Information Technology", "Other"])
        location = st.text_input("Project location")
        value = st.text_input("Estimated tender value", placeholder="Example: ₹12 Lakhs")
        deadline = st.date_input("Submission deadline", min_value=date.today())
        scope = st.text_area("Brief scope of work")
        submitted = st.form_submit_button("Publish Demo Tender")
        if submitted:
            if title.strip() and location.strip() and value.strip():
                new_id = f"TB-DEMO-{len(st.session_state.tenders) + 1:03d}"
                st.session_state.tenders.append({"Tender ID": new_id, "Title": title.strip(), "Department": department, "Location": location.strip(), "Estimated Value": value.strip(), "Deadline": deadline.strftime("%d %B %Y"), "Status": "Open"})
                st.success("Demo tender added to the sample tender list.")
                if scope.strip():
                    st.caption("Scope recorded for this session: " + scope.strip())
            else:
                st.warning("Please enter the tender title, location and estimated value.")
    st.divider()
    st.subheader("📊 Bid Comparison – Fictional Sample")
    bids = pd.DataFrame([
        {"Bidder": "ABC Constructions", "Quoted Price": "₹20 Lakhs", "Documents": "Complete", "Experience": "5 years", "Review": "Eligible for detailed review"},
        {"Bidder": "XYZ Builders", "Quoted Price": "₹22 Lakhs", "Documents": "Pending", "Experience": "3 years", "Review": "Documents to be verified"},
        {"Bidder": "Metro Infra", "Quoted Price": "₹21 Lakhs", "Documents": "Complete", "Experience": "7 years", "Review": "Eligible for detailed review"},
    ])
    st.dataframe(bids, use_container_width=True, hide_index=True)
    st.warning("This comparison is fictional and indicative only. Authorised officials must verify original documents and follow applicable procurement rules before making decisions.")
    st.divider()
    st.subheader("Tender Monitoring")
    st.dataframe(pd.DataFrame(st.session_state.tenders), use_container_width=True, hide_index=True)

st.divider()
st.markdown("<center><b>🏛️ TENDER BLOOM</b> | Discover opportunities. Simplify procurement.</center>", unsafe_allow_html=True)
st.caption("Prototype demonstration • Fictional sample data • Simulated AI • No live government integration")
