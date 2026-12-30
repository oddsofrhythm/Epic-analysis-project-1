# Epic-analysis-project-1
🏥 Epic Clinic Data Analysis

A Python project analyzing outpatient throughput and patient satisfaction using mock Epic EHR data.
🛠️ Tech Stack

Python • Pandas • Matplotlib • Seaborn
🔍 Overview

This project processes daily clinic data to calculate patient Length of Stay (LOS) and visualize performance across departments.
📈 Key Findings

    Top Performer: Pediatrics achieved the highest patient satisfaction (94.0 average).

    The "Wait Time" Penalty: Visualizations reveal a steep drop in patient satisfaction when wait times exceed 15-20 minutes, regardless of the actual exam duration.

🚀 Quick Start

Bash
pip install pandas matplotlib seaborn
python your_script_name.py
## Interactive dashboard

I turned this analysis into a web app with Streamlit, so a clinic manager can explore the data without reading code.

- Pick a department from the sidebar
- See key numbers: patients, average wait and average satisfaction
- Hover over the chart to see each patient's ID, visit date and wait time

It uses a month of mock data (November 2026, about 960 visits), made with `generate_month_data.py`.

**Run it:**
```bash
pip install streamlit plotly pandas
streamlit run app.py
```

![Dashboard screenshot](dashboard.png)

**Built with:** Python, pandas, Streamlit, Plotly