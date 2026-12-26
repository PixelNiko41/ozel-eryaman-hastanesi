from datetime import date, timedelta
import html
import random
import matplotlib.pyplot as plt
import seaborn as sns
import sqlite3
import streamlit as st

st.set_page_config(page_title="Özel Eryaman Hastanesi", page_icon="🏥", layout="centered")

st.markdown(
    """
    <style>
    .stApp {
        background-color: #ffffff;
        background-image: linear-gradient(rgba(255, 255, 255, 0.4), rgba(0, 0, 0, 0.8)), url("https://eryaman.bilgiemlak.com.tr/uploads/9c6a44902f199409ee96368094693f64.jpg");
        background-size: cover;
        background-position: center;
        background-attachment: fixed;
    }

    h1, h2, h3, .stMarkdown p {
        color: #ffffff !important;
        text-shadow: 0 2px 4px rgba(0,0,0,0.5);
    }
    
    /* Selectbox ve DateInput üzerindeki başlıkları (label) beyaz yapar */
    div[data-testid="stSelectbox"] label, div[data-testid="stDateInput"] label {
        color: #ffffff !important;
        text-shadow: 0 2px 4px rgba(0,0,0,0.5);
        font-weight: 600;
    }
    
    div[data-testid="stForm"] {
        background: #ffffff !important;
        background-color: #ffffff !important;
        padding: 35px;
        border-radius: 20px;
        box-shadow: 0 10px 30px rgba(0, 0, 0, 0.7);
        border: 1px solid #e0e0e0;
    }

    .hasta-karti {
        background-color: #ffffff !important;
        background: #ffffff !important;
        padding: 20px !important;
        border-radius: 15px !important;
        box-shadow: 0 4px 15px rgba(0,0,0,0.15) !important;
        border: 1px solid #e0e0e0 !important;
        margin-bottom: 15px !important;
        color: #333333 !important;
    }

    div[data-testid="stTextInput"] input, div[data-testid="stTextArea"] textarea, div[data-testid="stDateInput"] input, div[data-testid="stSelectbox"] div[data-baseweb="select"] {
        background-color: #f1f3f5 !important;
        color: #000000 !important;
        border-radius: 8px;
        border: 1px solid #ced4da;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

baglanti = sqlite3.connect("hastane.db", check_same_thread=False)
cursor = baglanti.cursor()

cursor.execute("""
    CREATE TABLE IF NOT EXISTS hastalar (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        tc TEXT,
        ad_soyad TEXT,
        bolum TEXT,
        telefon TEXT,
        tarih TEXT,
        saat TEXT,
        UNIQUE(bolum, tarih, saat)
    )
""")
baglanti.commit()

DOKTORLAR = {
    "romanov": {"sifre": "123", "bolum": "Kulak Burun Boğaz -Dr. Romanov", "ad": "Dr. Romanov"},
    "strange": {"sifre": "123", "bolum": "Cerrahi -Dr. Strange", "ad": "Dr. Strange"},
    "evil": {"sifre": "123", "bolum": "Cildiye -Dr. Evil", "ad": "Dr. Evil"},
    "doom": {"sifre": "123", "bolum": "Dahiliye -Dr. Doom", "ad": "Dr. Doom"},
    "abuzer": {"sifre": "123", "bolum": "Kardiyoloji -Dr. Abuzer Kömürcü", "ad": "Dr. Abuzer Kömürcü"},
}

if "giris_yapan" not in st.session_state:
  st.session_state.giris_yapan = None

def rastgele_50_hasta_ekle(hedef_bolum):
  ad_listesi = [
      "Ahmet",
      "Mehmet",
      "Ayşe",
      "Fatma",
      "Can",
      "Polat",
      "Zeynep",
      "Mustafa",
      "Elif",
      "Burak",
      "Merve",
      "Bora",
      "Numan",
      "Oranga",
      "Fat",
      "Taha",
      "Bonzu",
      "Isaac",
      "Tavuk",
      "Majin",
      "Rick",
      "Josefh",
      "Kocaman",
      "Son",
      "Mr",
      "Mesut",
      "Kara",
      "Limon",
      "Guts",
      "Cem",
      "Ferhat",
      "Gecko",
      "Peter",
      "Deli",
      "Beyaz",
  ]
  soyad_listesi = [
      "Yılmaz",
      "Kaya",
      "Demir",
      "Şahin",
      "Çelik",
      "Öztürk",
      "Aydın",
      "Arslan",
      "Sarıkaya",
      "Alemdar",
      "Cat",
      "Bastard",
      "Pippinpaddleopsicopolis",
      "Moriah",
      "At",
      "Buu",
      "Astley",
      "Mengele",
      "Uçuran",
      "Cvelek",
      "Goku",
      "Canavar",
      "Scatman",
      "Komiser",
      "Kaçan",
      "Griffith",
      "Adam",
      "Karaca",
      "White",
  ]
  saat_listesi = ["09:00", "10:00", "11:00", "13:00", "14:00", "15:00", "16:00"]
  bugun = date.today()

  musait_slotlar = []
  for gun_ekle in range(15):
    tarih_str = str(bugun + timedelta(days=gun_ekle))
    for saat in saat_listesi:
      musait_slotlar.append((tarih_str, saat))

  cursor.execute("SELECT tarih, saat FROM hastalar WHERE bolum = ?", (hedef_bolum,))
  dolu_olanlar = set(cursor.fetchall())

  bos_slotlar = [slot for slot in musait_slotlar if slot not in dolu_olanlar]
  random.shuffle(bos_slotlar)

  eklenecek_sayi = min(50, len(bos_slotlar))

  for i in range(eklenecek_sayi):
    tarih, saat = bos_slotlar[i]
    tc = str(random.randint(10000000000, 99999999999))
    ad_soyad = f"{random.choice(ad_listesi)} {random.choice(soyad_listesi)}"
    telefon = f"05{random.randint(300000000, 599999999)}"

    try:
      cursor.execute(
          "INSERT INTO hastalar (tc, ad_soyad, bolum, telefon, tarih, saat)"
          " VALUES (?, ?, ?, ?, ?, ?)",
          (tc, ad_soyad, hedef_bolum, telefon, tarih, saat),
      )
    except sqlite3.IntegrityError:
      continue
  baglanti.commit()

st.sidebar.title("🏥 Özel Eryaman Hastanesi")
secim = st.sidebar.radio("Menü", ["Hasta Kayıt Ekranı", "Doktor Giriş Paneli"])

if secim == "Hasta Kayıt Ekranı":
  st.title("📋 Hasta Randevu Formu")

  bolum_secenekleri = [doktor["bolum"] for doktor in DOKTORLAR.values()]
  secilen_bolum = st.selectbox("Muayene Bölümü Seçin", bolum_secenekleri, key="ana_bolum_secimi")

  col_t1, col_t2 = st.columns(2)
  with col_t1:
    secilen_tarih = st.date_input(
        "Randevu Tarihi",
        min_value=date.today(),
        max_value=date.today() + timedelta(days=30),
        key="ana_tarih_secimi",
    )

  secilen_tarih_str = str(secilen_tarih)

  cursor.execute("SELECT saat FROM hastalar WHERE bolum = ? AND tarih = ?",(secilen_bolum, secilen_tarih_str),)
  dolu_saatler_db = [r[0] for r in cursor.fetchall()]

  tum_saatler = ["09:00", "10:00", "11:00", "13:00", "14:00", "15:00", "16:00"]
  secilebilir_saatler = [s for s in tum_saatler if s not in dolu_saatler_db]

  with col_t2:
    if secilebilir_saatler:
      secilen_saat = st.selectbox(
          "Randevu Saati Seçin", secilebilir_saatler, key="ana_saat_secimi")
    else:
      secilen_saat = st.selectbox(
          "Randevu Saati Seçin",
          ["Bu tarihte boş saat kalmadı"],
          disabled=True,
          key="ana_saat_dolu",)

  with st.form("hasta_formu"):
    tc = st.text_input("TC Kimlik Numarası (11 Hane)", key="form_tc")
    ad_soyad = st.text_input("Ad Soyad", key="form_ad")
    telefon = st.text_input("Telefon (05XXXXXXXXX)", key="form_telefon")

    kayit_buton = st.form_submit_button("Randevu Oluştur")

    if kayit_buton:
      tc_temiz = tc.strip()
      tel_temiz = telefon.strip()

      if not tc_temiz or not ad_soyad.strip() or not tel_temiz:
        st.error("⚠️ Lütfen boş alan bırakmayın.")
      elif not tc_temiz.isdigit() or len(tc_temiz) != 11:
        st.error("⚠️ TC Kimlik Numarası 11 haneli rakamlardan oluşmalıdır.")
      elif (
          not tel_temiz.isdigit()
          or not tel_temiz.startswith("05")
          or len(tel_temiz) not in [10, 11]
      ):
        st.error("⚠️ Telefon numarası '05' ile başlamalı ve geçerli uzunlukta olmalıdır.")
      elif not secilebilir_saatler:
        st.error( "⚠️ Seçtiğiniz tarihte boş saat bulunmamaktadır. Lütfen başka bir gün seçiniz.")
      else:
        try:
          cursor.execute(
              "INSERT INTO hastalar (tc, ad_soyad, bolum, telefon, tarih,"
              " saat) VALUES (?, ?, ?, ?, ?, ?)",
              (
                  tc_temiz,
                  ad_soyad.strip(),
                  secilen_bolum,
                  tel_temiz,
                  secilen_tarih_str,
                  secilen_saat,
              ),
          )
          baglanti.commit()
          st.success(
              f"Sayın {html.escape(ad_soyad)}, {secilen_bolum} için"
              f" {secilen_tarih_str} - {secilen_saat} saatine randevunuz"
              " başarıyla oluşturuldu!"
          )
        except sqlite3.IntegrityError:
          st.error("⚠️ Bu tarih ve saat başka bir kullanıcı tarafından az önce alındı. Lütfen başka bir saat seçin.")

elif secim == "Doktor Giriş Paneli":
  st.title("Doktor Portalı")

  if st.session_state.giris_yapan is None:
    with st.form("doktor_giris_formu"):
      k_adi = st.text_input("Kullanıcı Adı", key="doktor_k_adi")
      sifre = st.text_input("Şifre", type="password", key="doktor_sifre")
      giris_buton = st.form_submit_button("Giriş Yap")

      if giris_buton:
        if k_adi in DOKTORLAR and DOKTORLAR[k_adi]["sifre"] == sifre:
          st.session_state.giris_yapan = k_adi
          st.rerun()
        else:
          st.error("Hatalı kullanıcı adı veya şifre!")
  else:
    aktif_doktor = DOKTORLAR[st.session_state.giris_yapan]

    st.markdown(f"""<div class="hasta-karti" style="margin-bottom: 20px;">Hoş geldiniz,""" f" <b>{html.escape(aktif_doktor['ad'])}</b></div>", unsafe_allow_html=True, )

    if st.button("50 Rastgele Hasta Ekle"):
      rastgele_50_hasta_ekle(aktif_doktor["bolum"])
      st.success(f"50 rastgele randevu {aktif_doktor['ad']} için eklendi!")
      st.rerun()

    cursor.execute(
        "SELECT id, tc, ad_soyad, bolum, telefon, tarih, saat FROM hastalar"
        " WHERE bolum = ? ORDER BY tarih ASC, saat ASC",
        (aktif_doktor["bolum"],),
    )
    hastalar = cursor.fetchall()

    st.subheader(f"📅 {aktif_doktor['bolum']} - Randevulu Hastalar")

    if hastalar:
      for h in hastalar:
        col_bilgi, col_buton = st.columns([4, 1])

        with col_bilgi:
          st.markdown(
              f"""<div class="hasta-karti">
                    <b>Tarih/Saat:</b> {html.escape(str(h[5]))} - {html.escape(str(h[6]))}<br>
                    <b>TC:</b> {html.escape(str(h[1]))} &nbsp;|&nbsp; <b>Ad Soyad:</b> {html.escape(str(h[2]))}<br>
                    <b>Telefon:</b> {html.escape(str(h[4]))}
                </div>""",
              unsafe_allow_html=True,
          )

        with col_buton:
          st.write("")
          onay_kutusu = st.checkbox("Onayla", key=f"onay_{h[0]}")
          if st.button("🗑️ Sil", key=f"sil_{h[0]}"):
            if onay_kutusu:
              cursor.execute("DELETE FROM hastalar WHERE id = ?", (h[0],))
              baglanti.commit()
              st.success("Randevu silindi!")
              st.rerun()
            else:
              st.warning("Silmek için onay kutusunu işaretleyin.")
    else:
      st.markdown("""<div class="hasta-karti">Henüz kayıtlı hasta bulunmuyor.</div>""", unsafe_allow_html=True, )

    st.markdown("---")
    st.subheader(f" {aktif_doktor['bolum']} - Günlere Göre Randevu Yoğunluğu")

    cursor.execute(
        "SELECT tarih, COUNT(*) FROM hastalar WHERE bolum = ? GROUP BY tarih"
        " ORDER BY tarih ASC",
        (aktif_doktor["bolum"],),
    )
    grafik_verisi = cursor.fetchall()

    if grafik_verisi:
      tarihler = [v[0] for v in grafik_verisi]
      sayilar = [v[1] for v in grafik_verisi]

      fig, ax = plt.subplots(figsize=(9, 4))
      sns.barplot(
          x=tarihler,
          y=sayilar,
          ax=ax,
          palette="Blues_d",
          hue=tarihler,
          legend=False,
      )

      ax.set_title("Günlük Randevu Dağılımı", color="white", fontsize=12, weight="bold")
      ax.set_xlabel("Tarihler", color="white")
      ax.set_ylabel("Hasta Sayısı", color="white")
      ax.tick_params(colors="white", rotation=30)

      fig.patch.set_alpha(0.0)
      ax.patch.set_alpha(0.0)

      for spine in ax.spines.values():
        spine.set_edgecolor("white")

      st.pyplot(fig)
      plt.close(fig)
    else:
      st.markdown("""<div class="hasta-karti">Grafik oluşturmak için randevu bulunmuyor.</div>""", unsafe_allow_html=True,)

    st.markdown("---")
    if st.button("Çıkış Yap"):
      st.session_state.giris_yapan = None
      st.rerun()