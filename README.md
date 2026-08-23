# Gerador Dinâmico de DAGs no Apache Airflow

Este repositório contém um pipeline de engenharia de dados no **Apache Airflow** projetado com uma arquitetura baseada em **geração dinâmica de DAGs** utilizando **Jinja2** e configurações declarativas em **YAML**.

---

## Objetivo

Automatizar a criação de pipelines de ETL e Machine Learning sem a necessidade de duplicar código Python manualmente. Cada nova fonte ou tabela requer apenas um arquivo de configuração `.yaml` na pasta de inputs.

---

## Exemplo da Estrutura do Projeto

\`\`\`plaintext
├── dags/                       # DAGs geradas automaticamente pelo script
├── include/
│   ├── inputs/                 # Arquivos de configuração (.yaml)
│   │   ├── config_users.yaml
│   │   └── config_transactions.yaml
│   ├── templates/              # Templates Jinja2 (.jinja2)
│   │   └── dag_template_etl.jinja2
│   └── scripts/                # Script gerador de código
│       └── dag_generator.py
├── docker-compose.yaml         # Configuração do ambiente Airflow em Docker
└── README.md                   # Documentação do projeto
\`\`\`