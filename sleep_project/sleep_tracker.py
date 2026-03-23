import streamlit as st
import pandas as pd
from datetime import date

# 页面设置
st.set_page_config(
    page_title="睡眠打卡小程序",
    page_icon="😴",
    layout="wide"
)

# 标题
st.title("😴 30天睡眠打卡小网站")
st.subheader("Did you sleep well today? Keep it up!")

# 初始化数据（如果还没有记录）
if "sleep_data" not in st.session_state:
    st.session_state.sleep_data = []

# 输入区域
st.divider()
st.markdown("### 📝 今日睡眠记录")

today = date.today()
col1, col2, col3 = st.columns(3)

with col1:
    bed_time = st.time_input("上床时间", value=None)
with col2:
    wake_time = st.time_input("起床时间", value=None)
with col3:
    mood = st.selectbox("今日睡眠心情", ["😊 很好", "😐 一般", "😪 不好"])

note = st.text_input("备注（可选）", placeholder="写点今天的睡眠感受...")

# 添加记录按钮
if st.button("✅ 保存今日打卡"):
    if bed_time and wake_time:
        new_record = {
            "日期": str(today),
            "上床时间": str(bed_time),
            "起床时间": str(wake_time),
            "睡眠心情": mood,
            "备注": note
        }
        st.session_state.sleep_data.append(new_record)
        st.success("打卡成功！继续坚持哦💤")
    else:
        st.warning("请先填写上床时间和起床时间！")

# 展示历史记录
st.divider()
st.markdown("### 📊 我的睡眠记录")

if st.session_state.sleep_data:
    df = pd.DataFrame(st.session_state.sleep_data)
    st.dataframe(df, use_container_width=True)
else:
    st.info("还没有任何记录，快来完成第一次打卡吧！")

# 统计天数
count = len(st.session_state.sleep_data)
st.markdown(f"**已坚持打卡：{count} 天**")