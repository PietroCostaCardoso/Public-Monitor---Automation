from src.domain.entities.opportunity import Opportunity


class OpportunityFilter:
    @staticmethod
    def filter(
        opportunities: list[Opportunity],
        keyword: str = "",
        organ: str = "",
        registration_date: str = "",
    ) -> list[Opportunity]:
        kw = keyword.strip().lower()
        org = organ.strip().lower()
        reg_date = registration_date.strip().lower()

        filtered: list[Opportunity] = []

        for opp in opportunities:
            if kw and kw not in opp.title.lower() and kw not in opp.organ.lower():
                continue

            if org and org != "todos" and org not in opp.organ.lower():
                continue

            if reg_date and reg_date not in opp.registration_date.lower():
                continue

            filtered.append(opp)

        return filtered