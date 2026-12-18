# สามารถเปลี่ยนชื่อไฟล์ได้ ตรงคำว่า wedding_app แต่ต้องตรงกับตอนสั่ง run ด้านล่าง
import streamlit as st
import math

# ตั้งค่าเว็บไซต์
st.set_page_config(
    page_title="DreamDay Wedding",
    page_icon="💍"
)

# กำหนดราคาต่างๆ
theme_prices = {
    "แบบมินิมอล (Minimal)": 35000,
    "แบบไทยประยุกต์ (Modern Thai)": 55000,
    "แบบหรูหรา (Luxury Gala)": 120000
}

venue_prices = {
    "กรุงเทพฯ (โรงแรม/สตูดิโอ)": 40000,
    "ลพบุรี (เรือนไทย/สวนกลางแจ้ง)": 25000,
    "เขาใหญ่ / นครราชสีมา (รีสอร์ต/วิวภูเขา)": 50000
}

# แสดงหัวข้อเว็บไซต์
st.title("💍 DreamDay Wedding")
st.write("ระบบวางแผน ออกแบบงานแต่งงาน และคำนวณงบประมาณออนไลน์")

st.divider()

# แสดงแพ็กเกจธีมงาน
st.subheader("แพ็กเกจธีมและรูปแบบงาน")
col1, col2, col3 = st.columns(3)
with col1:
    st.info("แบบมินิมอล")
    st.write("โทนสีขาว-ครีม")
    st.write("35,000 บาท")

with col2:
    st.info("แบบไทยประยุกต์")
    st.write("พิธีสงฆ์ รดน้ำสังข์")
    st.write("55,000 บาท")

with col3:
    st.info("แบบหรูหรา")
    st.write("แสงสีเสียงครบวงจร")
    st.write("120,000 บาท")

st.divider()

# แบบฟอร์มสั่งจองและออกแบบงาน
st.subheader("แบบฟอร์มออกแบบงานแต่งงาน")

col_name1, col_name2 = st.columns(2)
with col_name1:
    bride_name = st.text_input("ชื่อเจ้าสาว")
with col_name2:
    groom_name = st.text_input("ชื่อเจ้าบ่าว")

wedding_date = st.date_input("วันที่จัดงาน")

theme = st.selectbox(
    "1. เลือกแพ็กเกจธีมงาน",
    list(theme_prices.keys())
)

venue = st.selectbox(
    "2. เลือกสถานที่จัดงาน (จังหวัด)",
    list(venue_prices.keys())
)

food_type = st.selectbox(
    "3. เลือกรูปแบบอาหารและเครื่องดื่ม",
    [
        "โต๊ะจีน (3,500 บาท / โต๊ะละ 10 ท่าน)",
        "บุฟเฟต์นานาชาติ (450 บาท / ท่าน)",
        "ค็อกเทล (350 บาท / ท่าน)"
    ]
)

guests = st.number_input(
    "จำนวนแขก (ขั้นต่ำ 100 ท่าน)",
    min_value=100,
    max_value=1000,
    value=100,
    step=10
)

st.write("4. บริการเสริม (ชุดและแต่งหน้า-ทำผม)")
add_dress = st.checkbox("แพ็กเกจชุดบ่าว-สาว เช้า-เย็น (+15,000 บาท)", value=True)
add_makeup = st.checkbox("แพ็กเกจช่างแต่งหน้า-ทำผม วันจริง (+8,000 บาท)", value=True)

# คำนวณราคาทั้งหมด
theme_cost = theme_prices[theme]
venue_cost = venue_prices[venue]

if "โต๊ะจีน" in food_type:
    tables = math.ceil(guests / 10)
    food_cost = tables * 3500
    food_detail = f"{tables} โต๊ะ ({food_cost:,} บาท)"
elif "บุฟเฟต์" in food_type:
    food_cost = guests * 450
    food_detail = f"{guests} ท่าน ({food_cost:,} บาท)"
else:
    food_cost = guests * 350
    food_detail = f"{guests} ท่าน ({food_cost:,} บาท)"

dress_cost = 15000 if add_dress else 0
makeup_cost = 8000 if add_makeup else 0

total = theme_cost + venue_cost + food_cost + dress_cost + makeup_cost

st.divider()
st.write(f"ค่าธีมงาน: **{theme_cost:,}** บาท")
st.write(f"ค่าสถานที่: **{venue_cost:,}** บาท")
st.write(f"ค่าอาหาร: **{food_detail}**")
st.write(f"ค่าชุดและแต่งหน้า: **{(dress_cost + makeup_cost):,}** บาท")
st.subheader(f"ยอดรวมงบประมาณทั้งหมด: {total:,} บาท")
st.divider()

# การยืนยันคำสั่งซื้อและสร้างการ์ดเชิญออนไลน์
if st.button("ยืนยันการจองและสร้างการ์ดเชิญ"):
    if bride_name.strip() == "" or groom_name.strip() == "":
        st.error("กรุณากรอกชื่อเจ้าสาวและชื่อเจ้าบ่าวให้ครบถ้วน")
    else:
        st.success("บันทึกข้อมูลการออกแบบงานแต่งงานเรียบร้อยแล้ว!")

        st.subheader("สรุปรายการจอง")
        st.write(f"**คู่บ่าวสาว:** {bride_name} & {groom_name}")
        st.write(f"**วันที่จัดงาน:** {wedding_date}")
        st.write(f"**ธีมงาน:** {theme} ({theme_cost:,} บาท)")
        st.write(f"**สถานที่:** {venue} ({venue_cost:,} บาท)")
        st.write(f"**อาหาร:** {food_type} | จำนวน {guests} ท่าน ({food_cost:,} บาท)")
        st.write(f"**ชุดบ่าว-สาว:** {'เลือก (+15,000 บาท)' if add_dress else 'ไม่เลือก'}")
        st.write(f"**แต่งหน้า-ทำผม:** {'เลือก (+8,000 บาท)' if add_makeup else 'ไม่เลือก'}")

        st.success(f"ยอดชำระทั้งหมด {total:,} บาท")

        st.divider()
        st.subheader("💌 ตัวอย่างการ์ดเชิญออนไลน์ (E-Card)")
        st.info(
            f"ขอเรียนเชิญร่วมเป็นเกียรติในงานมงคลสมรสของ\n\n"
            f"### {bride_name} & {groom_name}\n\n"
            f"วันที่: {wedding_date} | สถานที่: {venue}"
        )

st.caption("DreamDay Wedding - ระบบวางแผนและออกแบบงานแต่งงานออนไลน์")
