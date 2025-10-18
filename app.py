import os
import requests
from bs4 import BeautifulSoup
import streamlit as st
from datetime import datetime
from urllib.parse import urljoin
from tqdm import tqdm

BASE_URL = "https://services.ecourts.gov.in/ecourtindia_v6/?p=cause_list/"

st.set_page_config(page_title="eCourts Cause List Downloader", layout="wide")
st.title("eCourts Cause List Downloader")

# -----------------------------
# Step 1: Select State
# -----------------------------
# Fetch state list dynamically from eCourts
@st.cache_data
def get_states():
    resp = requests.get(BASE_URL)
    soup = BeautifulSoup(resp.content, "html.parser")
    # Example: parse the state dropdown options
    states = [option.text.strip() for option in soup.find_all("option") if option.text.strip()]
    return states

states = get_states()
selected_state = st.selectbox("Select State", states)

# -----------------------------
# Step 2: Select District
# -----------------------------
# Fetch district list based on selected state
@st.cache_data
def get_districts(state):
    # Example placeholder: actual endpoint may require POST/GET with state param
    return ["District 1", "District 2"]  # Replace with real fetch

districts = get_districts(selected_state)
selected_district = st.selectbox("Select District", districts)

# -----------------------------
# Step 3: Select Court Complex
# -----------------------------
@st.cache_data
def get_court_complexes(state, district):
    return ["Complex A", "Complex B"]  # Replace with real fetch

complexes = get_court_complexes(selected_state, selected_district)
selected_complex = st.selectbox("Select Court Complex", complexes)

# -----------------------------
# Step 4: Select Court Name
# -----------------------------
@st.cache_data
def get_courts(state, district, complex_name):
    return ["Court 1", "Court 2"]  # Replace with real fetch

courts = get_courts(selected_state, selected_district, selected_complex)
selected_court = st.selectbox("Select Court", courts)

# -----------------------------
# Step 5: Select Date
# -----------------------------
selected_date = st.date_input("Select Date", datetime.today())
date_str = selected_date.strftime("%Y-%m-%d")

# -----------------------------
# Step 6: Download PDFs
# -----------------------------
SAVE_DIR = os.path.join("cause_lists", selected_state, selected_district, selected_complex, selected_court, date_str)
os.makedirs(SAVE_DIR, exist_ok=True)

if st.button("Download Cause List PDFs"):
    st.info("Fetching PDFs...")

    try:
        # Replace below with actual dynamic fetch based on selected court/date
        resp = requests.get(BASE_URL)
        soup = BeautifulSoup(resp.content, "html.parser")

        # Find all PDF links
        pdf_links = []
        for a in soup.find_all("a", href=True):
            href = a["href"]
            if href.lower().endswith(".pdf"):
                full_url = urljoin(BASE_URL, href)
                name = a.get_text(strip=True) or os.path.basename(href)
                pdf_links.append((name, full_url))

        if not pdf_links:
            st.warning("No PDFs found for this selection. Try another date or court.")
        else:
            st.success(f"Found {len(pdf_links)} PDFs. Downloading...")
            progress_bar = st.progress(0)
            for idx, (name, url) in enumerate(pdf_links, 1):
                try:
                    pdf_resp = requests.get(url)
                    pdf_resp.raise_for_status()
                    pdf_path = os.path.join(SAVE_DIR, f"{name}.pdf")
                    with open(pdf_path, "wb") as f:
                        f.write(pdf_resp.content)
                except Exception as e:
                    st.error(f"Failed to download {name}: {e}")
                progress_bar.progress(idx / len(pdf_links))
            st.success(f"All PDFs downloaded to {SAVE_DIR}")

    except Exception as e:
        st.error(f"Failed to fetch PDFs: {e}")
