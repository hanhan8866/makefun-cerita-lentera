#!/usr/bin/env python3
"""Cerita Pendek Terbaik untuk Animasi AI: the paper lantern story.

The program writes the short story to /output/entry.txt, exactly as
written, no trailing newline, UTF-8. Paragraph breaks are kept.
"""
import os

ENTRY = (
    "Lentera kertas di beranda takut pada gelap. Tiap malam ia menghitung berapa lama lagi sampai pagi."
    "\n\n"
    "Malam itu banjir menelan jalan. Seorang anak muncul di ujung gang, memanggil ibunya. Saat anak itu mendekat, lentera menyalakan apinya sendiri, padahal cahayanya yang paling ia takuti."
    "\n\n"
    "Dengan sisa cahaya, lentera menampakkan satu anak tangga yang masih kering. Lalu satu lagi. Di belokan terakhir, ia melihat jendela rumah yang menyala."
    "\n\n"
    "Anak itu berlari ke pelukan ibunya. Api pun padam. Biasanya saat itulah lentera paling takut. Kali ini ia tahu, dalam gelap itu, cahaya kecil pun cukup untuk sampai di rumah."
)

OUT_PATH = "/output/entry.txt"

LO = 1
HI = 1000


def screen_story(text):
    """Refuse a story the gate would reject: blank, or outside 1-1000 chars."""
    total = len(text)
    blank = not text.strip()
    if blank or total < LO or total > HI:
        raise SystemExit("story is %d chars (blank=%s); the gate wants 1-1000" % (total, blank))


def main():
    screen_story(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open(OUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
