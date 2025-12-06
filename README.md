# VK Ads Cases Parser

Простой парсер карточек бизнес-кейсов с сайта https://ads.vk.com/cases.

## Что делает
- Читает локально сохранённую HTML-страницу (по умолчанию `cases.html`).
- Ищет карточки кейсов, извлекает для каждого: `title`, `url`, `date`.
- Сохраняет результат в JSON-файл (`cases.json` по умолчанию).

## Установка и запуск
```bash
git clone <your-repo-url>
cd vk_cases_parser
python3 -m venv venv
source venv/bin/activate   # для Windows: venv\Scripts\activate
pip install -r requirements.txt
python parser.py --input cases.html --output cases.json
```

## Примечания и советы
- Для корректного парсинга используй реальную скачанную страницу `cases.html` (инструмент Save Page или wget).
- Если структура на сайте поменялась, открой `parser.py` и подбери селекторы через `Inspect` (классы `CasesCard`, `case-card__title` и т.п.).

## Пример вывода
```json
[
  {
    "title": "Запуск нового продукта",
    "url": "https://ads.vk.com/cases/zapusk-produkta",
    "date": "2024-03-12"
  }
]
```
