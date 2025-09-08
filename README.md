# 🏠 Jiji Marketplace Scraper (Playwright + Python)

A **Playwright-based automation tool** to scrape property listings from [Jiji Kenya](https://jiji.co.ke/).  
This scraper handles **logins, filters, dynamic scrolling, and structured data export** to Excel, making data collection seamless and automated.

---

## ✨ Features

✅ Automated login with **saved session (`jiji_session.json`)**  
✅ **Dynamic scrolling** to load all listings  
✅ **Custom search & filters** (location, recency, etc.)  
✅ Extracts:  
  - Title  
  - Seller Name  
  - Price  
  - Phone Numbers  
  - Location  
  - Description  
  - Listing URL  
✅ Saves data as a **clean Excel file** in `data/`  
✅ Error handling for **timeouts and missing data**

---

## 📂 Project Structure

scraping_jiji_using_playwright/
│
├── jiji/
│ └── jiji_main.py # Core Playwright scraper
├── run_jiji.py # Runs scraper workflow
├── session_save.py # Manual login to save session
├── data/ # Folder for all scraped Excel files
│ └── jiji_leads3.xlsx # Sample output (ignored in Git)
├── requirements.txt # Dependencies
├── .gitignore # Files and folders to ignore
└── README.md # Documentation



---

## ⚙️ Setup

### 1. Clone the Repo

git clone https://github.com/<your-username>/jiji_scraper.git
cd jiji_scraper
2. Install Requirements
  
pip install -r requirements.txt
playwright install
▶️ Usage
Step 1: Save Your Login Session
bash
Copy code
python save_session.py
Logs you into Jiji manually.

Saves a session file jiji_session.json for future runs.

Step 2: Run the Scraper
bash
Copy code
python run.py
Performs search, applies filters, scrolls listings, and saves output to data/jiji_leads.xlsx.

Step 3: View Data
Open data/jiji_leads.xlsx in Excel or Google Sheets.

📸 Sample Output
Title	Seller Name	Price	Phone Number	Location	Link
2-Bedroom Apartment for Sale ...	John Doe	KSh 5,000,000	0712 345 678	Nairobi	https://jiji.co.ke/...

🔧 Tech Stack
Playwright (Python Sync API) – Browser automation

Pandas – Data handling

OpenPyXL – Excel export

🛡️ Notes
For educational use only.

Jiji’s structure may change, requiring script updates.

The scraper handles timeouts gracefully but may need tuning for large-scale crawls.

👨‍💻 Contributing
Contributions are welcome! Feel free to fork, modify, and submit pull requests.

