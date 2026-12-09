import streamlit as st

st.set_page_config(page_title="四年精讀聖經運動｜簽到系統移轉公告", page_icon="📖", layout="centered")

st.title("四年精讀聖經運動")
st.success("新版簽到系統已正式上線")
st.markdown("自 2026 年 12 月 9 日起，請使用新版讀經簽到系統。")
st.markdown("原有歷史簽到紀錄已移轉。第一次使用新版系統時，請選擇自己的組別及姓名。若近期在舊系統簽到的紀錄尚未顯示，請在新版系統補簽。")
st.link_button("前往新版讀經簽到系統", "https://church-attendance-prod.pages.dev/index.html?project=bible", type="primary", use_container_width=True)
st.link_button("前往快速讀經網站", "https://chiushengfuchiu-hue.github.io/bible-reading-web/", use_container_width=True)
st.divider()
st.caption("舊版簽到系統已停止接受簽到。願上帝祝福大家每天的讀經生活。")
