# Delhi Courts Cause List Downloader 🏛️

This Streamlit app downloads daily cause-list PDFs (judge-wise) for the 
New Delhi District Courts website.

## ⚙️ Setup Instructions

### 1️⃣ Open in VS Code
Create a folder named `Delhi_CauseList_Downloader` and add the 3 files:
- delhi_causelist_downloader.py
- requirements.txt
- README.txt

### 2️⃣ Create a virtual environment (recommended)
Run these commands:
> python -m venv venv

Then activate it:
> venv\Scripts\activate      (on Windows)
> source venv/bin/activate   (on macOS/Linux)

### 3️⃣ Install dependencies
> pip install -r requirements.txt

### 4️⃣ Run the app
> streamlit run delhi_causelist_downloader.py

### 5️⃣ Use the App
- Select a date
- Click “Fetch & Download All Judge PDFs”
- The PDFs will be saved in:
  delhi_cause_lists/YYYY-MM-DD/

Enjoy your automation 🚀
