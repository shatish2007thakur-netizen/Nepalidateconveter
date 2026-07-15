import streamlit as st
import datetime
import nepali_datetime

# Set up page configurations
st.set_page_config(
    page_title="Nepali Date Converter & Age Calculator",
    page_icon="📅",
    layout="centered"
)

# App Title and Description
st.title("📅 AD ⇄ BS Date Converter & Age Calculator")
st.markdown("Convert dates between **AD** & **BS** calendars and calculate exact **Age** instantly.")
st.write("---")

# 1. Mode Selection
mode = st.radio(
    "Select Conversion Mode:",
    ("AD to BS (Gregorian to Bikram Sambat)", "BS to AD (Bikram Sambat to Gregorian)")
)

st.write("### Enter Date Details")

# Create columns for Year, Month, and Day input fields side-by-side
col1, col2, col3 = st.columns(3)

# Get current dates for age calculation
today_ad = datetime.date.today()
today_bs = nepali_datetime.date.today()

def calculate_age(birth_date, current_date):
    """Calculates exact age in years, months, and days."""
    years = current_date.year - birth_date.year
    months = current_date.month - birth_date.month
    days = current_date.day - birth_date.day
    
    if days < 0:
        # Borrow days from previous month
        months -= 1
        # A rough but standard approximation for day difference calculation
        days += 30 
    if months < 0:
        years -= 1
        months += 12
        
    return years, months, days

# 2. Setup inputs based on selected mode
if mode.startswith("AD to BS"):
    with col1:
        year = st.number_input("AD Year (YYYY)", min_value=1944, max_value=2043, value=2007, step=1)
    with col2:
        month = st.number_input("AD Month (MM)", min_value=1, max_value=12, value=2, step=1)
    with col3:
        day = st.number_input("AD Day (DD)", min_value=1, max_value=31, value=13, step=1)
        
    # Process AD to BS Conversion & Age Calculation
    if st.button("Convert & Calculate Age", type="primary"):
        try:
            ad_date = datetime.date(int(year), int(month), int(day))
            bs_date = nepali_datetime.date.from_datetime_date(ad_date)
            
            # Formatted Results
            st.success("### 🗓️ Converted Result")
            st.metric(label="Bikram Sambat (BS)", value=f"{bs_date.year}/{bs_date.month:02d}/{bs_date.day:02d}")
            st.info(f"**Nepali Month view:** {bs_date.strftime('%B %d, %Y')}")
            
            # Age Calculation (Using AD date comparison)
            if ad_date <= today_ad:
                age_y, age_m, age_d = calculate_age(ad_date, today_ad)
                st.subheader("🎂 Age Breakdown")
                st.success(f"**{age_y} Years, {age_m} Months, and {age_d} Days**")
            else:
                st.warning("⚠️ Enter a date from the past to calculate age.")
                
        except ValueError as e:
            st.error(f"⚠️ Invalid Gregorian (AD) date details: {e}")

else:
    with col1:
        year = st.number_input("BS Year (YYYY)", min_value=2000, max_value=2100, value=2063, step=1)
    with col2:
        month = st.number_input("BS Month (MM)", min_value=1, max_value=12, value=11, step=1)
    with col3:
        day = st.number_input("BS Day (DD)", min_value=1, max_value=32, value=1, step=1)
        
    # Process BS to AD Conversion & Age Calculation
    if st.button("Convert & Calculate Age", type="primary"):
        try:
            bs_date = nepali_datetime.date(int(year), int(month), int(day))
            ad_date = bs_date.to_datetime_date()
            
            # Formatted Results
            st.success("### 🗓️ Converted Result")
            st.metric(label="Gregorian Calendar (AD)", value=f"{ad_date.year}/{ad_date.month:02d}/{ad_date.day:02d}")
            st.info(f"**English Month view:** {ad_date.strftime('%B %d, %Y')}")
            
            # Age Calculation (Using BS date comparison)
            if bs_date <= today_bs:
                age_y, age_m, age_d = calculate_age(bs_date, today_bs)
                st.subheader("🎂 Age Breakdown")
                st.success(f"**{age_y} Years, {age_m} Months, and {age_d} Days**")
            else:
                st.warning("⚠️ Enter a date from the past to calculate age.")
                
        except ValueError as e:
            st.error(f"⚠️ Invalid Nepali (BS) date details: {e}")
