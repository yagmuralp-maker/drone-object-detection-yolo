from pathlib import Path
import argparse
from ultralytics import YOLO


def detect(model_path, source, output_dir, confidence=0.25):
    model = YOLO(model_path)

    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    results = model.predict(
        source=source,
        conf=confidence,
        save=True,
        project=str(output_dir),
        name="predictions",
        exist_ok=True
    )

    print(f"Tespit tamamlandi. Sonuclar: {output_dir / 'predictions'}")
    return results


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="YOLO ile drone goruntulerinde nesne tespiti."
    )

    parser.add_argument("--model", required=True, help="Model dosyasi (.pt)")
    parser.add_argument("--source", required=True, help="Goruntu veya video yolu")
    parser.add_argument("--output", default="runs/detect")
    parser.add_argument("--conf", type=float, default=0.25)

    args = parser.parse_args()

    detect(
        model_path=args.model,
        source=args.source,
        output_dir=args.output,
        confidence=args.conf
    )
