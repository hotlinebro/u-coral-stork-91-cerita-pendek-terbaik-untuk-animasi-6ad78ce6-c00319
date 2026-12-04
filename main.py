#!/usr/bin/env python3
"""Cerita pendek untuk animasi AI (program/v1).

Menulis satu cerita pendek Bahasa Indonesia ke /output/entry.txt.
Stdlib only, deterministik, tanpa baca file luar / network / secret.
"""
import os

STORY = (
    "Bimo, 58 tahun, tukang foto keliling di Alun-alun Merdeka dengan kamera "
    "kotak kayu warisan ayahnya. Foto-fotonya aneh: siapa pun yang difoto "
    "selalu muncul berdampingan dengan seseorang yang mereka rindukan \u2014 "
    "ibu yang sudah tiada, sahabat lama, seekor anjing kesayangan. "
    "Orang-orang antre, membayar lima ribu, pulang sambil menangis "
    "tersenyum. Bimo sendiri tak pernah memotret dirinya; ia takut siapa "
    "yang akan muncul di sampingnya. Suatu sore, seorang gadis kecil "
    "berkaus merah menaruh uang lima ribu di kaleng. \u201cSatu saja, Pak. "
    "Aku mau lihat Mama.\u201d Bimo menekan tombol. Kertas foto merayap "
    "keluar, gambarnya muncul pelan-pelan seperti kabut yang menepi. Di "
    "foto itu, gadis itu berdiri sendirian \u2014 dan di sampingnya, "
    "bayangan seorang pria tua memegang kamera kotak kayu. "
    "Gadis itu menatap foto itu, lalu menatap Bimo. \u201cMama bilang, "
    "kakekku tukang foto.\u201d Bimo menurunkan kameranya dan memeluk gadis "
    "itu, erat, seperti memeluk dua puluh tahun yang hilang."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(STORY)


if __name__ == "__main__":
    main()
