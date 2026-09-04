# app.py - Fully Modern College Event Manager
import streamlit as st
import sqlite3
import pandas as pd
import uuid
from datetime import date, datetime
from streamlit_lottie import st_lottie
import requests
import os

# ------------------ CONFIG ------------------
DB_PATH = "events.db"
UPLOAD_FOLDER = "uploads/"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

st.set_page_config(page_title="College Event Manager", layout="wide", page_icon="🎉")

# ------------------ Lottie Helper ------------------
def load_lottie(url):
    r = requests.get(url)
    if r.status_code != 200:
        return None
    return r.json()

# Lottie URLs
SUCCESS_LOTTIE = "https://assets2.lottiefiles.com/packages/lf20_jcikwtux.json"
WARNING_LOTTIE = "https://assets2.lottiefiles.com/packages/lf20_t9gkkhz4.json"
NEW_EVENT_LOTTIE = "https://assets2.lottiefiles.com/packages/lf20_V9t630.json"

# ------------------ Database ------------------
def get_conn():
    return sqlite3.connect(DB_PATH, check_same_thread=False)

def init_db():
    conn = get_conn()
    c = conn.cursor()
    c.execute("""
    CREATE TABLE IF NOT EXISTS clubs (
        id TEXT PRIMARY KEY,
        club_name TEXT UNIQUE,
        leader TEXT,
        office_bearers TEXT,
        chief_guest TEXT
    )
    """)
    c.execute("""
    CREATE TABLE IF NOT EXISTS events (
        id TEXT PRIMARY KEY,
        title TEXT,
        description TEXT,
        venue TEXT,
        event_date TEXT,
        last_date TEXT,
        club_id TEXT,
        poster_path TEXT,
        pdf_path TEXT,
        reg_link TEXT,
        UNIQUE(title, club_id),
        FOREIGN KEY (club_id) REFERENCES clubs(id)
    )
    """)
    c.execute("""
    CREATE TABLE IF NOT EXISTS registrations (
        id TEXT PRIMARY KEY,
        event_id TEXT,
        name TEXT,
        roll TEXT,
        dept TEXT,
        phone TEXT,
        email TEXT,
        is_volunteer INTEGER,
        timestamp TEXT,
        UNIQUE(event_id, roll)
    )
    """)
    conn.commit()
    conn.close()

init_db()
conn = get_conn()

# ------------------ CSS ------------------
st.markdown("""
<style>
.card {
    background: linear-gradient(135deg, #f9f9f9, #e6f7ff);
    border-radius: 15px;
    padding: 20px;
    margin-bottom: 25px;
    transition: transform 0.3s, box-shadow 0.3s, border 0.3s;
    border: 2px solid #e6f7ff;
}
.card:hover {
    transform: scale(1.03);
    box-shadow: 0 12px 25px rgba(0,0,0,0.35);
    border: 2px solid #4B0082;
}
.badge {
    background-color: #ff6347;
    color: white;
    padding: 4px 12px;
    border-radius: 12px;
    font-size: 13px;
    font-weight: bold;
    margin-right: 5px;
}
.new-badge { background-color: #32CD32; }
.vol-badge { background-color: #1E90FF; }
h1 { color: #4B0082; text-align: center; }
.event-title { color: #FF4500; font-weight: bold; }
</style>
""", unsafe_allow_html=True)

st.markdown("<h1>🏫 College Event Manager</h1>", unsafe_allow_html=True)

# ------------------ Role Selection ------------------
role = st.sidebar.radio("I am a", ["Student", "Organizer"])

