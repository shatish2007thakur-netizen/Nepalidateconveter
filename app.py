import streamlit as st
import datetime
import nepali_datetime

# Set up page configurations
st.set_page_config(
    page_title="Nepali Date Converter (AD ⇄ BS)",
    page_icon="📅",
    layout="centered"
)

# App Title and Description
st.title("📅 AD ⇄ BS Date Converter")
st.markdown("Easily convert dates between **Gregorian (AD)** and **Bikram Sambat (BS)** calendars.")
st.write("---")

# 1. Mode Selection
mode = st.radio(
    "Select Conversion Mode:",
    ("AD to BS (Gregorian to Bikram Sambat)", "BS to AD (Bikram Sambat to Gregorian)")
)

st.write("### Enter Date Details")

# Create columns for Year, Month, and Day input fields side-by-side
col1, col2, col3 = st.columns(3)

# 2. Setup inputs based on selected mode
if mode.startswith("AD to BS"):
    with col1:
        year = st.number_input("AD Year (YYYY)", min_value=1944, max_value=2043, value=2007, step=1)
    with col2:
        month = st.number_input("AD Month (MM)", min_value=1, max_value=12, value=2, step=1)
    with col3:
        day = st.number_input("AD Day (DD)", min_value=1, max_value=31, value=13, step=1)
        
    # Process AD to BS Conversion
    if st.button("Convert Date", type="primary"):
        try:
            ad_date = datetime.date(int(year), int(month), int(day))
            bs_date = nepali_datetime.date.from_datetime_date(ad_date)
            
            # Formatted Results
            st.success("### Converted Result")
            st.metric(label="Bikram Sambat (BS)", value=f"{bs_date.year}/{bs_date.month:02d}/{bs_date.day:02d}")
            st.info(f"**Nepali Month view:** {bs_date.strftime('%B %d, %Y')}")
        except ValueError as e:
            st.error(f"⚠️ Invalid Gregorian (AD) date details: {e}")

else:
    with col1:
        year = st.number_input("BS Year (YYYY)", min_value=2000, max_value=2100, value=2063, step=1)
    with col2:
        month = st.number_input("BS Month (MM)", min_value=1, max_value=12, value=11, step=1)
    with col3:
        day = st.number_input("BS Day (DD)", min_value=1, max_value=32, value=1, step=1)
        
    # Process BS to AD Conversion
    if st.button("Convert Date", type="primary"):
        try:
            bs_date = nepali_datetime.date(int(year), int(month), int(day))
            ad_date = bs_date.to_datetime_date()
            
            # Formatted Results
            st.success("### Converted Result")
            st.metric(label="Gregorian Calendar (AD)", value=f"{ad_date.year}/{ad_date.month:02d}/{ad_date.day:02d}")
            st.info(f"**English Month view:** {ad_date.strftime('%B %d, %Y')}")
        except ValueError as e:
            st.error(f"⚠️ Invalid Nepali (BS) date details: {e}")