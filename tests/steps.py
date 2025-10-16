from core.executor import scroll_until_found_any
# --- Steps ---
wa_xpaths = [
    '//android.widget.TextView[@resource-id="com.whatsapp.w4b:id/message_text" and contains(@text,"Tauhid")]',
    '//android.widget.TextView[@resource-id="com.whatsapp.w4b:id/message_text" and contains(@text,"Eni Masruroh")]',
    '//android.widget.TextView[@resource-id="com.whatsapp.w4b:id/message_text" and contains(@text,"Andri")]',
    '//android.widget.TextView[@resource-id="com.whatsapp.w4b:id/message_text" and contains(@text,"hj. Siti mulyati")]',

]


steps = [
    {"name": "Buka Shopee", "type": "app", "value": "com.shopee.id", "delay": 3},
   {"name": "Klik Home", "type": "xpath", "value": "//android.widget.ImageView[@content-desc='tab_bar_button_home']", "delay": 2},
    {"name": "Tutup popup banner", "type": "click_if_present",
     "check": "//android.view.ViewGroup[@resource-id='popup_banner_image']/android.widget.ImageView",
     "value": "(//android.view.ViewGroup[@resource-id='com.shopee.id:id/dre_view_container'])[2]/android.widget.FrameLayout/android.view.ViewGroup/android.widget.FrameLayout/android.view.ViewGroup/android.view.ViewGroup[3]/android.widget.ImageView", "delay": 2},
    {"name": "Klik Keranjang", "type": "id", "value": "com.shopee.id:id/cart_btn", "delay": 2},
    {"name": "Klik Kardus (PDP)", "type": "xpath", "value": "//android.widget.TextView[@text='AMJ MILKCOW ANNAJAH - Kardus saja ya gaes ya jual kardus packing']", "delay": 2},
    {"name": "Tambah ke keranjang (kardus)", "type": "xpath", "value": "//android.view.ViewGroup[@resource-id='buttonProductAddCart']/android.widget.ImageView", "delay": 2},
    {"name": "Pilih ukuran Besar", "type": "xpath", "value": "(//android.view.ViewGroup[@resource-id='buttonOption_unselected'])[2]", "delay": 3},
    {"name": "Masukkan Keranjang Kardus", "type": "xpath", "value": "//android.widget.TextView[@text='Masukkan Keranjang']", "delay": 2},
    {"name": "Klik Keranjang lagi", "type": "xpath", "value": "//android.view.ViewGroup[@resource-id='buttonActionBarView']/android.view.ViewGroup/android.widget.ImageView", "delay": 2},
    #{"name": "Klik Susu AMJ (PDP)", "type": "xpath", "value": "//android.widget.TextView[@text='Amj Milkcow Annajah Milkgoat Amj 20 Susu Kambing Etawa Nyeri Sendi 1kg']", "delay": 2},
     {"name": "Klik Susu AMJ (PDP)", "type": "xpath", "value": "//android.widget.ImageView[@resource-id='imageItem_id-11134207-7rasl-m378y8d9jqok46']", "delay": 2},
    #{"name": "Klik Susu AMJ (PDP)", "type": "xpath", "value": "//android.widget.TextView[@text='etawa amj20 strawber']", "delay": 2},
   
 
    {"name": "Klik Share PDP", "type": "xpath", "value": "(//android.view.ViewGroup[@resource-id='buttonActionBarIconItem'])[2]/android.widget.ImageView", "delay": 2},
    {"name": "Klik Salin Link", "type": "xpath", "value": "//android.widget.FrameLayout[@resource-id='android:id/content']/android.widget.FrameLayout/android.widget.FrameLayout/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup[2]/android.view.ViewGroup/android.widget.HorizontalScrollView[3]/android.view.ViewGroup/android.view.ViewGroup[1]/android.view.ViewGroup/android.view.ViewGroup/android.widget.ImageView", "delay": 2},
    {"name": "Buka Mova", "type": "app", "value": "com.shop.mova", "delay": 3},
  {"name": "Klik Cek Cashback Mova", "type": "coord", "x": 905, "y": 2115, "delay": 4},
  {"name": "Klik Pesan di Shopee (Mova)", "type": "coord", "x": 765, "y": 2141, "delay": 4},
   # {"name": "Klik Cek Cashback Mova", "type": "coord", "x": 847, "y": 2121, "delay": 15},
   # {"name": "Klik Pesan di Shopee (Mova)", "type": "coord", "x": 847, "y": 2121, "delay": 10},
    {"name": "Tambah ke keranjang", "type": "xpath", "value": "//android.view.ViewGroup[@resource-id='buttonProductAddCart']/android.widget.ImageView", "delay": 2},
   # {"name": "Pilih Varian Susu (Less Sugar)", "type": "xpath", "value": "//android.widget.TextView[@text='Etawa Les sugar 1kg']", "delay": 3},
   # {"name": "Klik Susu AMJ (Strawberry)", "type": "xpath", "value": "//android.widget.TextView[@text='etawa amj20 strawber']", "delay": 2},
    {"name": "Pilih Varian Susu (Original)", "type": "xpath", "value": "//android.widget.TextView[@text='ORIGINAL etawa 1kg']", "delay": 2},
    {"name": "Masukkan keranjang", "type": "xpath", "value": "//android.widget.Button", "delay": 3},
    {"name": "Klik Keranjang Pojok kanan atas", "type": "xpath", "value": "//android.view.ViewGroup[@resource-id='buttonActionBarView']/android.view.ViewGroup/android.widget.ImageView", "delay": 3},
   # {"name": "Klik Matikan Checkbox", "type": "xpath", "value": "(//android.view.ViewGroup[@resource-id='buttonCheckBoxChecked'])[1]/android.view.ViewGroup/android.view.ViewGroup", "delay": 2},
   # {"name": "Klik Checkbox Kardus", "type": "xpath", "value": "//android.widget.ScrollView/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup[2]/android.view.ViewGroup/android.view.ViewGroup/android.widget.HorizontalScrollView/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup[1]/android.view.ViewGroup", "delay": 2},
    # {"name": "Klik Checkbox Susu", "type": "xpath", "value": "//android.widget.ScrollView/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup[4]/android.view.ViewGroup/android.view.ViewGroup/android.widget.HorizontalScrollView/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup[1]/android.view.ViewGroup", "delay": 2},
    {"name": "Klik Cek voucher", "type": "xpath", "value": "//android.widget.TextView[@text='Gratis Ongkir']", "delay": 6},
    {"name": "Matikan voucher jika ada", "type": "custom", "value": "voucher", "delay": 3},
    {"name": "Klik OK voucher", "type": "xpath", "value": "//android.widget.TextView[@resource-id='btnOkVoucherSelectionSubmitSection']", "delay": 2},
    {"name": "Klik Checkout", "type": "xpath", "value": "//android.widget.TextView[@resource-id='labelButtonCheckout']", "delay": 2},
    {"name": "Validasi alamat", "type": "xpath", "value": "//android.widget.ScrollView/android.view.ViewGroup/android.view.ViewGroup[1]/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup[2]", "delay": 2},
    {"name": "Klik Ubah Alamat", "type": "xpath", "value": '(//android.widget.TextView[@text="Ubah"])[1]', "delay": 2},
    
    # WA handling section
    {"name":"Buka WhatsApp Business","type":"app","value":"com.whatsapp.w4b","delay":3},
    {"name":"Klik chat grup AMJ","type":"xpath","value":"//android.widget.TextView[@resource-id='com.whatsapp.w4b:id/conversations_row_contact_name' and @text='Orderan AMJ']","delay":2},
    {"name": "Cari orang (scroll)", "type": "scroll_xpath", "value": wa_xpaths, "reverse": True, "max_scrolls": 15, "delay": 1},
    {"name":"Copy chat (if present)","type":"custom","value":"copy_wa_chat","delay":2},

    # back to Shopee and paste
    {"name":"Buka Shopee lagi","type":"app","value":"com.shopee.id","delay":3},
    {"name":"Paste ke entry Shopee","type":"input","value":"//android.widget.EditText[@text='Tempel atau masukkan informasi. Klik “Isi” untuk mengisi nama, no. HP, dan alamat.']","text":"__FROM_WA__","delay":2},
    {"name":"Klik tombol ISI","type":"xpath","value":"//android.widget.ScrollView/android.view.ViewGroup/android.view.ViewGroup[1]/android.view.ViewGroup/android.view.ViewGroup[2]/android.widget.Button[2]","delay":2},
   # {"name":"Klik OK jika popup muncul","type":"alert_ok","delay":1},
    {"name":"Klik OK popup Shopee","type":"coord","x":800,"y":1300,"delay":3},
   # {"name":"Klik OK popup Shopee","type":"coord","x":763,"y":1297,"delay":3},
   # {"name":"Klik lanjut setelah isi","type":"xpath","value":"//android.widget.ScrollView/android.view.ViewGroup/android.view.ViewGroup[2]/android.view.ViewGroup[7]/android.view.ViewGroup","delay":2},
   # {"name": "Klik Peta", "type": "xpath_if_present", "value": "//android.widget.ScrollView/android.view.ViewGroup/android.view.ViewGroup[2]/android.view.ViewGroup[11]/android.widget.FrameLayout/android.widget.FrameLayout/android.widget.RelativeLayout[2]", "delay": 2},
   # {"name":"Klik OK popup Shopee","type":"coord","x":550,"y":2197,"delay":3},
   # {"name":"Klik OK popup Shopee","type":"coord","x":782,"y":1277,"delay":3},
    {"name": "Klik Simpan", "type": "xpath", "value": "//android.widget.TextView[@text='Simpan']", "delay": 2},
    {"name": "Klik Back (if present)", "type": "xpath_if_present", "value": "//android.view.ViewGroup[@resource-id='buttonActionBarIcon']/android.widget.ImageView", "delay": 2},
    {"name":"Cek Regular atau Hemat Cargo yang muncul ? dan jalankan Logic nya","type":"custom","value":"checkout_logic","delay":2}
   # {"name": "Cek Ekspedisi", "type": "xpath", "value": "//android.widget.ScrollView/android.view.ViewGroup/android.view.ViewGroup[9]/android.view.ViewGroup/android.view.ViewGroup[3]", "delay" : 2},
   # {"name": "Pilih Reguler", "type": "xpath", "value": "(//android.view.ViewGroup[@resource-id='viewChannel'])[1]", "delay" : 1},
   # {"name": "Klik Konfirmasi", "type": "xpath", "value": "//android.view.ViewGroup[@resource-id='buttonConfirm_enabled']/android.view.ViewGroup", "delay" : 2},
   # {"name": "Klik Buat pesanan", "type": "xpath", "value": "//android.widget.TextView[@text='Buat Pesanan']", "delay" : 2},
 
]
