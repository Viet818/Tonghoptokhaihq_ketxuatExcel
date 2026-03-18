import streamlit as st
import xml.etree.ElementTree as ET
import pandas as pd
import io

# Custom CSS for Premium Look
st.set_page_config(page_title="XML Aggregator Pro", page_icon="📊", layout="wide")

def local_css():
    st.markdown("""
        <style>
        .main {
            background-color: #f8f9fa;
        }
        .stButton>button {
            width: 100%;
            border-radius: 5px;
            height: 3em;
            background-color: #007bff;
            color: white;
            font-weight: bold;
        }
        .stButton>button:hover {
            background-color: #0056b3;
            color: white;
        }
        .css-1kyxreq {
            justify-content: center;
        }
        div[data-testid="stMetricValue"] {
            font-size: 1.8rem;
            color: #007bff;
        }
        .header-style {
            font-family: 'Inter', sans-serif;
            font-weight: 800;
            color: #1e293b;
            text-align: center;
            padding: 1rem;
            background: linear-gradient(90deg, #f1f5f9 0%, #cbd5e1 100%);
            border-radius: 10px;
            margin-bottom: 2rem;
        }
        </style>
    """, unsafe_allow_html=True)

def parse_xml_file(file_obj):
    try:
        # Streamlit uploaded files are bytes-like
        xml_content = file_obj.read()
        root = ET.fromstring(xml_content)
        
        # Helper to get text safely
        def get_text(tag, parent=root):
            elem = parent.find(tag)
            return elem.text if elem is not None else ""

        # Extracting sender (Exporter) info
        sender = root.find("NGUOI_XUAT_KHAU")
        mst = get_text("MA_SO_THUE", sender) if sender is not None else ""
        ten_export = get_text("TEN", sender) if sender is not None else ""

        data = {
            "Số tờ khai": get_text("SO_TK"),
            "Ngày đăng ký": get_text("NGAY_DK"),
            "Ngày hàng hóa qua KVGS": get_text("NGAY_HH_QUA_KVGS"),
            "Mã loại hình": get_text("MA_LH"),
            "Tên hải quan": get_text("TEN_HQ"),
            "MST người xuất khẩu": mst,
            "Tên người xuất khẩu": ten_export,
            "Số hóa đơn": get_text("SO_HOA_DON"),
            "Tổng trị giá hóa đơn": get_text("TONG_TRI_GIA_HOA_DON"),
            "Đơn vị tính": get_text("NGUYEN_TE_TONG_TRI_GIA_HOA_DON")
        }
        return data
    except Exception as e:
        return None

def main():
    local_css()
    
    st.markdown("<div class='header-style'><h1>📊 XML Aggregator Pro</h1><p>Tổng hợp tờ khai hải quan nhanh chóng & chuyên nghiệp</p></div>", unsafe_allow_html=True)
    
    st.sidebar.header("Cấu hình")
    uploaded_files = st.file_uploader("Tải lên các file XML của bạn", type="xml", accept_multiple_files=True)
    
    if uploaded_files:
        st.info(f"Đã tải lên {len(uploaded_files)} file.")
        
        all_data = []
        progress_bar = st.progress(0)
        
        for i, file in enumerate(uploaded_files):
            data = parse_xml_file(file)
            if data:
                all_data.append(data)
            progress_bar.progress((i + 1) / len(uploaded_files))
            
        if all_data:
            df = pd.DataFrame(all_data)
            
            st.subheader("Xem trước dữ liệu")
            st.dataframe(df, use_container_width=True)
            
            # Summary Metrics
            col1, col2, col3 = st.columns(3)
            col1.metric("Tổng số tờ khai", len(df))
            col2.metric("Số loại hình", df["Mã loại hình"].nunique())
            col3.metric("Tổng trị giá", f"{pd.to_numeric(df['Tổng trị giá hóa đơn'], errors='coerce').sum():,.2f}")
            
            # Excel Export
            output = io.BytesIO()
            with pd.ExcelWriter(output, engine='openpyxl') as writer:
                df.to_excel(writer, index=False, sheet_name='TongHop')
            
            st.download_button(
                label="📥 Tải về file Excel kết quả",
                data=output.getvalue(),
                file_name="tong_hop_hai_quan.xlsx",
                mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
            )
            st.success("Xử lý hoàn tất! Bạn có thể tải file về ngay.")
        else:
            st.error("Không thể đọc được dữ liệu từ các file đã chọn. Vui lòng kiểm tra lại định dạng XML.")
    else:
        st.write("---")
        st.warning("Vui lòng tải lên ít nhất một file XML để bắt đầu.")
        st.image("https://img.freepik.com/free-vector/upload-concept-illustration_114360-120.jpg", width=400)

if __name__ == "__main__":
    main()
