import sys
import os
import re
from PyPDF2 import PdfReader

folder_path = sys.argv[1] if len(sys.argv) > 1 else "pdfs"  # PDF folder

def parse_number(s: str):
    m = re.search(r"(\d+(?:\.\d+)?)", s.replace(",", ""))
    return float(m.group(1)) if m else None

for filename in os.listdir(folder_path):
    if not filename.lower().endswith(".pdf"):
        continue

    file_path = os.path.join(folder_path, filename)
    

    try:
        reader = PdfReader(file_path)
        found_any = False

        for page_num, page in enumerate(reader.pages, start=1):
            text = page.extract_text()
            if not text:
                continue

            lines = text.splitlines()

            i = 0
            while i < len(lines):
                line = lines[i]
                low = line.lower()

                # "Hourly Wage" satırını yakala
                if "wage" in low:
                    # sonraki 3 satırı güvenli şekilde al
                    l1 = lines[i+1] if i+1 < len(lines) else ""
                    l2 = lines[i+2] if i+2 < len(lines) else ""
                    l3 = lines[i+3] if i+3 < len(lines) else ""

                    # tipik düzen: [boşluk] / [$] / [sayı]
                    # ama yine de esnek kontrol: 3 satır içinde $ ve sayı var mı
                    has_dollar = ("$" in l1) or ("$" in l2) or ("$" in l3)
                    wage_val = None
                    # öncelik sırası gereği sayı büyük ihtimalle 3. satırda
                    for candidate in (l3, l2, l1):
                        wage_val = parse_number(candidate)
                        if wage_val is not None:
                            break

                    if has_dollar and wage_val is not None and wage_val >= 750 and "weekly" in low: # hourly / weekly 
                        print(f"\n📄 {filename} içinde bulunan satırlar:")
                        # çıktı: tek satır halinde derleyip göster
                        combined = f"{line} {l1} {l2} {l3}".strip()
                        print(f"  (Sayfa {page_num}) {combined}")
                        found_any = True

                    # 3 satır öteye atla (bu bloğu bir kez işledik)
                    i += 4
                    continue

                i += 1

        if not found_any:
            print("  → Uygun satır bulunamadı.")

    except Exception as e:
        print(f"  ⚠️ Hata: {e}")
