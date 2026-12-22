import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="Quản lý điểm sinh viên", page_icon="🎓", layout="wide")

# DỮ LIỆU MẪU: có thể thay bằng dữ liệu của lớp
du_lieu = {
    "Ho_ten": ["An", "Bình", "Chi", "Dũng", "Hà", "Lan", "Minh", "Nam", "Phúc", "Trang"],
    "Chuyen_can": [8.0, 9.0, 7.5, 8.5, 9.0, 7.0, 8.0, 7.5, 8.5, 9.5],
    "Giua_ky":    [7.5, 8.0, 8.5, 7.0, 8.0, 6.5, 9.0, 7.0, 8.0, 9.0],
    "Cuoi_ky":    [8.0, 8.5, 7.0, 9.0, 7.5, 7.0, 8.5, 8.0, 8.0, 9.5],
}
df = pd.DataFrame(du_lieu)
df["Tong_ket"] = (0.2 * df["Chuyen_can"] + 0.3 * df["Giua_ky"] + 0.5 * df["Cuoi_ky"]).round(2)

def xep_loai(diem):
    if diem >= 8.5:
        return "Giỏi"
    elif diem >= 7.0:
        return "Khá"
    elif diem >= 5.0:
        return "Trung bình"
    return "Yếu"

df["Xep_loai"] = df["Tong_ket"].apply(xep_loai)

st.title("QUẢN LÝ ĐIỂM SINH VIÊN")
st.write("Bảng điểm, thống kê kết quả học tập và tra cứu điểm từng sinh viên.")

st.subheader("1. Bảng điểm của 10 sinh viên")
bang_hien_thi = df.rename(columns={
    "Ho_ten": "Họ tên", "Chuyen_can": "Chuyên cần",
    "Giua_ky": "Giữa kỳ", "Cuoi_ky": "Cuối kỳ",
    "Tong_ket": "Tổng kết", "Xep_loai": "Xếp loại"
})
st.dataframe(bang_hien_thi, use_container_width=True, hide_index=True)

st.subheader("2. Thống kê kết quả")
sv_max = df.loc[df["Tong_ket"].idxmax()]
sv_min = df.loc[df["Tong_ket"].idxmin()]
so_sv_dat = int((df["Tong_ket"] >= 5).sum())
c1, c2, c3, c4 = st.columns(4)
c1.metric("Điểm trung bình lớp", f'{df["Tong_ket"].mean():.2f}')
c2.metric("Điểm cao nhất", f'{sv_max["Tong_ket"]:.2f}', str(sv_max["Ho_ten"]))
c3.metric("Điểm thấp nhất", f'{sv_min["Tong_ket"]:.2f}', str(sv_min["Ho_ten"]))
c4.metric("Số sinh viên đạt", f"{so_sv_dat}/10")

st.subheader("3. Tra cứu thông tin sinh viên")
ten_chon = st.selectbox("Chọn một sinh viên", df["Ho_ten"].tolist())
sv = df.loc[df["Ho_ten"] == ten_chon].iloc[0]
a, b, c, d, e = st.columns(5)
a.metric("Chuyên cần", f'{sv["Chuyen_can"]:.1f}')
b.metric("Giữa kỳ", f'{sv["Giua_ky"]:.1f}')
c.metric("Cuối kỳ", f'{sv["Cuoi_ky"]:.1f}')
d.metric("Tổng kết", f'{sv["Tong_ket"]:.2f}')
e.metric("Xếp loại", str(sv["Xep_loai"]))

st.subheader("4. Biểu đồ điểm tổng kết")
fig, ax = plt.subplots(figsize=(10, 5))
ax.bar(df["Ho_ten"], df["Tong_ket"])
ax.set_title("ĐIỂM TỔNG KẾT CỦA 10 SINH VIÊN")
ax.set_xlabel("Họ tên sinh viên")
ax.set_ylabel("Điểm tổng kết")
ax.set_ylim(0, 10)
ax.grid(axis="y", linestyle="--", alpha=0.4)
fig.tight_layout()
st.pyplot(fig)

st.markdown("---")
st.caption("Người thực hiện: [HỌ VÀ TÊN] | MSSV: [MÃ SỐ SINH VIÊN]")
