from pathlib import Path
import argparse
from PIL import Image, ImageDraw


def etiketleri_gorsellestir(goruntu_yolu, etiket_yolu, cikti_yolu):
    goruntu = Image.open(goruntu_yolu).convert("RGB")
    genislik, yukseklik = goruntu.size
    cizim = ImageDraw.Draw(goruntu)

    with open(etiket_yolu, "r", encoding="utf-8") as dosya:
        for satir in dosya:
            parcalar = satir.split()

            if len(parcalar) != 5:
                continue

            sinif = parcalar[0]
            x, y, w, h = map(float, parcalar[1:])

            x1 = (x - w / 2) * genislik
            y1 = (y - h / 2) * yukseklik
            x2 = (x + w / 2) * genislik
            y2 = (y + h / 2) * yukseklik

            renk = (255, 0, 0) if sinif == "0" else (0, 200, 0)
            isim = "Tasit" if sinif == "0" else "Insan"

            cizim.rectangle(
                [(x1, y1), (x2, y2)],
                outline=renk,
                width=4
            )
            cizim.text((x1, max(0, y1 - 15)), isim, fill=renk)

    cikti_yolu = Path(cikti_yolu)
    cikti_yolu.parent.mkdir(parents=True, exist_ok=True)
    goruntu.save(cikti_yolu)

    print(f"Gorsel kaydedildi: {cikti_yolu}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="YOLO etiketlerini goruntu uzerinde gosterir."
    )

    parser.add_argument("--image", required=True)
    parser.add_argument("--labels", required=True)
    parser.add_argument("--output", default="results/label_preview.jpg")

    args = parser.parse_args()

    etiketleri_gorsellestir(
        args.image,
        args.labels,
        args.output
    )
