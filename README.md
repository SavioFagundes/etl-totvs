# ETL Python Project

Projeto em Python criado para demonstrar, de forma prática e organizada, um fluxo ETL completo com foco em portfólio para GitHub. A proposta é mostrar domínio sobre extração, validação, transformação e carga de dados em uma estrutura profissional, simples de executar e pronta para evolução futura.

## Objetivo do desafio

Este laboratório simula um cenário real de processamento de dados, no qual um arquivo CSV de entrada é lido, validado, enriquecido com mensagens personalizadas e salvo em um novo arquivo CSV. O projeto foi desenhado para funcionar localmente, sem depender de APIs externas, o que garante reprodutibilidade e facilita sua apresentação em processos seletivos ou estudos guiados.

## Fluxo ETL

O pipeline segue as três etapas clássicas de ETL:

1. **Extract**
   - Leitura do arquivo `data/input.csv`
   - Tratamento de erros de leitura
   - Normalização básica de colunas e valores textuais

2. **Transform**
   - Validação de colunas obrigatórias
   - Verificação de arquivo vazio
   - Geração da coluna `Mensagem` com conteúdo personalizado para cada usuário

3. **Load**
   - Escrita do resultado em `data/output.csv`
   - Tratamento de falhas de gravação
   - Estrutura preparada para futuras integrações com banco de dados, APIs ou modelos de IA

## Estrutura do projeto

```text
etl-python-project/
├── data/
│   ├── input.csv
│   └── output.csv
├── src/
│   ├── __init__.py
│   ├── extract.py
│   ├── load.py
│   ├── logger_config.py
│   ├── main.py
│   ├── transform.py
│   └── validate.py
├── tests/
│   └── test_transform.py
├── .gitignore
├── README.md
└── requirements.txt
```

## Tecnologias utilizadas

- Python 3.10+
- pandas
- pytest
- unittest
- logging
- pathlib

## Como instalar as dependências

Crie um ambiente virtual e instale as dependências:

```bash
python -m venv .venv
```

Ative o ambiente virtual:

```bash
# Windows
.venv\Scripts\activate
```

```bash
# Linux / macOS
source .venv/bin/activate
```

Instale os pacotes:

```bash
pip install -r requirements.txt
```

## Como executar o projeto

Na raiz do projeto, execute:

```bash
python src/main.py
```

Ou, se preferir rodar como módulo:

```bash
python -m src.main
```

Também é possível informar arquivos personalizados:

```bash
python src/main.py --input data/input.csv --output data/output.csv
```

## Como executar os testes

```bash
python -m unittest discover -s tests
```

Ou com `pytest`:

```bash
pytest
```

## Exemplo de entrada

Arquivo `data/input.csv`:

```csv
Nome,Conta,Cartao
Savio,12345-6,9999-8888-7777-6666
Maria,98765-4,1111-2222-3333-4444
Joao,45678-9,5555-6666-7777-8888
```

## Exemplo de saída

Arquivo `data/output.csv`:

```csv
Nome,Conta,Cartao,Mensagem
Savio,12345-6,9999-8888-7777-6666,"Olá Savio, sua conta 12345-6 está ativa e seu cartão 9999-8888-7777-6666 está disponível para uso."
Maria,98765-4,1111-2222-3333-4444,"Olá Maria, sua conta 98765-4 está ativa e seu cartão 1111-2222-3333-4444 está disponível para uso."
Joao,45678-9,5555-6666-7777-8888,"Olá Joao, sua conta 45678-9 está ativa e seu cartão 5555-6666-7777-8888 está disponível para uso."
```

## Arquitetura e boas práticas aplicadas

- Separação de responsabilidades por módulo
- Ponto de entrada único para orquestração do pipeline
- Validação explícita dos dados de entrada
- Tratamento de exceções com mensagens claras
- Logging para observabilidade da execução
- Código preparado para expansão sem acoplamento desnecessário
- Estrutura simples, limpa e adequada para portfólio técnico

## Expansões futuras

Este projeto foi planejado para crescer com facilidade. Algumas evoluções possíveis:

- Integração com OpenAI para gerar mensagens dinâmicas e contextualizadas
- Leitura de dados a partir de APIs REST
- Persistência dos dados transformados em PostgreSQL, SQLite ou outro banco
- Interface web para disparar o pipeline com Streamlit
- Dockerização para facilitar execução e entrega do projeto
- Orquestração agendada com Airflow, Prefect ou cron jobs
- Inclusão de camada de configuração por variáveis de ambiente

## Integração futura com IA

Uma evolução natural deste projeto é substituir a regra fixa de geração de mensagens por um componente de IA generativa. Isso permitiria adaptar o tom da comunicação, personalizar campanhas e criar mensagens com base em perfis de clientes, comportamento histórico ou contexto de negócio, sem alterar a estrutura principal do pipeline ETL.

## Valor para portfólio

Este repositório demonstra competências importantes para posições em engenharia de dados, back-end Python e automação de processos:

- organização de projeto
- domínio do fluxo ETL
- manipulação de dados com pandas
- preocupação com qualidade e testabilidade
- base pronta para integrações mais avançadas
