import json
from pathlib import Path


def load_fire_laws(data_path: str) -> list[dict]:
    path = Path(data_path)
    if not path.exists():
        raise FileNotFoundError(f"법령 데이터 파일을 찾을 수 없습니다: {path}")

    with path.open("r", encoding="utf-8") as f:
        laws = json.load(f)

    if not isinstance(laws, list) or len(laws) == 0:
        raise ValueError("법령 데이터는 비어 있지 않은 리스트 형태여야 합니다.")

    return laws