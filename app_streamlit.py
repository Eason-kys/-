# 新建 app_streamlit.py
import streamlit as st
import argparse
# 导入核心引擎（需补全之前的Solver模拟代码）
from DADN_main import DADN_main
from CDAD_main import CDAD_main
from NOAE_main import NOAE_main

# 页面配置（模拟深色工业风）
st.set_page_config(
    page_title="工业异常检测系统 V2.0",
    layout="wide",
    initial_sidebar_state="expanded"
)

# 自定义深色样式（匹配原UI）
st.markdown("""
<style>
    .main {background-color: #1A1B26; color: #A9B1D6;}
    .stButton>button {background-color: #24283B; color: #C0CAF5; border: 1px solid #414868; border-radius: 6px;}
    .stButton>button:hover {background-color: #3D59A1; color: white;}
    .stTextInput>div>div>input {background-color: #1F2335; color: white;}
    .stTextArea>div>div>textarea {background-color: #15161E; color: #9ECE6A; font-family: Consolas;}
    h1 {color: #7AA2F7;}
    h2 {color: #E0AF68;}
</style>
""", unsafe_allow_html=True)

# 左侧导航（模拟原侧边栏）
st.sidebar.title("系统导航看板")
page = st.sidebar.radio(
    "",
    ["跨域泛化检测 (CDAD)", "边缘动态检测 (DADN)", "系统安全对抗评估 (NOAE)"]
)

# 构造通用配置
config = argparse.Namespace(
    model_save_path="checkpoints/",
    dataset_path="",
    window_size="100"
)

# 页面1：CDAD跨域检测
if page == "跨域泛化检测 (CDAD)":
    st.title("跨域泛化异常检测引擎 (CDAD) - 感知层")
    config.dataset_path = st.text_input("数据集路径", value="data/dataset.csv")
    config.window_size = st.text_input("滑动窗口大小", value="100")

    if st.button("开始执行检测"):
        config.mode = "test_multi"
        res = CDAD_main(config)
        st.text_area("检测日志", value=f">> {res}", height=300)

# 页面2：DADN动态检测
elif page == "边缘动态检测 (DADN)":
    st.title("边缘动态自适应检测引擎 (DADN) - 效能层")
    config.dataset_path = st.text_input("数据集路径", value="data/dataset.csv")
    config.window_size = st.text_input("滑动窗口大小", value="100")

    if st.button("开始执行检测"):
        config.mode = "dynamic_inference"
        res = DADN_main(config)
        st.text_area("检测日志", value=f">> {res}", height=300)

# 页面3：NOAE安全评估
else:
    st.title("NOAE 对抗样本攻击与系统脆弱性评估 - 安全层")
    attack_btn = st.button("生成对抗样本 (NOAE Attack)", type="primary")
    defense_btn = st.button("执行HAD鲁棒性加固")

    log_area = st.empty()
    log_area.text_area("安全日志", value=">> 安全扫描模块已就绪...", height=300)

    if attack_btn:
        config.mode = "vulnerability_assessment"
        res = NOAE_main(config)
        log_area.text_area("安全日志", value=f">> {res}", height=300)
    if defense_btn:
        config.mode = "had_defense"
        res = NOAE_main(config)
        log_area.text_area("安全日志", value=f">> {res}", height=300)