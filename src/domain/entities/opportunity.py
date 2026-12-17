# Entidade de domínio que representa uma oportunidade com chave única.
from dataclasses import asdict, dataclass
from typing import Any


@dataclass
class Opportunity:
    title: str
    organ: str
    registration_date: str
    url: str

    @property
    def unique_key(self) -> str:
        return f"{self.title.strip().lower()}|{self.url.strip().lower()}"

    def to_dict(self) -> dict[str, str]:
        return asdict(self)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> "Opportunity":
        return cls(
            title=str(data.get("title", "")).strip(),
            organ=str(data.get("organ", "")).strip(),
            registration_date=str(data.get("registration_date", "")).strip(),
            url=str(data.get("url", "")).strip(),
        )