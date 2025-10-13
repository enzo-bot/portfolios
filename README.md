# Portfolios website

## How to install

On Linux

```bash
git clone https://github.com/enzo-bot/portfolios.git
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

On Windows

```bash
git clone https://github.com/enzo-bot/portfolios.git
py -3 -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

## How to setup

Create a new database file

```bash
flask --app blog init-db
```

OR add an already existing file in the instance folder: ```instance/blog.sqlite```

## How to run

```bash
flask --app blog run
```

For development

```bash
flask --app blog init-db
flask --app blog run --debug
```