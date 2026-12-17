# Public Monitor- Automation 

### Resumo do Projeto:
O **Public Monitor** é uma solução de automação web e análise de dados desenvolvida para monitorar portais públicos (como editais, concursos ou oportunidades) e exibir os resultados filtrados em um painel interativo. O projeto substitui a busca manual repetitiva por um fluxo automatizado de ponta a ponta.

Sempre quis um lugar onde fosse fácil e ágil procurar concursos, e acredito que muitos compartilham dessa dificuldade. Pensando nisso, criei o **Public Monitor:** uma automação com dashboard desenvolvida para facilitar o seu dia a dia, ajudando você a descobrir para quais provas estudar e quais editais estão em destaque. Todo o tempo que você gastava buscando informações sobre os próximos concursos agora é economizado; com o Public Monitor, você encontra tudo facilmente e ainda tira suas dúvidas.

### Diferenciais do Projeto:

 - A interface web não depende do navegador; ela apenas lê os dados já tratados, permitindo que qualquer pessoa acesse o painel sem precisar rodar scripts no terminal.

 - Resolve um problema real de economia de tempo, aplica boas práticas de organização de código e entrega uma aplicação visual funcional.

### Principais dependências utilizadas:
  - **Selenium:** é um conjunto de ferramentas focado em automação de navegadores.
  - **Streamlit:**  é um framework de código aberto em Python criado para transformar scripts de dados em aplicações web interativas e dashboards de forma rápida.
  - **Pandas:** é a biblioteca utilizada para analisar dados.




### Estrutura de Pastas e Componentes
```text
Public Monitor - Automation 
├── app.py                        # Entrada do painel Streamlit
├── cli.py                        # Entrada via linha de comando (executar coleta/filtros)
└── src
    ├── presentation             # Interface (Streamlit e comandos CLI)
    │   ├── streamlitView.py
    │   └── Commands.py
    ├── application            # Casos de uso / fluxo do sistema
    │   └── monitorServ.py
    ├── domain                 # Regras de negócio e modelos do problema
    │   ├── entities
    │   │   └── opportunity.py
    │   └── services
    │       └── filtro.py
    └── infrastructure          # Detalhes técnicos: navegador, banco e arquivos
        ├── scrapers
        │   └── portal.py
        └── repositories
            └── opportunityRepository.py
```

### Responsabilidades de Pastas e Arquivos

- **` presentation`**: Camada responsável pelo contato inicial com o usuário (via navegador ou terminal).
  - **` streamlitView.py`**: Monta a interface visual no Streamlit, captura os filtros do usuário e exibe os resultados.
  - **` Commands.py`**: Captura os argumentos digitados na linha de comando e envia para a camada de aplicação.
- **` application`**: Camada que orquestra o fluxo da aplicação.
  - **` monitorServ.py`**: Coordena o fluxo: aciona o scraper, aplica regras do domínio e salva os dados no repositório.
- **` domain`**: Camada onde vivem os modelos conceituais puros e regras de negócio essenciais.
  - **` entities`**: Pasta das entidades do negócio.
    - **` opportunity.py`**: Objeto que representa uma oportunidade/edital com seus atributos e validações básicas.
  - **` services`**: Pasta de serviços de domínio.
    - **` filtro.py`**: Executa lógicas de negócio como filtragem por palavras-chave, datas e classificação.
- **` infrastructure`**: Fornece os recursos técnicos e implementações de infraestrutura.
  - **` scrapers`**: Pasta de coleta automatizada nos portais.
    - **` portal.py`**: Controla o navegador via Selenium e extrai os dados brutos das páginas.
  - **` repositories`**: Pasta de comunicação com dados.
    - **` opportunityRepository.py`**: Executa a leitura, gravação e verificação de duplicidades no arquivo ou banco de dados.

  ## Preview
<img width="1362" height="602" src="https://github.com/user-attachments/assets/f2f0acee-0b3a-4c9a-a263-a33df89c055f" />


  ### Como executar
 
   ```bash

   cd caminho/para/seu-projeto

   python -m venv venv

   venv\bin\activate

   pip install -r requirements.txt
  
  OBS:Coloca a URL que você quer extrair os dados 
  python cli.py collect --url "https://www.exemplo.com/concursos/" --show-browser   

  python cli.py list
  
  streamlit run app.py

  ``` 
  ## Pietro Costa Cardoso
  Desenvolvido com dedicação por **Pietro Costa Cardoso**.  
  Se este projeto te ajudou, considere dar uma ⭐ no repositório!
  

