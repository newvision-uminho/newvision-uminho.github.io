"""Generate recorded narrations for every page and language with Azure neural voices.
Reads the built site in _site/, writes audio/<lang>/NN-page.mp3 (skips recordings whose page text has not changed).
Needs env AZURE_SPEECH_KEY (and optionally AZURE_SPEECH_REGION)."""
import os, re, sys, time, json, hashlib, urllib.request
from xml.sax.saxutils import escape
from bs4 import BeautifulSoup

KEY = os.environ["AZURE_SPEECH_KEY"].strip()
REGION = (os.environ.get("AZURE_SPEECH_REGION") or "francecentral").strip()
PAGES = ["index", "mission", "sustainability", "ethics", "partners", "feedback"]
VOICES = {"en": ("en-US", "en-US-AvaNeural"), "pt": ("pt-PT", "pt-PT-RaquelNeural"),
          "de": ("de-DE", "de-DE-KatjaNeural"), "es": ("es-ES", "es-ES-ElviraNeural"),
          "fr": ("fr-FR", "fr-FR-DeniseNeural"), "it": ("it-IT", "it-IT-ElsaNeural"),
          "uk": ("uk-UA", "uk-UA-PolinaNeural"), "ru": ("ru-RU", "ru-RU-SvetlanaNeural"),
          "pl": ("pl-PL", "pl-PL-AgnieszkaNeural")}
FORCE = os.environ.get("FORCE", "") == "1"


def lines(path):
    s = BeautifulSoup(open(path, encoding="utf-8").read(), "html.parser")
    out = []
    for e in s.find("main").select("h1,h2,h3,p,li,figcaption,[data-read]"):
        if e.has_attr("data-noread") or e.find_parent(attrs={"data-noread": True}) \
                or e.find_parent(["form", "label"]) or e.find_parent(id="reader") \
                or e.find_parent(class_="form-card") or "sx-stats-label" in (e.get("class") or []):
            continue
        if e.name == "li" and e.select_one("h3,p"):
            continue
        t = re.sub(r"\s+", " ", e.get("data-read") or e.get_text(" ")).strip()
        if not t or "↗" in t:
            continue
        t = t.replace("→", "").replace("·", ",").strip()
        if t and t[-1] not in ".!?:;…":
            t += "."
        out.append(t)
    return out


def tts(locale, voice, text):
    ssml = (f'<speak version="1.0" xml:lang="{locale}"><voice name="{voice}">'
            f'{text}</voice></speak>').encode("utf-8")
    for attempt in range(6):
        req = urllib.request.Request(
            f"https://{REGION}.tts.speech.microsoft.com/cognitiveservices/v1", data=ssml,
            headers={"Ocp-Apim-Subscription-Key": KEY, "Content-Type": "application/ssml+xml",
                     "X-Microsoft-OutputFormat": "audio-24khz-48kbitrate-mono-mp3",
                     "User-Agent": "newvision-site"})
        try:
            with urllib.request.urlopen(req, timeout=120) as r:
                return r.read()
        except urllib.error.HTTPError as e:
            print("  HTTP", e.code, e.read()[:200], file=sys.stderr)
            if e.code in (429, 500, 503):
                time.sleep(20 * (attempt + 1)); continue
            raise
    raise RuntimeError("TTS failed")


def chunks(ls, limit=2500):
    cur, n = [], 0
    for l in ls:
        piece = escape(l) + ('<break time="500ms"/>' if not l.endswith(".") or len(l) < 80 else " ")
        if cur and n + len(piece) > limit:
            yield "".join(cur); cur, n = [], 0
        cur.append(piece); n += len(piece)
    if cur:
        yield "".join(cur)


HF = "audio/hashes.json"   # text fingerprint of each recording: a page whose text changed is recorded again
H = json.load(open(HF)) if os.path.exists(HF) else {}
total = 0
for lang, (locale, voice) in VOICES.items():
    os.makedirs(f"audio/{lang}", exist_ok=True)
    for n, p in enumerate(PAGES, 1):
        dst = f"audio/{lang}/{n:02d}-{p}.mp3"
        src = f"_site/{p}.html" if lang == "en" else f"_site/{lang}/{p}.html"
        ls = lines(src)
        fp = hashlib.sha1("\n".join(ls).encode("utf-8")).hexdigest()[:12]
        if os.path.exists(dst) and H.get(dst) == fp and not FORCE:
            continue
        total += sum(len(l) for l in ls)
        data = b"".join(tts(locale, voice, c) for c in chunks(ls))
        open(dst, "wb").write(data)
        H[dst] = fp
        json.dump(H, open(HF, "w"), indent=0, sort_keys=True)
        print(dst, len(data) // 1024, "KB", flush=True)
        time.sleep(3)
print("characters sent:", total)
