import streamlit as st
from PIL import Image

# --- CONFIG ---
st.set_page_config(page_title="Sid's Portfolio", page_icon="📊", layout="wide")

# --- HEADER SECTION ---
st.title("👋 Hi, I'm Shahid")
st.subheader("A Passionate Data Analyst | Python • SQL • Power BI • Excel")
st.markdown("🔍 I love solving business problems through data.")

with st.sidebar:
    st.image("https://ibb.co/h1VGkZMx", caption="Your photo here")
    st.markdown("📧 Email: sa9660562613@gmail.com")
    st.markdown("🔗 [GitHub](https://github.com/Shahid-Sid)")
    st.markdown("🔗 [LinkedIn](https://linkedin.com/in/yourusername)")
    

# --- PROJECTS SECTION ---
st.header("📁 Projects")

# Project 1
st.subheader("1. Super Store Sales Dashboard (Power BI)")
st.markdown("""
**Tools:** Power BI, Excel  
Built a dynamic sales dashboard to visualize revenue trends, product performance, and regional insights. Enabled leadership to identify high-performing zones and underperforming SKUs.

🔗 [View Dashboard](https://github.com/Shahid-Sid/Super_Store_Sales_Dashboard/blob/main/Screenshot%202025-07-06%20113524.png)  
🔗 [GitHub Repo](https://github.com/Shahid-Sid/Super_Store_Sales_Dashboard)
""")

# Project 2
st.subheader("2. Basic Data Analysis Application (Python + Streamlit)")
st.markdown("""
**Tools:** Python, Streamlit, Pandas and plotly
Developed a web app to analyze data and do a quick data analysis and some data visualization  with category-based filtering and summary charts. Allows users to upload  CSV files  visualize  and analyze sales trends.

🔗 [Try the App](https://silver-line-analytics-007.streamlit.app/)  
🔗 [GitHub Repo](https://github.com/Shahid-Sid/Mydataanalytics)
""")



# --- SKILLS SECTION ---
st.header("🛠 Skills")

cols = st.columns(4)
skills = [
    ("Python", 60),
    ("SQL", 65),
    ("Power BI", 65),
    ("Excel", 70),
    ("Streamlit", 55),
    ("APIs", 30),
    ("Data Cleaning", 85),
    ("Visualization", 80)
]

for i, (skill, percent) in enumerate(skills):
    with cols[i % 4]:
        st.markdown(f"**{skill}**")
        st.progress(percent)

# --- ABOUT ME SECTION ---
st.header("👨‍💼 About Me")
st.markdown("""
I'm a self-taught data analyst with a strong foundation in data manipulation, visualization, and dashboarding.
I'm actively seeking freelance or full-time roles to apply my skills in real-world business contexts.

I'm especially passionate about:
- Turning raw data into actionable insights
- Building dashboards that tell stories
- Automating workflows with Python
- Learning and growing in the world of analytics
""")

# --- CONTACT SECTION ---
st.header("📬 Contact Me")
st.markdown("""
If you're interested in working together or just want to chat, feel free to reach out!

📧 Email: [sa9660562613@gmail.com](mailto:yourmail@example.com)  
🔗 [LinkedIn](https://linkedin.com/in/shahid-ahemad-ba2968212)
""")
