import streamlit as st
import requests
from bs4 import BeautifulSoup
from datetime import date
from pathlib import Path
from tqdm import tqdm
import re

st.set_page_config(page_title="Delhi Courts Cause List Downloader", layout="centered")
st.title("🏛️ Delhi District Courts – Cause List Downloader")

BASE_URL = "https://newdelhi.dcourts.gov.in"
LIST_URL = "https://newdelhi.dcourts.gov.in/cause-list-%e2%81%84-daily-board/"

# Folder where PDFs will be saved
OUT_DIR = Path("delhi_cause_lists")
OUT_DIR.mkdir(exist_ok=True)

# --- Utility: download file with progress bar ---
def download_file(url, dest_folder):
    local_name = re.sub(r"[^a-zA-Z0-9_.-]", "_", url.split("/")[-1])
    dest = dest_folder / local_name

    with requests.get(url, stream=True) as r:
        r.raise_for_status()
        total = int(r.headers.get("content-length", 0))
        with open(dest, "wb") as f:
            for chunk in tqdm(r.iter_content(1024), total=total//1024, unit="KB"):
                f.write(chunk)
    return dest

# --- Fetch all cause list links for a given date ---
def fetch_cause_list_links(selected_date):
    """
    Scrapes the New Delhi District Courts cause list page
    for the selected date and returns all judge PDF links.
    """
    resp = requests.get(LIST_URL)
    soup = BeautifulSoup(resp.text, "html.parser")

    all_links = []
    for a in soup.find_all("a", href=True):
        href = a["href"]
        text = a.get_text(strip=True)

        # Match PDFs with the selected date in text or link
        if selected_date.strftime("%d.%m.%Y") in text or selected_date.strftime("%d.%m.%Y") in href:
            if href.lower().endswith(".pdf"):
                link = href if href.startswith("http") else BASE_URL + href
                all_links.append((text or link.split("/")[-1], link))

    return all_links

# --- Streamlit UI ---
selected_date = st.date_input("Select Cause List Date", value=date.today())

if st.button("Fetch & Download All Judge PDFs"):
    st.info("Fetching PDF links...")
    links = fetch_cause_list_links(selected_date)

    if not links:
        st.warning("No PDFs found for this date. Try another date.")
    else:
        folder_name = f"{selected_date.isoformat()}"
        dest_folder = OUT_DIR / folder_name
        dest_folder.mkdir(exist_ok=True)

        st.write(f"Found {len(links)} PDF(s). Downloading...")
        for title, url in links:
            st.write(f"📄 {title}")
            try:
                download_file(url, dest_folder)
            except Exception as e:
                st.error(f"Failed to download {url}: {e}")

        st.success(f"✅ All PDFs downloaded to: {dest_folder.resolve()}")
