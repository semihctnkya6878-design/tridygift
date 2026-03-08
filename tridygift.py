import streamlit as st

# Sayfa Ayarları
st.set_page_config(page_title="TriDyGift | 3D Hediye Dünyası", page_icon="🎁")

# Başlık ve Logo Alanı
st.title("🖨️ TriDyGift")
st.subheader("Hayallerini 3 Boyutlu Gerçeğe Dönüştürüyoruz")

# Üst Menü (Görsel ve Tanıtım)
st.image("https://images.unsplash.com/photo-1581092160562-40aa08e78837?auto=format&fit=crop&q=80&w=1000", caption="Özel Tasarım 3D Baskılar")

st.markdown("---")

# Hizmetlerimiz Bölümü (Yan Yana 3 Kolon)
col1, col2, col3 = st.columns(3)

with col1:
    st.info("🖼️ **Resim Baskı**")
    st.write("Anılarını ışıkla canlandırıyoruz (Lithophane).")

with col2:
    st.success("🤖 **Özel Figür**")
    st.write("Favori karakterlerin veya kendi tasarımın.")

with col3:
    st.warning("🎁 **Hediye Kutusu**")
    st.write("Kişiye özel lüks hediye çözümleri.")

st.markdown("---")
st.markdown("---")
st.header("✨ Öne Çıkan Ürünlerimiz")

# 3 tane yan yana ürün fotoğrafı yeri açalım
col_urun1, col_urun2, col_urun3 = st.columns(3)

with col_urun1:
    st.image("https://placehold.co/400x400?text=Lithophane+Ornek", caption="Işıklı Resim (Lithophane)")
    st.write("Fiyat: 250 TL'den başlayanlarla")

with col_urun2:
    st.image("https://placehold.co/400x400?text=3D+Figur", caption="Kişiye Özel Figür")
    st.write("Fiyat: Tasarıma göre değişir")

with col_urun3:
    st.image("https://placehold.co/400x400?text=Hediye+Kutusu", caption="Dekoratif Kutular")
    st.write("Fiyat: 150 TL")

# Sipariş ve Resim Yükleme Alanı
st.header("📩 Sipariş Oluştur")
isim = st.text_input("Adın Soyadın")
dosya = st.file_uploader("Basılmasını istediğin resmi veya 3D dosyayı seç (STL/JPG)", type=['png', 'jpg', 'stl'])

if st.button("Teklif Al"):
    if isim and dosya:
        st.balloons()
        st.success(f"Harika {isim}! Dosyanı aldık. TriDyGift ekibi seninle iletişime geçecek.")
    else:
        st.error("Kanka önce ismini yazıp dosyayı yüklemen lazım!")
        # Kodun en başına şunu ekle (Listeyi tutmak için)
if 'siparisler' not in st.session_state:
    st.session_state.siparisler = []

# Butona basıldığı yerdeki kodu şöyle güncelle:
if st.button("Teklif Al"):
    if isim and dosya:
        yeni_siparis = {"Müşteri": isim, "Dosya": dosya.name}
        st.session_state.siparisler.append(yeni_siparis)
        st.balloons()
        st.success("Sipariş talebi alındı!")

# Sayfanın en altına yönetici paneli gibi bir yer yapalım (Sadece sen gör)
if st.checkbox("Gelen Siparişleri Göster (Yönetici)"):
    st.write(st.session_state.siparisler)

# Alt Bilgi
st.sidebar.title("TriDyGift İletişim")
st.sidebar.write("📍 Bursa / Türkiye")
st.sidebar.write("📧 info@tridygift.com")