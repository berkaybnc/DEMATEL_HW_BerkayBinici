import streamlit as st
import pandas as pd
from dematel_engine import DematelAnalysis
import io

st.set_page_config(page_title="DEMATEL Analiz Paneli", layout="wide")

st.title("📊 DEMATEL Karar Destek Sistemi")
st.markdown("""
Bu uygulama, kriterler arasındaki etkileşimleri analiz etmek için **DEMATEL** yöntemini kullanır.
Sol taraftaki panelden CSV dosyanızı yükleyerek analizi başlatabilirsiniz.
""")

# Yan Menü: Dosya Yükleme
st.sidebar.header("Veri Girişi")
uploaded_file = st.sidebar.file_uploader("İlişki Matrisi (CSV) Yükle", type=["csv"])

if uploaded_file is not None:
    try:
        # Veriyi oku
        df_input = pd.read_csv(uploaded_file, index_col=0)
        st.sidebar.success("Dosya başarıyla yüklendi!")
        
        # Analizi Başlat
        dm = DematelAnalysis(df_input.values, df_input.columns.tolist())
        results = dm.calculate()
        
        # Sekmeler oluştur
        tab1, tab2, tab3 = st.tabs(["📈 Analiz Sonuçları", "🔍 İlişki Detayları", "📄 Veri Kontrolü"])
        
        with tab1:
            col1, col2 = st.columns([1, 1])
            
            with col1:
                st.subheader("Kriter İstatistikleri")
                df_results = pd.DataFrame({
                    "Kriter": dm.criteria,
                    "D (Etki Eden)": dm.D,
                    "R (Etki Edilen)": dm.R,
                    "D+R (Önem)": dm.D_plus_R,
                    "D-R (Net Etki)": dm.D_minus_R,
                    "Tür": ["Neden (Cause)" if val > 0 else "Sonuç (Effect)" for val in dm.D_minus_R]
                })
                st.dataframe(df_results.style.background_gradient(subset=['D+R (Önem)'], cmap='YlGnBu'), use_container_width=True)
                
                # Excel İndirme Butonu
                output = io.BytesIO()
                dm.export_to_excel(output)
                st.download_button(
                    label="📥 Excel Raporunu İndir",
                    data=output.getvalue(),
                    file_name="dematel_analiz_sonuclari.xlsx",
                    mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
                )
            
            with col2:
                st.subheader("Neden-Sonuç Diyagramı")
                fig = dm.plot_diagram()
                st.pyplot(fig)
        
        with tab2:
            st.subheader(f"Anlamlı İlişkiler (Eşik Değer: {dm.threshold:.4f})")
            sig_relations = dm.get_significant_relations()
            if sig_relations:
                df_sig = pd.DataFrame(sig_relations, columns=["Kaynak Kriter", "Hedef Kriter", "Etki Gücü"])
                st.table(df_sig.sort_values(by="Etki Gücü", ascending=False))
            else:
                st.info("Eşik değer üzerinde anlamlı ilişki bulunamadı.")
            
            st.subheader("Toplam İlişki Matrisi (T)")
            df_t = pd.DataFrame(dm.T, index=dm.criteria, columns=dm.criteria)
            st.dataframe(df_t, use_container_width=True)

        with tab3:
            st.subheader("Yüklenen Ham Veri")
            st.dataframe(df_input, use_container_width=True)
            
    except Exception as e:
        st.error(f"Bir hata oluştu: {e}")
else:
    st.info("Lütfen sol taraftaki menüden bir CSV dosyası yükleyin.")
    st.markdown("### Örnek CSV Formatı:")
    example_df = pd.DataFrame({
        "Criteria": ["Kriter 1", "Kriter 2"],
        "Kriter 1": [0, 3],
        "Kriter 2": [1, 0]
    })
    st.table(example_df)
