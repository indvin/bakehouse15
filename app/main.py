from pathlib import Path
import json
from fastapi import FastAPI, HTTPException, Query
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
STATIC_DIR = BASE_DIR / "static"

app = FastAPI(
    title="Bake House 15 API & Storefront",
    version="0.2.0",
    description="JSON-backed menu, content, and image endpoints with a responsive web/mobile storefront.",
)

# CSS, JavaScript and self-hosted fonts for the storefront
app.mount("/static", StaticFiles(directory=STATIC_DIR), name="static")


def _read_json(filename: str):
    file_path = DATA_DIR / filename
    if not file_path.exists():
        raise HTTPException(status_code=404, detail=f"{filename} not found")
    with file_path.open("r", encoding="utf-8") as fh:
        return json.load(fh)


@app.get("/", include_in_schema=False)
def serve_storefront():
    index_file = STATIC_DIR / "index.html"
    if not index_file.exists():
        raise HTTPException(status_code=404, detail="Storefront index.html not found")
    # no-cache: the browser revalidates, so menu and design updates show up right away
    return FileResponse(
        index_file,
        media_type="text/html; charset=utf-8",
        headers={"Cache-Control": "no-cache"},
    )


@app.get("/healthz", tags=["System"])
def healthcheck():
    return {"status": "ok", "service": "bakehouse15"}


@app.get("/data/content.json", tags=["Storefront Data"])
def get_content_json():
    return _read_json("content.json")


@app.get("/data/menu.json", tags=["Storefront Data"])
def get_menu_json():
    return _read_json("menu.json")


@app.get("/data/images.json", tags=["Storefront Data"])
def get_images_json():
    return _read_json("images.json")


@app.get("/api/menu", tags=["Menu API"])
def list_menu(
    category: str | None = Query(default=None, description="Filter by category key"),
    q: str | None = Query(default=None, description="Case-insensitive search query"),
):
    items = _read_json("menu.json")
    if category:
        items = [m for m in items if m.get("cat") == category]
    if q and q.strip():
        needle = q.strip().lower()
        items = [
            m
            for m in items
            if needle in m.get("name", "").lower()
            or needle in m.get("desc", "").lower()
            or needle in m.get("cat", "").lower()
        ]
    return {"count": len(items), "items": items}
