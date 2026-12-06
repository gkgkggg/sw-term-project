"""Regenerate README examples with the same pipeline as the app and CLI."""
from pathlib import Path
import hashlib
import json
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from photosketch.core import Settings, decode_image, encode_png, transform


def main():
    examples = ROOT / "docs" / "examples"
    examples.mkdir(parents=True, exist_ok=True)
    manifest = []
    for name in ("ducks", "landscape", "train"):
        source = ROOT / "samples" / f"{name}.jpg"
        data = source.read_bytes()
        image = decode_image(data)
        record = {"source": source.relative_to(ROOT).as_posix(),
                  "source_sha256": hashlib.sha256(data).hexdigest(),
                  "width": image.shape[1], "height": image.shape[0], "results": []}
        for style in ("pencil", "ink", "cartoon"):
            settings = Settings(style, strength=50, texture=50)
            output = (ROOT / "docs" / f"demo_{style}.png" if name == "ducks"
                      else examples / f"{name}_{style}.png")
            result = transform(image, settings)
            assert result.shape == image.shape
            encoded = encode_png(result)
            output.write_bytes(encoded)
            record["results"].append({"path": output.relative_to(ROOT).as_posix(),
                                      "style": style, "strength": settings.strength,
                                      "texture": settings.texture,
                                      "sha256": hashlib.sha256(encoded).hexdigest()})
        manifest.append(record)
        print(f"Generated {name}: original + 3 styles ({image.shape[1]} x {image.shape[0]})")
    (examples / "manifest.json").write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
