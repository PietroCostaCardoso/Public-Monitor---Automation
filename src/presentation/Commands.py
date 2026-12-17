import argparse

from src.application.MonitorServ import MonitorService


def run_cli(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(description="Public Monitor - Automação via CLI")
    subparsers = parser.add_subparsers(dest="command", required=True)

    # python cli.py collect --url "https://..."

    collect_parser = subparsers.add_parser("collect", help="Coleta oportunidades de um portal e salva")
    collect_parser.add_argument("--url", required=True, help="URL do portal para coletar")
    collect_parser.add_argument(
        "--show-browser",
        action="store_true",
        help="Abre a janela do navegador em vez de rodar em headless",
    )

    # python cli.py list --keyword "ti"
    
    list_parser = subparsers.add_parser("list", help="Lista oportunidades salvas com filtros")
    list_parser.add_argument("--keyword", default="", help="Filtro por palavra-chave")
    list_parser.add_argument("--organ", default="", help="Filtro por órgão")
    list_parser.add_argument("--date", default="", help="Filtro por data de inscrição")

    args = parser.parse_args(argv)
    service = MonitorService()

    if args.command == "collect":
        service.scraper.headless = not args.show_browser
        result = service.collect(args.url)
        print(f"Coletados: {result['collected']} | Novos salvos: {result['added']}")

    elif args.command == "list":
        items = service.listOpportunities(
            keyword=args.keyword,
            organ=args.organ,
            registration_date=args.date,
        )
        if not items:
            print("Nenhuma oportunidade encontrada com esses filtros")
            return

        for idx, item in enumerate(items, start=1):
            print(f"{idx}. {item.title} | {item.organ} | {item.registration_date} | {item.url}")