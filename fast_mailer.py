import streamlit as st
import smtplib
import time  # ২ সেকেন্ড অপেক্ষার জন্য এটি যোগ করা হয়েছে
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

# পেজ সেটআপ এবং ডিজাইন
st.set_page_config(page_title="AF Media Fast Mailer", page_icon="🚀")

# ব্যাকগ্রাউন্ড এবং বাটন ডিজাইন (ডার্ক থিম)
st.markdown("""
    <style>
    .stApp {
        background: linear-gradient(145deg, #0f0c29, #302b63, #24243e);
        color: white;
    }
    .stTextInput>div>div>input, .stTextArea>div>div>textarea {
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

st.title("🚀 AF Media Fast Mailer")
st.write("নিচ থেকে আপনার ইমেইল সেটিংস সেটআপ করুন এবং মেইল পাঠান।")

# --- সেটিং সেকশন (Sidebar) ---
with st.sidebar:
    st.header("⚙️ Email Configuration")
    sender_email = st.text_input("আপনার জিমেইল এড্রেস", placeholder="example@gmail.com")
    app_password = st.text_input("অ্যাপ পাসওয়ার্ড (App Password)", type="password", placeholder="xxxx xxxx xxxx xxxx")
    st.info("টিপস: জিমেইল থেকে 'App Password' তৈরি করে এখানে ব্যবহার করুন।")

# --- মেইল পাঠানোর মেইন ফর্ম ---
col1, col2 = st.columns(2)

with col1:
    receiver = st.text_input("📩 যার কাছে পাঠাবেন (Recipient)")
    subject = st.text_input("📌 ইমেইল এর বিষয় (Subject)")

with col2:
    st.write("") # স্পেসের জন্য
    st.write("Sender: ", sender_email if sender_email else "Not Set")

body = st.text_area("📝 আপনার বার্তাটি লিখুন (Message)", height=200)

if st.button("🚀 Send Email Now"):
    if not sender_email or not app_password:
        st.warning("⚠️ আগে সাইডবার থেকে আপনার ইমেইল এবং পাসওয়ার্ড সেট করুন!")
    elif not receiver or not subject or not body:
        st.error("❌ সবগুলো বক্স পূরণ করুন!")
    else:
        try:
            # প্রসেসিং স্ট্যাটাস দেখানো
            with st.status("প্রসেসিং হচ্ছে... ২ সেকেন্ড অপেক্ষা করুন", expanded=True) as status:
                st.write("সার্ভারের সাথে কানেক্ট হচ্ছে...")
                time.sleep(2) # এখানে ২ সেকেন্ড সময় নেবে
                
                # পাসওয়ার্ড থেকে স্পেস রিমুভ করা
                final_password = app_password.replace(" ", "")
                
                msg = MIMEMultipart()
                msg['From'] = sender_email
                msg['To'] = receiver
                msg['Subject'] = subject
                msg.attach(MIMEText(body, 'plain'))

                # সার্ভার কানেকশন
                server = smtplib.SMTP('smtp.gmail.com', 587)
                server.starttls()
                server.login(sender_email, final_password)
                server.sendmail(sender_email, receiver, msg.as_string())
                server.quit()
                
                status.update(label="মেইল পাঠানো সম্পন্ন!", state="complete", expanded=False)
            
            st.success(f"✅ অভিনন্দন মারুফ ভাই! মেইলটি {receiver} এর কাছে চলে গেছে।")
            st.balloons()
        except Exception as e:
            st.error(f"❌ সমস্যা হয়েছে: {e}")
            st.info("চেক করুন: জিমেইলে 2-Step Verification অন আছে কি না এবং অ্যাপ পাসওয়ার্ড সঠিক কি না।")

st.markdown("---")
st.caption("Developed by MD Maruf | AF Media & CRY Digital Support")
