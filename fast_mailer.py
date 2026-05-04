import streamlit as st
import smtplib
import time
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

# পেজ সেটআপ এবং ডিজাইন
st.set_page_config(page_title="AF Media Fast Mailer", page_icon="🚀")

# ডার্ক থিম ডিজাইন
st.markdown("""
    <style>
    .stApp {
        background: linear-gradient(145deg, #0f0c29, #302b63, #24243e);
        color: white;
    }
    .stTextInput>div>div>input, .stTextArea>div>div>textarea, .stSelectbox>div>div>div {
        background-color: #1a1a2e !important;
        color: #00d2ff !important;
        border: 1px solid #00d2ff !important;
    }
    .stButton>button {
        background: linear-gradient(90deg, #00d2ff 0%, #3a7bd5 100%);
        color: white;
        font-weight: bold;
        border: none;
        padding: 10px 20px;
        transition: 0.3s;
    }
    .stButton>button:hover {
        transform: scale(1.02);
        box-shadow: 0px 0px 15px #00d2ff;
    }
    h1 {
        text-shadow: 2px 2px 10px #00d2ff;
    }
    </style>
    """, unsafe_allow_html=True)

st.title("🚀 AF Media Group Auto-Mailer")

# --- সেটিং সেকশন (Sidebar) ---
with st.sidebar:
    st.header("⚙️ Configuration")
    sender_email = st.text_input("আপনার জিমেইল এড্রেস", placeholder="example@gmail.com")
    app_password = st.text_input("অ্যাপ পাসওয়ার্ড", type="password")
    
    st.divider()
    
    # কয় সেকেন্ড পর পর যাবে সেটি সিলেক্ট করার অপশন
    delay_options = {
        "২ সেকেন্ড": 2,
        "৫ সেকেন্ড": 5,
        "১০ সেকেন্ড": 10,
        "৩০ সেকেন্ড": 30,
        "১ মিনিট": 60,
        "৫ মিনিট": 300,
        "১০ মিনিট": 600,
        "৩০ মিনিট": 1800
    }
    selected_delay_name = st.selectbox("মেইল পাঠানোর ব্যবধান সিলেক্ট করুন:", list(delay_options.keys()))
    delay_seconds = delay_options[selected_delay_name]

# --- মেইল পাঠানোর ফর্ম ---
receiver = st.text_input("📩 যার কাছে পাঠাবেন (Recipient)")
subject = st.text_input("📌 ইমেইল এর বিষয় (Subject)")
body = st.text_area("📝 আপনার বার্তাটি লিখুন (Message)", height=200)

if st.button("🚀 মেইল পাঠানো শুরু করুন"):
    if not sender_email or not app_password:
        st.warning("⚠️ আগে সাইডবার থেকে ইমেইল ও পাসওয়ার্ড সেট করুন!")
    elif not receiver or not subject or not body:
        st.error("❌ সবগুলো বক্স পূরণ করুন!")
    else:
        try:
            with st.status(f"অপেক্ষা করুন... আপনার সিলেক্ট করা {selected_delay_name} ডিলে কাজ করছে।", expanded=True) as status:
                st.write(f"বটটি এখন {selected_delay_name} বিরতি নেবে...")
                time.sleep(delay_seconds) # আপনার সিলেক্ট করা সময় অনুযায়ী অপেক্ষা করবে
                
                final_password = app_password.replace(" ", "")
                msg = MIMEMultipart()
                msg['From'] = sender_email
                msg['To'] = receiver
                msg['Subject'] = subject
                msg.attach(MIMEText(body, 'plain'))

                server = smtplib.SMTP('smtp.gmail.com', 587)
                server.starttls()
                server.login(sender_email, final_password)
                server.sendmail(sender_email, receiver, msg.as_string())
                server.quit()
                
                status.update(label="মেইল পাঠানো সম্পন্ন!", state="complete", expanded=False)
            
            st.success(f"✅ মারুফ ভাই, মেইলটি {receiver} এর কাছে চলে গেছে।")
            st.balloons()
        except Exception as e:
            st.error(f"❌ সমস্যা হয়েছে: {e}")

st.markdown("---")
st.caption("Developed by MD Maruf | AF Media & CRY Digital Support")
