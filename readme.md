# Bot Discord de Pontos

Este é um bot para Discord desenvolvido em Python que permite gerenciar pontos de usuários, visualizar rankings e gerar gráficos de contribuição ao longo do tempo. O projeto utiliza arquitetura hexagonal (ports and adapters) para uma estrutura modular e testável.

## Funcionalidades

### Comandos para Usuários
- `/rank_here`: Exibe o ranking atual dos usuários com mais pontos.
- `/ask_points`: Mostra os pontos atuais do usuário que executou o comando.
- `/graphic`: Gera e envia um gráfico mostrando a evolução dos pontos ao longo do tempo.

### Comandos para Gerenciadores (Admins)
- `/add_points @usuario`: Adiciona 1 ponto ao usuário mencionado (apenas para gerenciadores autorizados).
- `/remove_points`: Remove 1 ponto do gerenciador que executou o comando.
- `/add_person`: Adiciona uma nova pessoa ao sistema (com 0 pontos iniciais).
- `/hi`: Saudação especial para gerenciadores.

## Arquitetura

O projeto segue a arquitetura hexagonal, dividida em:

- **Ports**: Interfaces abstratas que definem contratos.
  - `Igraphic.py`: Interface para geração de gráficos.
  - `Imanager.py`: Interface para gerenciamento de pontos e pessoas.
  - `Imessage.py`: Interface para mensagens e comandos.

- **Adapters**: Implementações concretas das interfaces.
  - `graphic.py`: Implementação usando Matplotlib para gerar gráficos.
  - `manager.py`: Lógica de negócio para adicionar/remover pontos e gerenciar pessoas.
  - `message.py`: Manipulação de mensagens e execução de comandos.

- **Core**: Lógica central independente de frameworks.
  - `database.py`: Camada de acesso a dados usando SQLAlchemy com PostgreSQL.
  - `config.py`: Configurações e variáveis de ambiente.

## Instalação e Configuração

### Pré-requisitos
- Python 3.8+
- Docker e Docker Compose
- Conta no Discord com um bot criado (obter token, application ID, etc.)

### Passos
1. Clone o repositório:
   ```
   git clone <url-do-repositorio>
   cd jose_ronaldo
   ```

2. Instale as dependências:
   ```
   pip install -r requirements.txt
   ```

3. Configure o ambiente:
   - Copie `.env.example` para `.env`
   - Preencha as variáveis no `.env`:
     ```
     POSTGRES_PASSWORD=sua_senha
     POSTGRES_USER=seu_usuario
     POSTGRES_DB=nome_do_banco
     DISCORD_TOKEN=seu_token_do_discord
     APPLICATION_ID=seu_application_id
     PUBLIC_KEY=sua_public_key
     CLIENT_ID=seu_client_id
     manager1=id_do_gerenciador1
     manager2=id_do_gerenciador2
     managereve=id_do_evellyn
     ```

4. Inicie o banco de dados:
   ```
   docker-compose up -d
   ```
   Isso iniciará PostgreSQL na porta 5432 e Adminer na porta 8080 para administração do banco.

5. Execute o bot:
   ```
   python main.py
   ```

## Uso

Após configurar e executar, convide o bot para seu servidor Discord e use os comandos listados acima. Os gerenciadores são definidos pelas variáveis de ambiente `manager1`, `manager2` e `managereve`.

## Dependências

- discord.py: Para interação com a API do Discord.
- SQLAlchemy: ORM para banco de dados.
- psycopg2-binary: Driver PostgreSQL.
- matplotlib: Para geração de gráficos.
- python-dotenv: Para carregamento de variáveis de ambiente.
- Outras: Ver `requirements.txt` para lista completa.

## Estrutura do Projeto

```
.
├── main.py                 # Ponto de entrada do bot
├── docker-compose.yml      # Configuração do banco de dados
├── requirements.txt        # Dependências Python
├── .env.example            # Exemplo de configuração
├── src/
│   ├── addapter/           # Implementações concretas
│   │   ├── graphic.py
│   │   ├── manager.py
│   │   └── message.py
│   ├── core/               # Lógica central
│   │   ├── database/
│   │   └── settings/
│   └── port/               # Interfaces
│       ├── Igraphic.py
│       ├── Imanager.py
│       └── Imessage.py
└── readme.md
```

## Licença
Codigo pertence ao patrick-e e privado, mas pode ser lido e usado como base para codigos futuros desde que seja dado os devidos creditos