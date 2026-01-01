from fastapi import FastAPI, Request, Response
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from pathlib import Path
import json
import os
import logging
from uuid import uuid4

app = FastAPI()
app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")

# write votes file to current working directory to avoid confusion about relative paths
DATA_DIR = Path.cwd()
VOTES_FILE = DATA_DIR / "votes.json"
VOTERS_FILE = DATA_DIR / "voters.json"

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")

# Sample categories and participants. Replace image paths with your actual paths.
CATEGORIES = [
    {
        "id": "best-actor",
        "title": "Талка кинг",
        "image": "F:\talka\pic\Gemini_Generated_Image_4ul6yk4ul6yk4ul6.png",  # <-- подставьте путь к картинке
        "participants": [
            {"id": "p1", "name": "Лаша Убилава", "image": "F:\talka\pic\photo_2025-12-25_22-29-45.jpg"},
            {"id": "p2", "name": "Руслан Идрисов", "image": "F:\talka\pic\photo_2025-11-07_14-58-19.jpg"},
            {"id": "p3", "name": "Всеволод Николаев", "image": "F:\talka\pic\photo_2025-04-06_19-38-48.jpg"},
            {"id": "p4", "name": "Леван Хучуа", "image": "F:\talka\pic\photo_2023-11-28_20-30-14.jpg"},
            {"id": "p5", "name": "Размик Казарян", "image": "F:\talka\pic\photo_2025-03-27_16-40-13.jpg"},
            {"id": "p6", "name": "Андрей", "image": "F:\talka\pic\photo_2023-04-02_22-55-36.jpg"},
            {"id": "p7", "name": "Эмиль Николаев", "image": "F:\talka\pic\photo_2025-11-09_19-31-45.jpg"},
            {"id": "p9", "name": "Степан Охрана", "image": "F:\talka\pic\photo_2025-11-09_17-23-18.jpg"},
            {"id": "p10", "name": "Арсен Валиев", "image": "F:\talka\pic\photo_2022-10-25_09-23-35.jpg"},




        ],
    },
    {
        "id": "best-actress",
        "title": "Талка квин",
        "image": "F:\talka\pic\Gemini_Generated_Image_5m5bsh5m5bsh5m5b.png",  # <-- подставьте путь к картинке
        "participants": [
            {"id": "p11", "name": "Лаша Убилава", "image": "F:\talka\pic\Gemini_Generated_Image_i0hai9i0hai9i0ha.png"},
            {"id": "p12", "name": "Руслан Идрисов", "image": "F:\talka\pic\Gemini_Generated_Image_8jwvqq8jwvqq8jwv.png"},
            {"id": "p13", "name": "Всеволод Николаев", "image": "F:\talka\pic\Gemini_Generated_Image_dlvj52dlvj52dlvj.png"},
            {"id": "p14", "name": "Леван Хучуа", "image": "F:\talka\pic\Gemini_Generated_Image_o9bg0ko9bg0ko9bg.png"},
            {"id": "p15", "name": "Размик Казарян", "image": "F:\talka\pic\Gemini_Generated_Image_x7uza6x7uza6x7uz.png"},
            {"id": "p16", "name": "Андрей", "image": "F:\talka\pic\Gemini_Generated_Image_4s5ac44s5ac44s5a.png"},
            {"id": "p17", "name": "Эмиль Николаев", "image": "F:\talka\pic\Gemini_Generated_Image_5k01n25k01n25k01.png"},
            {"id": "p18", "name": "Степан Охрана", "image": "F:\talka\pic\Gemini_Generated_Image_b5u6x0b5u6x0b5u6.png"},
            {"id": "p19", "name": "Катя Матохина", "image": "F:\talka\static\pic\photo_2025-08-03_07-50-36.jpg"},
        ],
    },
    {
        "id": "katka-of-year",
        "title": "Катка года",
        "image": "F:\talka\pic\Gemini_Generated_Image_r6wu08r6wu08r6wu.png",
        "participants": [
            {"id": "k1", "name": "Аляль", "image": "F:\talka\pic\Аляль.mp4"},
            {"id": "k2", "name": "Денай года", "image": "F:\talka\pic\денай.mp4"},
            {"id": "k3", "name": "Чипсы кортеля", "image": "F:\talka\pic\Чипсы.mp4"},
            {"id": "k4", "name": "Алхимик года", "image": "F:\talka\pic\Далбайоб.mp4"},
            {"id": "k5", "name": "Каучук года", "image": "F:\talka\pic\Коучук 3.mp4"},
            {"id": "k6", "name": "Я плент дефаю", "image": "F:\talka\pic\Counter-strike 2 2025.01.25 - 22.53.20.03.DVR.mp4"},
        ],
    },
    {
        "id": "ambassador-durdoma",
        "title": "Амбассадор дурдома",
        "image": "F:\talka\pic\Gemini_Generated_Image_jmjxv6jmjxv6jmjx.png",
        "participants": [
            {"id": "a1", "name": "Степан Охрана", "image": "F:\talka\pic\photo_2025-11-09_17-23-18.jpg"},
            {"id": "a2", "name": "Леван Хучуа", "image": "F:\talka\pic\photo_2023-11-28_20-30-14.jpg"},
            {"id": "a3", "name": "Арсен Валиев", "image": "F:\talka\pic\photo_2022-10-25_09-23-35.jpg"},
        ],
    },
    {
        "id": "event-of-year",
        "title": "Ивент года",
        "image": "F:\talka\pic\Gemini_Generated_Image_g8tbdlg8tbdlg8tb.png",
        "participants": [
            {"id": "e1", "name": "Похороны Лёхи", "image": r"F:\talka\pic\video.mp4"},
            {"id": "e2", "name": "Рыбалка в апреле", "image": "F:\talka\pic\doc_2025-12-25_22-52-11.mp4"},
            {"id": "e3", "name": "Секретный новый год на флетовской даче. 2012 год", "image": "F:\talka\pic\doc_2025-12-25_22-54-39.mp4"},
            {"id": "e4", "name": "Косплей года", "image": r"F:\talka\pic\video_2025-12-25_22-25-04.mp4"},
        ],
    },
    {
        "id": "pair-of-year",
        "title": "Пара года",
        "image": "F:\talka\pic\Gemini_Generated_Image_mpqnafmpqnafmpqn.png",
        "participants": [
            {"id": "pr1", "name": "Леван и Катя", "image": "F:\talka\static\pic\photo_2025-12-26_20-07-05.jpg"},
            {"id": "pr2", "name": "Лаша и бабка с люблино", "image": "F:\talka\pic\detail_bb6a907e0aaac2cf49433aa1734b023a.jpg"},
            {"id": "pr3", "name": "Степа и Ангелиночка", "image": "F:\talka\pic\Gemini_Generated_Image_3vu1dh3vu1dh3vu1.png"},
        ],
    },
]


