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

## How to run

Create a config.py file in the flaskr folder (optional)

```bash
flask --app flaskr run
```

For development

```bash
flask --app flaskr run --debug
```