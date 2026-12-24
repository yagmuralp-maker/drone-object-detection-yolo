from pathlib import Path
import argparse
import math


def etiketleri_kontrol_et(klasor):
    s0 = 0
    s1 = 0
    bozuk = 0
    supheli = []

    dosyalar = sorted(klasor.glob("yeni_frame_*.txt"))

    if not dosyalar:
        print("Etiket dosyası bulunamadı.")
        return

    for dosya in dosyalar:
        satirlar = dosya.read_text(encoding="utf-8").splitlines()

        for satir_no, satir in enumerate(satirlar, start=1):
            if not satir.strip():
                continue

            parcalar = satir.split()

            try:
                if len(parcalar) != 5 or parcalar[0] not in ("0", "1"):
                    raise ValueError

                x, y, w, h = map(float, parcalar[1:])

                if not all(math.isfinite(v) for v in (x, y, w, h)):
                    raise ValueError

                if not (0 <= x <= 1 and 0 <= y <= 1):
                    raise ValueError

                if not (0 < w <= 1 and 0 < h <= 1):
                    raise ValueError

            except ValueError:
                bozuk += 1
                supheli.append((dosya.name, satir_no, "BOZUK SATIR"))
                continue

            alan = w * h

            if parcalar[0] == "0":
                s0 += 1
                if alan < 0.002:
                    supheli.append(
                        (dosya.name, satir_no, "Kucuk kutu - Tasit")
                    )
            else:
                s1 += 1
                if alan > 0.004:
                    supheli.append(
                        (dosya.name, satir_no, "Buyuk kutu - Insan")
                    )

    print("Tasit (0) kutu sayisi:", s0)
    print("Insan (1) kutu sayisi:", s1)
    print("Bozuk satir sayisi:", bozuk)
    print("Supheli satir sayisi:", len(supheli))

    for dosya, satir, aciklama in supheli[:25]:
        print(f"{dosya} - Satir {satir}: {aciklama}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="YOLO etiket dosyalarini kontrol eder."
    )
    parser.add_argument(
        "klasor",
        nargs="?",
        default=".",
        help="Etiket dosyalarinin bulundugu klasor"
    )

    args = parser.parse_args()
    etiketleri_kontrol_et(Path(args.klasor))
