# Orquestra a coleta, persistência e filtragem de oportunidades de um portal.

from src.domain.entities.opportunity import Opportunity
from src.domain.services.filtro import OpportunityFilter
from src.infrastructure.repositories.opportunityRepository import OpportunityRepository
from src.infrastructure.scrapers.portal import PortalScraper


class MonitorService:
    def __init__(
        self,
        scraper: PortalScraper | None = None,
        repository: OpportunityRepository | None = None,
    ) -> None:
        self.scraper = scraper or PortalScraper()
        self.repository = repository or OpportunityRepository()

    def collect(self, url: str) -> dict[str, int]:
        collected = self.scraper.scrape(url)
        added = self.repository.save(collected)
        return {
            "collected": len(collected),
            "added": added,
        }

    def listOpportunities(
        self,
        keyword: str = "",
        organ: str = "",
        registration_date: str = "",
    ) -> list[Opportunity]:
        all_items = self.repository.get_all()
        return OpportunityFilter.filter(
            opportunities=all_items,
            keyword=keyword,
            organ=organ,
            registration_date=registration_date,
        )