# ------------------ ORGANIZER ------------------
if role=="Organizer":
    st.header("Organizer Dashboard")
    tabs = st.tabs(["Clubs & Events", "Registrations"])
    
    # --- TAB 1: Clubs & Events ---
    with tabs[0]:
        st.subheader("Clubs")
        club_option = st.radio("Club Option", ["Select Existing Club", "Create New Club"])
        clubs_df = pd.read_sql_query("SELECT * FROM clubs ORDER BY club_name", conn)
        
        if club_option=="Create New Club":
            with st.form("create_club"):
                club_name = st.text_input("Club Name")
                leader = st.text_input("Leader")
                office_bearers = st.text_input("Office Bearers (comma separated)")
                chief_guest = st.text_input("Chief Guest")
                submitted_club = st.form_submit_button("Create Club")
                if submitted_club:
                    if not club_name or not leader:
                        st.warning("Club Name & Leader are required!")
                        st_lottie(load_lottie(WARNING_LOTTIE), height=100)
                    else:
                        try:
                            c = conn.cursor()
                            c.execute("INSERT INTO clubs (id,club_name,leader,office_bearers,chief_guest) VALUES (?,?,?,?,?)",
                                      (str(uuid.uuid4()), club_name, leader, office_bearers, chief_guest))
                            conn.commit()
                            st.success(f"Club '{club_name}' Created ✅")
                            st_lottie(load_lottie(SUCCESS_LOTTIE), height=150)
                            st.info("Please refresh page to see the new club.")
                        except sqlite3.IntegrityError:
                            st.error("Club already exists ❌")
                            st_lottie(load_lottie(WARNING_LOTTIE), height=100)

        st.subheader("Create Event")
        with st.form("create_event"):
            title = st.text_input("Event Title")
            desc = st.text_area("Description")
            venue = st.text_input("Venue")
            event_date = st.date_input("Event Date", value=date.today())
            last_date = st.date_input("Last Date to Register", value=date.today())
            club_for_event = st.selectbox("Club for Event", ["General"] + list(clubs_df['club_name']) if not clubs_df.empty else ["General"])
            poster_file = st.file_uploader("Event Poster Image", type=["png","jpg","jpeg"])
            pdf_file = st.file_uploader("Event PDF", type=["pdf"])
            reg_link = st.text_input("Registration Link (optional)")

            submitted_event = st.form_submit_button("Create Event")
            if submitted_event:
                if club_for_event=="General":
                    event_club_id=None
                else:
                    event_club_id = clubs_df.loc[clubs_df['club_name']==club_for_event,'id'].values[0]
                poster_path=None
                pdf_path=None
                if poster_file:
                    poster_path = os.path.join(UPLOAD_FOLDER,f"{uuid.uuid4()}_{poster_file.name}")
                    with open(poster_path,"wb") as f: f.write(poster_file.getbuffer())
                if pdf_file:
                    pdf_path = os.path.join(UPLOAD_FOLDER,f"{uuid.uuid4()}_{pdf_file.name}")
                    with open(pdf_path,"wb") as f: f.write(pdf_file.getbuffer())
                try:
                    c = conn.cursor()
                    c.execute("""INSERT INTO events (id,title,description,venue,event_date,last_date,club_id,poster_path,pdf_path,reg_link)
                                 VALUES (?,?,?,?,?,?,?,?,?,?)""",
                              (str(uuid.uuid4()), title, desc, venue, event_date.isoformat(), last_date.isoformat(),
                               event_club_id, poster_path, pdf_path, reg_link))
                    conn.commit()
                    st.success(f"Event '{title}' Created ✅")
                    st_lottie(load_lottie(NEW_EVENT_LOTTIE), height=150)
                    st.info("Please refresh page to see the new event.")
                except sqlite3.IntegrityError:
                    st.error("Event with this title already exists for the selected club ❌")
                    st_lottie(load_lottie(WARNING_LOTTIE), height=100)

    # --- TAB 2: Registrations ---
    with tabs[1]:
        st.subheader("View Registrations")
        events_df = pd.read_sql_query("SELECT e.id,e.title,c.club_name FROM events e LEFT JOIN clubs c ON e.club_id=c.id ORDER BY e.event_date", conn)
        if events_df.empty:
            st.info("No events yet.")
        else:
            clubs_df = pd.read_sql_query("SELECT * FROM clubs ORDER BY club_name", conn)
            club_options = ["All Clubs"] + list(clubs_df['club_name'])
            selected_club = st.selectbox("Filter Events by Club", club_options)
            filtered_events = events_df if selected_club=="All Clubs" else events_df[events_df['club_name']==selected_club]
            if filtered_events.empty:
                st.info("No events in this club.")
            else:
                choice = st.selectbox("Select Event", filtered_events['title'])
                selected_event = filtered_events.loc[filtered_events['title']==choice,'id'].values[0]
                regs = pd.read_sql_query("SELECT name,roll,dept,phone,email,is_volunteer,timestamp FROM registrations WHERE event_id=?", conn, params=(selected_event,))
                if regs.empty:
                    st.info("No registrations yet.")
                else:
                    regs["Badge"] = regs["is_volunteer"].apply(lambda x:"✅ Volunteer" if x else "")
                    st.dataframe(regs)
                    csv = regs.to_csv(index=False).encode('utf-8')
                    st.download_button("Download CSV", data=csv, file_name=f"registrations_{choice}.csv", mime="text/csv")

