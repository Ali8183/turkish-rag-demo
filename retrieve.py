"""Turkish lexical retrieval baseline. All example passages are synthetic."""
import re
import sys

PASSAGES = [
    ("Kılavuz", 2, "Belgeler koleksiyona eklenir. PDF ve DOCX dosyaları yüklenebilir."),
    ("Kılavuz", 4, "Kaynak bilgisi dosya adını ve sayfa numarasını içerir."),
    ("Notlar", 1, "Arşivlenen koleksiyonlar geri yüklenebilir."),
]


def tokens(text):
    normalized = text.translate(str.maketrans("Iİ", "ıi")).lower()
    return set(re.findall(r"\w+", normalized)) - {"ve", "ile", "ne", "bir"}


def retrieve(query, passages=PASSAGES):
    words = tokens(query)
    hits = []
    for title, page, passage in passages:
        overlap = words & tokens(passage)
        if overlap:
            hits.append((len(overlap) / len(words), f"[{title}, s. {page}] {passage}"))
    return sorted(hits, reverse=True)


if __name__ == "__main__":
    hits = retrieve(" ".join(sys.argv[1:]) or "Kaynak bilgisi")
    print(hits[0][1] if hits else "Eşleşme bulunamadı.")
