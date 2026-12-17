# Extrai oportunidades de uma página web usando Selenium e retorna entidades Opportunity

from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from src.domain.entities.opportunity import Opportunity


class PortalScraper:
    def __init__(self, headless: bool = True, timeout: int = 10) -> None:
        self.headless = headless
        self.timeout = timeout

    def BuildDriver(self) -> webdriver.Chrome:
        options = Options()
        if self.headless:
            options.add_argument("--headless=new")
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")
        return webdriver.Chrome(options=options)

    def scrape(self, url: str) -> list[Opportunity]:
        driver = self.BuildDriver()
        opportunities: list[Opportunity] = []

        try:
            driver.get(url)
            wait = WebDriverWait(driver, self.timeout)

            # Ajuste este seletor para o container de cada concurso na página
            cards = wait.until(
                EC.presence_of_all_elements_located((By.CSS_SELECTOR, "div.ca, article, tr"))
            )

            for card in cards:
                try:
                    # Ajuste o seletor do link/título do concurso
                    link_el = card.find_element(By.CSS_SELECTOR, "a")
                    title = link_el.text.strip()
                    link = (link_el.get_attribute("href") or url).strip()

                    # Ajuste como órgão e data são lidos dentro do card
                    text_lines = [line.strip() for line in card.text.splitlines() if line.strip()]
                    organ = text_lines[1] if len(text_lines) > 1 else "Não informado"
                    reg_date = text_lines[2] if len(text_lines) > 2 else "Não informada"

                    if title:
                        opportunities.append(
                            Opportunity(
                                title=title,
                                organ=organ,
                                registration_date=reg_date,
                                url=link,
                            )
                        )
                except Exception:
                    continue

        finally:
            driver.quit()

        return opportunities