# ------------------ STUDENT ------------------
else:
    st.header("Upcoming Events")
    clubs_df = pd.read_sql_query("SELECT * FROM clubs ORDER BY club_name", conn)
    club_options = ["All Clubs"] + list(clubs_df['club_name'])
    selected_club = st.selectbox("Filter by Club", club_options)
    events_df = pd.read_sql_query("SELECT e.*,c.club_name,c.leader,c.office_bearers,c.chief_guest FROM events e LEFT JOIN clubs c ON e.club_id=c.id ORDER BY e.event_date", conn)
    if selected_club!="All Clubs":
        events_df = events_df[events_df['club_name']==selected_club]
    if events_df.empty:
        st.info("No events to show.")
    else:
        for _, ev in events_df.iterrows():
            with st.container():
                st.markdown(f"<div class='card'>", unsafe_allow_html=True)
                if ev['poster_path']:
                    st.image(ev['poster_path'], use_column_width=True)
                st.markdown(f"<h2 class='event-title'>{ev['title']} — {ev['event_date']}</h2>", unsafe_allow_html=True)
                st.markdown(f"**Venue:** {ev['venue']}  |  **Last Date:** {ev['last_date']}")
                if ev['club_name']:
                    st.markdown(f"**Club:** {ev['club_name']}  |  Leader: {ev['leader']}  |  Office: {ev['office_bearers']}  |  Chief Guest: {ev['chief_guest']}")
                if ev['pdf_path']:
                    st.markdown(f"[Download Event PDF]({ev['pdf_path']})")
                if ev['reg_link']:
                    st.markdown(f"[Registration Link]({ev['reg_link']})")
                days_left = (datetime.fromisoformat(ev['event_date']) - datetime.today()).days
                if days_left>=0:
                    st.markdown(f"**Starts in:** {days_left} days")
                with st.expander("Register"):
                    with st.form(f"regform_{ev['id']}"):
                        name = st.text_input("Name", key=f"name_{ev['id']}")
                        roll = st.text_input("Roll no", key=f"roll_{ev['id']}")
                        dept = st.text_input("Department", key=f"dept_{ev['id']}")
                        phone = st.text_input("Phone", key=f"phone_{ev['id']}")
                        email = st.text_input("Email", key=f"email_{ev['id']}")
                        vol = st.checkbox("I want to volunteer", key=f"vol_{ev['id']}")
                        submit = st.form_submit_button("Register")
                        if submit:
                            c = conn.cursor()
                            c.execute("SELECT * FROM registrations WHERE event_id=? AND roll=?", (ev['id'], roll))
                            if c.fetchone():
                                st.warning("Already registered ❌")
                                st_lottie(load_lottie(WARNING_LOTTIE), height=100)
                            else:
                                reg_id = str(uuid.uuid4())
                                ts = datetime.utcnow().isoformat()
                                c.execute("""INSERT INTO registrations (id,event_id,name,roll,dept,phone,email,is_volunteer,timestamp)
                                             VALUES (?,?,?,?,?,?,?,?,?)""",
                                          (reg_id, ev['id'], name, roll, dept, phone, email, int(vol), ts))
                                conn.commit()
                                st.success("Registered successfully ✅")
                                st_lottie(load_lottie(SUCCESS_LOTTIE), height=100)
                st.markdown("</div>", unsafe_allow_html=True)