def ensure_data_dir():
    # ensure parent directory exists for VOTES_FILE (when DATA_DIR is cwd this is no-op)
    os.makedirs(VOTES_FILE.parent, exist_ok=True)
 
# Normalize category and participant data at runtime:
# - convert Windows absolute paths like "F:\talka\pic\file.mp4" to web paths under /static/pic/<basename>
# - if a participant has a video path in the image field (mp4/mov/webm), move it to "video" and set a poster placeholder
# - ensure participant ids are unique within each category
import os as _os
import re

def _normalize_categories():
    for cat in CATEGORIES:
        # normalize category image path if it's a Windows path
        cat_image = cat.get("image")
        if isinstance(cat_image, str):
            # sanitize control characters produced by unescaped backslashes in string literals
            cat_image_sanitized = re.sub(r'[\x00-\x1f]+', '\\\\', cat_image)
            if ("\\" in cat_image_sanitized) or cat_image_sanitized.startswith("F:"):
                cat["image"] = f"/static/pic/{_os.path.basename(cat_image_sanitized)}"

        seen_ids = {}
        participants = cat.get("participants", [])
        for idx, p in enumerate(participants):
            # ensure unique id within category
            orig_id = p.get("id") or f"p{idx+1}"
            if orig_id in seen_ids:
                seen_ids[orig_id] += 1
                new_id = f"{orig_id}_{seen_ids[orig_id]}"
            else:
                seen_ids[orig_id] = 1
                new_id = orig_id
            p["id"] = new_id

            # normalize paths for participant media
            img = p.get("image")
            if isinstance(img, str):
                # sanitize control characters that may appear from unescaped backslashes like '\v' or '\t'
                img_sanitized = re.sub(r'[\x00-\x1f]+', '\\\\', img)
                # Windows path or backslashes -> convert to /static/pic/<basename>
                if ("\\" in img_sanitized) or img_sanitized.startswith("F:"):
                    basename = _os.path.basename(img_sanitized)
                    if basename.lower().endswith((".mp4", ".mov", ".webm")):
                        p["video"] = f"/static/pic/{basename}"
                        p["image"] = p.get("image") if not p.get("image", "").lower().endswith((".mp4", ".mov", ".webm")) else "/static/images/video_placeholder.jpg"
                    else:
                        p["image"] = f"/static/pic/{basename}"
                # if image string already points to an mp4 (relative) move to video
                elif img.lower().endswith((".mp4", ".mov", ".webm")):
                    basename = _os.path.basename(img)
                    p["video"] = f"/static/pic/{basename}"
                    p["image"] = "/static/images/video_placeholder.jpg"

