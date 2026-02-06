#!/usr/bin/env python3
"""
智能旅行助手 - 网页版
使用Streamlit框架
"""

import streamlit as st
import requests
import time
from tavily import TavilyClient

# ============ 页面配置 ============
st.set_page_config(
    page_title="智能旅行助手",
    page_icon="✈️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ============ 自定义CSS样式 ============
st.markdown("""
<style>
/* 主标题样式 */
.main-title {
    font-size: 2.8rem;
    color: #1E88E5;
    text-align: center;
    margin-bottom: 1rem;
    font-weight: bold;
}

/* 卡片样式 */
.card {
    background-color: #f8f9fa;
    border-radius: 10px;
    padding: 20px;
    margin: 10px 0;
    border-left: 5px solid #1E88E5;
    box-shadow: 0 2px 4px rgba(0,0,0,0.1);
}

/* 按钮样式 */
.stButton > button {
    background: linear-gradient(45deg, #1E88E5, #0D47A1);
    color: white;
    border: none;
    padding: 12px 24px;
    border-radius: 8px;
    font-size: 16px;
    font-weight: bold;
    transition: all 0.3s;
}

.stButton > button:hover {
    transform: translateY(-2px);
    box-shadow: 0 5px 15px rgba(0,0,0,0.2);
}

/* 进度条样式 */
.stProgress > div > div > div > div {
    background: linear-gradient(90deg, #1E88E5, #00BCD4);
}
</style>
""", unsafe_allow_html=True)

# ============ 页面标题 ============
st.markdown('<h1 class="main-title">✈️ 智能旅行助手</h1>', unsafe_allow_html=True)
st.markdown("---")

# ============ 侧边栏（配置区域） ============
with st.sidebar:
    st.header("⚙️ 配置设置")
    
    # API密钥输入
    st.subheader("🔑 API配置")
    tavily_key = st.text_input(
        "Tavily API密钥",
        type="password",
        placeholder="输入你的Tavily API密钥",
        help="从 https://tavily.com 获取免费密钥"
    )
    
    st.markdown("---")
    
    # 功能选择
    st.subheader("🎯 功能选项")
    show_weather = st.checkbox("显示天气信息", value=True)
    show_attractions = st.checkbox("显示景点推荐", value=True)
    result_count = st.slider("推荐景点数量", 1, 10, 5)
    
    st.markdown("---")
    
    # 使用说明
    st.subheader("📖 使用指南")
    with st.expander("点击查看详细说明", expanded=True):
        st.info("""
        **三步使用：**
        1. 🔑 在左侧输入Tavily API密钥
        2. 🏙️ 在主界面输入城市名称
        3. 🚀 点击"开始智能规划"按钮
        
        **功能说明：**
        - 天气查询：获取实时天气数据
        - 景点推荐：基于天气智能推荐
        - 详细说明：点击景点查看详情
        """)
    
    st.markdown("---")
    st.caption("版本 1.0 | 由Streamlit驱动")

# ============ 主界面区域 ============
col1, col2 = st.columns([1, 1.5])

with col1:
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.subheader("📍 目的地选择")
    
    # 城市输入
    city = st.text_input(
        "输入城市名称",
        value="北京",
        placeholder="例如：北京、上海、东京、巴黎...",
        help="支持中文和英文城市名"
    )
    
    # 日期选择（可选）
    st.subheader("📅 出行时间")
    travel_date = st.date_input("计划出行日期")
    
    # 出行偏好
    st.subheader("❤️ 您的偏好")
    preference = st.radio(
        "更倾向于：",
        ["文化历史", "自然风光", "美食购物", "休闲放松"]
    )
    
    st.markdown('</div>', unsafe_allow_html=True)
    
    # 开始规划按钮
    if st.button("🚀 开始智能规划", type="primary", use_container_width=True):
        if not tavily_key:
            st.error("请先在左侧输入Tavily API密钥！")
            st.stop()

with col2:
    # 结果显示区域
    results_placeholder = st.empty()
    
    # 当点击按钮时，显示规划结果
    if 'city' in locals() and tavily_key:
        with results_placeholder.container():
            # 进度显示
            progress_bar = st.progress(0)
            status_text = st.empty()
            
            # ============ 第一步：查询天气 ============
            if show_weather:
                status_text.text("🌤️ 正在查询天气信息...")
                progress_bar.progress(25)
                time.sleep(0.5)  # 模拟加载
                
                try:
                    weather_url = f"https://wttr.in/{city}?format=j1"
                    weather_response = requests.get(weather_url, timeout=10)
                    weather_data = weather_response.json()
                    
                    current = weather_data['current_condition'][0]
                    weather_desc = current['weatherDesc'][0]['value']
                    temperature = current['temp_C']
                    humidity = current['humidity']
                    wind_speed = current['windspeedKmph']
                    
                    weather_info = f"""
                    **{city}实时天气报告**
                    - 🌡️ 温度：{temperature}°C
                    - 🌤️ 天气：{weather_desc}
                    - 💧 湿度：{humidity}%
                    - 💨 风速：{wind_speed} km/h
                    """
                    
                    # 天气建议
                    if "雨" in weather_desc or "雪" in weather_desc:
                        weather_advice = "🌧️ 建议携带雨具，选择室内活动"
                    elif temperature > 30:
                        weather_advice = "🔥 天气炎热，注意防晒防暑"
                    elif temperature < 10:
                        weather_advice = "❄️ 天气较冷，注意保暖"
                    else:
                        weather_advice = "😊 天气宜人，适合户外活动"
                    
                except Exception as e:
                    weather_info = f"无法获取{city}的天气信息：{str(e)}"
                    weather_advice = ""
            
            # ============ 第二步：搜索景点 ============
            if show_attractions:
                status_text.text("🔍 正在搜索景点推荐...")
                progress_bar.progress(50)
                time.sleep(0.5)
                
                try:
                    tavily = TavilyClient(api_key=tavily_key)
                    
                    # 构建智能搜索词
                    base_query = f"{city} {preference} 旅游景点"
                    
                    if 'weather_advice' in locals() and "室内" in weather_advice:
                        search_query = f"{city} 室内 {preference} 活动"
                    else:
                        search_query = base_query
                    
                    # 执行搜索
                    search_response = tavily.search(
                        query=search_query,
                        search_depth="basic",
                        max_results=result_count
                    )
                    
                    attractions = search_response.get('results', [])
                    
                    if attractions:
                        attractions_list = []
                        for idx, place in enumerate(attractions, 1):
                            place_info = {
                                "id": idx,
                                "title": place.get('title', f"景点{idx}"),
                                "description": place.get('content', '暂无详细描述'),
                                "url": place.get('url', '#')
                            }
                            attractions_list.append(place_info)
                    
                except Exception as e:
                    attractions_list = []
                    st.error(f"搜索失败：{str(e)}")
            
            # ============ 第三步：生成最终报告 ============
            status_text.text("📊 生成智能旅行报告...")
            progress_bar.progress(75)
            time.sleep(0.5)
            
            # 显示天气信息
            if show_weather:
                with st.expander("📰 天气报告", expanded=True):
                    st.markdown(weather_info)
                    if weather_advice:
                        st.success(weather_advice)
            
            # 显示景点推荐
            if show_attractions and attractions_list:
                st.subheader(f"🏆 为您推荐{len(attractions_list)}个景点")
                
                for attraction in attractions_list:
                    with st.expander(f"{attraction['id']}. {attraction['title']}", expanded=False):
                        st.markdown(f"**简介**：{attraction['description'][:200]}...")
                        
                        # 评分和标签（模拟数据）
                        col_a, col_b, col_c = st.columns(3)
                        with col_a:
                            st.metric("推荐指数", "⭐" * min(5, attraction['id']))
                        with col_b:
                            st.metric("预计游览", f"{attraction['id'] * 0.5 + 1}小时")
                        with col_c:
                            st.metric("热门程度", f"{attraction['id'] * 20 + 30}%")
                        
                        # 操作按钮
                        btn1, btn2 = st.columns(2)
                        with btn1:
                            if st.button(f"📍 查看详情", key=f"detail_{attraction['id']}"):
                                st.session_state[f"show_detail_{attraction['id']}"] = True
                        with btn2:
                            if st.button(f"❤️ 加入行程", key=f"add_{attraction['id']}"):
                                st.success(f"已将【{attraction['title']}】加入行程")
            
            # 行程总结
            status_text.text("🎉 规划完成！")
            progress_bar.progress(100)
            time.sleep(0.3)
            
            st.markdown("---")
            st.subheader("📋 行程总结")
            
            summary_col1, summary_col2 = st.columns(2)
            with summary_col1:
                st.info(f"""
                **目的地**：{city}
                **出行日期**：{travel_date}
                **天气状况**：{weather_desc if 'weather_desc' in locals() else '未知'}
                **推荐类型**：{preference}
                """)
            
            with summary_col2:
                st.success("""
                **智能建议**：
                - 根据天气调整着装
                - 提前查看景点开放时间
                - 建议错峰出行
                - 保存紧急联系方式
                """)
            
            # 下载按钮（模拟）
            st.download_button(
                label="📥 下载行程计划",
                data=f"# {city}旅行计划\n\n## 天气：{weather_desc}\n## 推荐景点数：{len(attractions_list) if attractions_list else 0}",
                file_name=f"{city}_旅行计划.md",
                mime="text/markdown"
            )
            
            # 庆祝效果
            st.balloons()
            st.snow()

# ============ 页脚 ============
st.markdown("---")
footer_col1, footer_col2, footer_col3 = st.columns(3)
with footer_col1:
    st.caption("© 2024 智能旅行助手")
with footer_col2:
    st.caption("数据来源：wttr.in & Tavily Search")
with footer_col3:
    if st.button("🔄 重置页面"):
        st.rerun()