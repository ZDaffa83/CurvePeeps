import urllib.parse
from concurrent.futures import ThreadPoolExecutor, as_completed
import numpy as np
import requests
import streamlit as st


@st.cache_data(ttl=3600, show_spinner=False)
def fetch_phone_book(reviewer_name: str, base_url: str):
    """Mengambil dan menyimpan cache katalog IEM dari satu domain Squiglink."""
    pb_url = f"{base_url.rstrip('/')}/data/phone_book.json"
    try:
        res = requests.get(pb_url, timeout=8)
        res.raise_for_status()
        data = res.json()
        items = []
        for brand in data:
            brand_name = brand.get("name", "").strip()
            for phone in brand.get("phones", []):
                phone_name = phone.get("name", "").strip()
                full_name = f"{brand_name} {phone_name}".strip()
                file_field = phone.get("file")
                prefixes = file_field if isinstance(file_field, list) else [file_field]
                for prefix in prefixes:
                    if prefix:
                        items.append({
                            "full_name": full_name,
                            "prefix": prefix,
                            "reviewer": reviewer_name,
                            "base_url": base_url,
                        })
        return items, None
    except Exception as e:
        return [], f"{reviewer_name}: {e}"


def search_across_reviewers(reviewers: dict, query: str):
    """Mengambil katalog dari semua reviewer terpilih secara paralel lalu menyaring berdasarkan kata kunci."""
    all_catalog = []
    errors = []

    with ThreadPoolExecutor(max_workers=8) as executor:
        futures = {
            executor.submit(fetch_phone_book, name, url): name
            for name, url in reviewers.items()
        }
        for future in as_completed(futures):
            items, err = future.result()
            all_catalog.extend(items)
            if err:
                errors.append(err)

    keywords = query.lower().split()
    matches = [
        item for item in all_catalog
        if all(kw in item["full_name"].lower() for kw in keywords)
    ]
    return matches, errors


def parse_fr_txt(raw_text: str):
    """Parsing format frekuensi (Hz) dan SPL (dB) dari file .txt Squiglink."""
    freqs, dbs = [], []
    for line in raw_text.splitlines():
        line = line.strip()
        if not line or line.startswith("*") or line.startswith("#"):
            continue
        parts = line.replace(",", " ").split()
        if len(parts) >= 2:
            try:
                freqs.append(float(parts[0]))
                dbs.append(float(parts[1]))
            except ValueError:
                continue
    return np.array(freqs), np.array(dbs)


@st.cache_data(ttl=3600, show_spinner=False)
def fetch_fr_curve(base_url: str, prefix: str):
    """Mengunduh data FR (rata-rata kanal L & R) untuk satu IEM tertentu."""
    channels = []
    raw_sample = ""
    for ch in ["L", "R"]:
        encoded = urllib.parse.quote(f"{prefix} {ch}.txt")
        url = f"{base_url.rstrip('/')}/data/{encoded}"
        try:
            r = requests.get(url, timeout=8)
            if r.status_code == 200:
                freqs, dbs = parse_fr_txt(r.text)
                if len(freqs) > 0:
                    channels.append((freqs, dbs))
                    if not raw_sample:
                        raw_sample = r.text
        except Exception:
            pass

    if not channels:
        return None, None, None

    freqs = channels[0][0]
    if len(channels) == 2 and len(channels[0][1]) == len(channels[1][1]):
        avg_db = (channels[0][1] + channels[1][1]) / 2.0
    else:
        avg_db = channels[0][1]

    return freqs, avg_db, raw_sample