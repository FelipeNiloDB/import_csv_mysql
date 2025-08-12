# Importação Automática de CSV para MySQL

Projeto em Python que importa arquivos CSV para um banco MySQL com validação de dados, logs e uso de `.env` para segurança.

## 📂 Estrutura
- `main.py` → Script principal
- `config.py` → Configurações e carregamento do `.env`
- `requirements.txt` → Dependências
- `.env.example` → Modelo de variáveis de ambiente
- `data/` → Pasta com arquivos CSV

## 🚀 Como usar
1. Clone este repositório:
   ```bash
   git clone https://github.com/seuusuario/import_csv_mysql.git
   cd import_csv_mysql
   ```
2. Crie e configure seu `.env` baseado no `.env.example`:
   ```env
   MYSQL_HOST=localhost
   MYSQL_USER=root
   MYSQL_PASSWORD=senha
   MYSQL_DATABASE=meu_banco
   DATA_PATH=data/
   ```
3. Crie o ambiente virtual e instale dependências:
   ```bash
   python -m venv venv
   source venv/bin/activate  # Linux/Mac
   venv\Scripts\activate     # Windows
   pip install -r requirements.txt
   ```
4. Coloque seus arquivos `.csv` na pasta `data/`.
5. Execute:
   ```bash
   python main.py
   ```

## 🔄 Automação diária
- **Windows**: use o Agendador de Tarefas.
- **Linux**: configure um `cron job`.

## 🛡 Segurança
- Nunca suba seu `.env` para o GitHub.
- Use `.gitignore` para proteger dados sensíveis.
