# Persiste e consulta oportunidades em arquivo JSON com deduplicação

import json
from pathlib import Path
from typing import Iterable

from src.domain.entities.opportunity import Opportunity


class OpportunityRepository:
    def __init__(self, file_path: Path | str = Path("src/data/opportunities.json")) -> None:
        self.file_path = Path(file_path)
        self.file_path.parent.mkdir(parents=True, exist_ok=True)
        if not self.file_path.exists():
            self.writeRaw([])

    def WriteRaw(self, items: list[dict[str, str]]) -> None:
        with self.file_path.open("w", encoding="utf-8") as file:
            json.dump(items, file, ensure_ascii=False, indent=2)

    def ReadRaw(self) -> list[dict[str, str]]:
        if not self.file_path.exists():
            return []
        content = self.file_path.read_text(encoding="utf-8").strip()
        if not content:
            return []
        data = json.loads(content)
        return data if isinstance(data, list) else []

    def get_all(self) -> list[Opportunity]:
        raw_items = self.ReadRaw()
        return [Opportunity.from_dict(item) for item in raw_items]

    def save(self, new_opportunities: Iterable[Opportunity]) -> int:
        existing = self.get_all()
        seen_keys = {opp.unique_key for opp in existing}
        added_count = 0

        for opp in new_opportunities:
            if not opp.title or not opp.url:
                continue
            if opp.unique_key not in seen_keys:
                existing.append(opp)
                seen_keys.add(opp.unique_key)
                added_count += 1

        self.writeRaw([opp.to_dict() for opp in existing])
        return added_count