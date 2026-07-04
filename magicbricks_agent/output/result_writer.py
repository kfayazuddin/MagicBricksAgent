import json
import time
from pathlib import Path

from magicbricks_agent.output.search_result import SearchResult


def write(result: SearchResult, output_dir: Path) -> Path:
    output_dir.mkdir(parents=True, exist_ok=True)
    file_path = output_dir / f"share-link-{int(time.time())}.json"
    file_path.write_text(json.dumps(result.to_dict(), indent=2, ensure_ascii=False), encoding="utf-8")

    print(f"Share link: {result.share_link}")
    print(f"Saved result to: {file_path}")
    return file_path
