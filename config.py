DEFAULT_REVIEWERS = {
    "Aftersound": "https://aftersound.squig.link",
    "Fernanda Gunsan": "https://squig.link/lab/fernandagunsan/",
    "CSI ZONE": "https://csi-zone.squig.link/",
    "Kuping Sensi": "https://kuping-sensi.squig.link/",
    "Bass Audio": "https://bassaudio.squig.link/",
    "Super* Review": "https://squig.link",
    "HBB": "https://hbb.squig.link",
    "Timmy (Gizaudio)": "https://timmyv.squig.link",
    "Paul Wasabii": "https://pw.squig.link",
    "HarutoHiroki": "https://harutohiroki.squig.link",
    "Jaytiss": "https://jaytiss.squig.link",
    "Tonedeafmonk": "https://tonedeafmonk.squig.link",
    "EnemySpider": "https://enemyspider.squig.link",
    "Practiphile": "https://practiphile.squig.link",
    "EPLV": "https://eplv.squig.link",
    "Soundignity": "https://soundignity.squig.link",
    "AudioAmigo": "https://audioamigo.squig.link",
}

# Default Reviewer untuk region Indonesia
DEFAULT_ACTIVE_REVIEWERS = [
    "Aftersound",
    "Fernanda Gunsan",
    "CSI ZONE",
    "Kuping Sensi",
    "Bass Audio",
]

# Definisi rentang pita frekuensi ala Squiglink (start_hz, end_hz, label)
FREQUENCY_BANDS = [
    (20, 60, "Sub-bass"),
    (60, 250, "Mid-bass"),
    (250, 500, "Lower Mids"),
    (500, 2000, "Mids"),
    (2000, 4000, "Upper Mids"),
    (4000, 6000, "Presence"),
    (6000, 20000, "Air"),
]

# Palet warna otomatis untuk setiap kurva IEM baru yang ditambahkan
DEFAULT_COLORS = [
    "#38BDF8",  # Biru langit
    "#F43F5E",  # Merah mawar
    "#10B981",  # Hijau zamrud
    "#F59E0B",  # Kuning amber
    "#A855F7",  # Ungu
    "#EC4899",  # Pink
    "#14B8A6",  # Teal
    "#F97316",  # Oranye
]

# Kamus Translasi (Indonesia & English)
TRANSLATIONS = {
    "ID": {
        "sidebar_sources": "Sumber Database Squiglink",
        "reviewer_dropdown_label": "Pilih Reviewer / Toko Aktif:",
        "reviewer_dropdown_placeholder": "Klik untuk menambah atau mengurangi reviewer...",
        "btn_default_rev": "Default (5)",
        "btn_all_rev": "Pilih Semua",
        "custom_url_label": "Tambah URL Squiglink lain (opsional)",
        "sidebar_graph_settings": "Pengaturan Grafik",
        "norm_freq_label": "Normalisasi Frekuensi (Hz)",
        "show_bands_label": "Tampilkan Label Region (Bass / Mid / Air)",
        "app_title": "Multi-Reviewer Squiglink Scraper & Comparator",
        "app_caption": "Cari IEM dari berbagai database reviewer/toko sekaligus tanpa perlu membuka tab satu per satu.",
        "search_label": "Cari Nama Merek atau Model IEM",
        "search_placeholder": "Contoh: KZ EDC Pro, Tangzu Wan'er, Truthear Gate, Moondrop Chu...",
        "spinner_search": "Mencari di database reviewer terpilih...",
        "conn_errors": "Catatan koneksi ({count} sumber gagal diakses)",
        "no_matches": "Tidak ditemukan IEM dengan kata kunci **'{query}'** pada sumber yang dipilih.",
        "results_label": "Hasil Pencarian ({count} ditemukan) — Pilih IEM untuk ditambahkan:",
        "results_placeholder": "Klik untuk memilih satu atau beberapa hasil pencarian...",
        "add_btn": "Tambahkan ke Grafik",
        "spinner_fr": "Memuat data pengukuran FR...",
        "active_header": "Daftar IEM Aktif di Grafik",
        "clear_all_btn": "Hapus Semua",
        "vis_help": "Tampilkan / Sembunyikan grafik ini",
        "color_help": "Ubah warna garis grafik",
        "hidden_tag": "*(disembunyikan)*",
        "del_help": "Hapus IEM ini dari daftar",
        "download_caption": "Unduh file .txt mentah (untuk di-import ke fitur Upload / AutoEQ di web Squiglink):",
        "download_btn": "Unduh {name}",
        "yaxis_title": "SPL Relatif (dB) — Normalisasi @ {hz} Hz",
    },
    "EN": {
        "sidebar_sources": "Squiglink Database Sources",
        "reviewer_dropdown_label": "Select Active Reviewers / Stores:",
        "reviewer_dropdown_placeholder": "Click to add or remove reviewers...",
        "btn_default_rev": "Default (5)",
        "btn_all_rev": "Select All",
        "custom_url_label": "Add custom Squiglink URL (optional)",
        "sidebar_graph_settings": "Graph Settings",
        "norm_freq_label": "Normalization Frequency (Hz)",
        "show_bands_label": "Show Region Labels (Bass / Mid / Air)",
        "app_title": "Multi-Reviewer Squiglink Scraper & Comparator",
        "app_caption": "Search and compare IEMs across multiple reviewer/store databases in one place without opening multiple tabs.",
        "search_label": "Search IEM Brand or Model Name",
        "search_placeholder": "Example: KZ EDC Pro, Tangzu Wan'er, Truthear Gate, Moondrop Chu...",
        "spinner_search": "Searching selected reviewer databases...",
        "conn_errors": "Connection notes ({count} sources failed to load)",
        "no_matches": "No IEM found matching **'{query}'** in the selected sources.",
        "results_label": "Search Results ({count} found) — Select IEMs to add:",
        "results_placeholder": "Click to select one or more search results...",
        "add_btn": "Add to Graph",
        "spinner_fr": "Loading FR measurement data...",
        "active_header": "Active IEMs on Graph",
        "clear_all_btn": "Clear All",
        "vis_help": "Show / Hide this curve",
        "color_help": "Change curve line color",
        "hidden_tag": "*(hidden)*",
        "del_help": "Remove this IEM from list",
        "download_caption": "Download raw .txt files (ready to import into Squiglink's Upload / AutoEQ tool):",
        "download_btn": "Download {name}",
        "yaxis_title": "Relative SPL (dB) — Normalized @ {hz} Hz",
    },
}