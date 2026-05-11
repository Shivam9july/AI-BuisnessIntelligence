AI Business Intelligence is a Python-based business analytics dashboard that helps users explore sales data, monitor KPIs, visualize trends, and generate AI-powered executive reports.

The project uses Streamlit for the dashboard, MySQL for data storage, Pandas and Matplotlib for analysis and visualization, and Google Gemini AI for generating professional business reports.

## Features

- Interactive BI dashboard
- Sales, profit, average order, and units sold KPIs
- Region, product, channel, and date filters
- Revenue trend visualization
- Segment-wise sales analysis
- Stored AI insights display
- Searchable sales records
- Filtered CSV export
- Gemini-powered executive report generation
- MySQL database setup with demo sales data

## Tech Stack

- Python
- Streamlit
- MySQL
- Pandas
- Matplotlib
- Google Gemini AI
- Faker

## Project Structure

```text
AI Business Intelligence/
│
├── app.py                 # Main Streamlit dashboard
├── ai.py                  # Gemini AI report generation logic
├── create_ai_bi_db.py      # MySQL database and demo data setup
├── .env                  # Environment variables
└── README.md
Installation
Clone the repository:
bash

git clone https://github.com/your-username/ai-business-intelligence.git
cd ai-business-intelligence
Install required dependencies:
bash

pip install streamlit pandas matplotlib mysql-connector-python google-generativeai faker python-dotenv
Configure environment variables in .env:
env

DB_HOST=localhost
DB_USER=root
DB_PASSWORD=your_mysql_password
DB_NAME=ai_bi_reports
GEMINI_API_KEY=your_gemini_api_key
Database Setup
Run the database setup script:

bash

python create_ai_bi_db.py
This will create the MySQL database, required tables, and seed demo sales data.

Run the App
Start the Streamlit dashboard:

bash

streamlit run app.py
Then open the local URL shown in the terminal.

AI Report Generation
The AI Report Studio allows users to select a time range and generate a structured executive business report using Gemini AI.

Generated reports include:

Executive Summary
Key Insights
Trends
Risks
Opportunities
Actionable Recommendations
Security Note
Do not commit API keys, database passwords, or .env files to GitHub. Use environment variables to keep credentials secure.

Author
Shivam Maurya




Important: before uploading to GitHub, remove the Gemini API key from `ai.py` and load it from `.env` instead.




12:19 AM
PROJECT NOT WORKING AFTER DEPLOYMENT
12:41 AM


Worked for 47s
I fixed the main deployment blockers.

Changed:

ai.py now reads GEMINI_API_KEY from environment variables or Streamlit secrets.
app.py now reads database config from deployment secrets.
If MySQL is not available after deployment, the app opens with demo data instead of crashing.
Added requirements.txt so deployment installs the needed packages.
Added .gitignore to keep .env, secrets, and cache files out of GitHub.
I also checked the files with:

bash

python -m py_compile ai.py app.py create_ai_bi_db.py
No syntax errors.

For Streamlit deployment, add these in App settings → Secrets:

toml

GEMINI_API_KEY = "your_gemini_api_key"

DB_HOST = "your_database_host"
DB_USER = "your_database_user"
DB_PASSWORD = "your_database_password"
DB_NAME = "ai_bi_reports"
If you do not have an online MySQL database, the deployed app will now still run using demo data.

Important: the old Gemini API key was visible in your code. Revoke/regenerate that key before pushing to GitHub.

4 files changed
+157
-38
Undo

Review

ai.py
+31
-13

app.py
+115
-25

.gitignore
+4
-0

requirements.txt
+7
-0





12:41 AM
HOW TO DEPLOY FROM HERE
12:47 AM


Use Streamlit Community Cloud. It is the easiest path for this project.

1. Push Project To GitHub
In this folder, run:

bash

git init
git add .
git commit -m "Initial AI BI dashboard"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git
git push -u origin main
Replace YOUR_USERNAME and YOUR_REPO_NAME.

2. Go To Streamlit Cloud
Open:

text


https://share.streamlit.io
Then:

Sign in with GitHub
Click New app
Select your GitHub repository
Branch: main
Main file path: app.py
Click Deploy
3. Add Secrets
In Streamlit app settings, open Secrets and add:

toml

GEMINI_API_KEY = "your_gemini_api_key"

DB_HOST = "your_mysql_host"
DB_USER = "your_mysql_user"
DB_PASSWORD = "your_mysql_password"
DB_NAME = "ai_bi_reports"
If you do not have an online MySQL database, you can add only:

toml

GEMINI_API_KEY = "your_gemini_api_key"
Your app will still run with demo data.

4. Make Sure These Files Exist
You should have:

text


app.py
ai.py
create_ai_bi_db.py
requirements.txt
.gitignore
You already have requirements.txt now, so Streamlit should install dependencies automatically.

5. Deploy Command
For Streamlit Cloud, you do not need to run a command. Just set the main file as:

text


app.py