_normalize_categories()

def load_votes():
    ensure_data_dir()
    if VOTES_FILE.exists():
        try:
            return json.loads(VOTES_FILE.read_text(encoding="utf-8"))
        except Exception:
            return {}
    return {}


def load_voters():
    ensure_data_dir()
    if VOTERS_FILE.exists():
        try:
            return json.loads(VOTERS_FILE.read_text(encoding="utf-8"))
        except Exception:
            return {}
    return {}


def save_voters(voters: dict):
    ensure_data_dir()
    VOTERS_FILE.write_text(json.dumps(voters, ensure_ascii=False, indent=2), encoding="utf-8")


def save_votes(votes: dict):
    ensure_data_dir()
    VOTES_FILE.write_text(json.dumps(votes, ensure_ascii=False, indent=2), encoding="utf-8")


@app.get("/", response_class=HTMLResponse)
async def index(request: Request):
    votes = load_votes()
    return templates.TemplateResponse(
        "index.html", {"request": request, "categories": CATEGORIES, "votes": votes}
    )


@app.post("/vote")
async def vote(request: Request, response: Response, payload: dict):
    category = payload.get("category")
    participant = payload.get("participant")
    if not category or not participant:
        return JSONResponse({"error": "missing category or participant"}, status_code=400)

    # identify voter by cookie; create one if absent
    voter_id = request.cookies.get("voter_id")
    if not voter_id:
        voter_id = str(uuid4())
        # set cookie long-lived, HTTP only
        response.set_cookie("voter_id", voter_id, max_age=10 * 365 * 24 * 3600, httponly=True)

    voters = load_voters()
    if voter_id not in voters:
        voters[voter_id] = {}
    # prevent voting more than once per category
    if category in voters[voter_id]:
        return JSONResponse(
            {"error": "already_voted", "voted_for": voters[voter_id][category]},
            status_code=403,
        )

    # record voter's choice
    voters[voter_id][category] = participant
    save_voters(voters)

    # update aggregate counts
    votes = load_votes()
    if category not in votes:
        votes[category] = {}
    votes[category][participant] = votes[category].get(participant, 0) + 1
    save_votes(votes)
    logging.info("Vote recorded: category=%s participant=%s voter=%s total=%s", category, participant, voter_id, votes[category][participant])
    return {"ok": True, "votes_for_participant": votes[category][participant]}


if __name__ == "__main__":
    import uvicorn

    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)


