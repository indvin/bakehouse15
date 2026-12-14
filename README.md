# Bake House 15 — FastAPI Storefront

Responsive web & mobile storefront for **Bake House 15**, backed by external JSON files (`app/data/content.json`, `app/data/menu.json`, `app/data/images.json`) and served via **FastAPI** + **uv**.

## Project Layout

```text
bakehouse15_fastapi/
├── app/
│   ├── __init__.py
│   ├── main.py                  # FastAPI app: storefront, JSON data and menu API
│   ├── data/
│   │   ├── content.json         # all page text, navigation, FAQ, order form labels, WhatsApp number
│   │   ├── menu.json            # menu items, prices and categories
│   │   └── images.json          # illustration templates and optional real photos
│   └── static/
│       ├── index.html           # page shell
│       ├── css/styles.css       # design: colours, type, layout, light and dark themes
│       ├── js/app.js            # menu, search, order panel, WhatsApp message
│       └── fonts/               # self-hosted Figtree and Josefin Sans (SIL Open Font License)
├── .dockerignore
├── .gitignore
├── Dockerfile
├── pyproject.toml
└── README.md
```

## What the storefront does

- **Desktop:** the menu sits beside a sticky "Your order" panel that is always visible. Review the order, then continue to the delivery details in the same panel.
- **Phones and tablets:** product cards are compact lists, a floating "View order" bar appears once something is added, and the order opens as a bottom sheet.
- Category bar with scroll tracking, live search, light and dark themes, and vegetarian / non-vegetarian marks on pizzas.
- The order is saved in the browser and sent as a ready-made WhatsApp message to the number in `content.json`.

## Editing the storefront

| To change | Edit |
|---|---|
| WhatsApp number, brand name, currency | `app/data/content.json` → `config` |
| Prices, items, categories | `app/data/menu.json` (items with a `half` price get a ½ kg / 1 kg size picker) |
| Menu sections and their order | `app/data/content.json` → `sections` |
| Headline, FAQ, story, footer, form labels | `app/data/content.json` |
| Real photos instead of illustrations | `app/data/images.json` → `customImages`, for example `"vanilla": "/static/img/vanilla.jpg"` (put the file in `app/static/img/`) |
| Colours and fonts | top of `app/static/css/styles.css` (the `:root` variables) |

## 1. Verify / Update Tools via `winget` (Windows)

```powershell
winget upgrade --id Astral-Sh.uv -e
winget upgrade --id Python.Python.3.12 -e
winget upgrade --id Git.Git -e
winget upgrade --id Docker.DockerDesktop -e
winget upgrade --id Google.CloudSDK -e
winget upgrade --id Microsoft.VisualStudioCode -e
```

## 2. Run Locally with `uv` & FastAPI

```bash
cd bakehouse15_fastapi
uv sync
uv run uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

- Storefront: `http://localhost:8000/`
- JSON endpoints: `http://localhost:8000/data/content.json`, `/data/menu.json`, `/data/images.json`
- Filterable Menu API & Swagger docs: `http://localhost:8000/api/menu` and `http://localhost:8000/docs`

## 3. Run in Docker

```bash
docker build -t bakehouse15:local .
docker run --rm -p 8080:8080 bakehouse15:local
```

## 4. Deploy to Google Cloud Run (`gcloud`)

```bash
gcloud auth login
gcloud config set project YOUR_GCP_PROJECT_ID

gcloud run deploy bakehouse15 \
  --source . \
  --region asia-south1 \
  --allow-unauthenticated
```
