"""Program Londra — aplicație Streamlit editabilă de pe telefon.

Datele stau într-un fișier JSON. Pe Streamlit Cloud se salvează în repo-ul GitHub
(ramura `data`), ca toți cei cu linkul să vadă aceeași versiune. Local, fără
secrete, se salvează în data_local.json.
"""
import base64
import copy
import html
import json
import math
import re
import uuid
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

import requests
import streamlit as st

from icons import ICON_NAMES, svg

try:
    import folium
    from streamlit_folium import st_folium
except Exception:  # hartă opțională
    folium = None

try:
    from streamlit_sortables import sort_items
except Exception:  # drag & drop opțional
    sort_items = None

HERE = Path(__file__).parent
SEED = HERE / "data.json"
LOCAL = HERE / "data_local.json"
GH = "https://api.github.com"
TZ = ZoneInfo("Europe/London")

st.set_page_config(page_title="Program Londra", page_icon=":material/map:", layout="centered")

# ---------------------------------------------------------------- stil
st.markdown(
    """
<style>
.block-container{padding-top:3.2rem;max-width:860px}
.hero{background:#cf2a2e;color:#fff;border-radius:16px;padding:20px 20px 14px;margin-bottom:12px}
.hero h1{color:#fff;font-size:clamp(28px,6vw,42px);line-height:1.05;margin:0;padding:0;font-weight:800}
.hero p{margin:6px 0 12px;opacity:.92}
.facts{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:8px}
.fact{background:rgba(255,255,255,.15);border-radius:10px;padding:8px 12px}
.fact b{display:block;font-size:12px;font-weight:500;opacity:.85}
.fact span{font-weight:700}
.it{display:grid;grid-template-columns:78px minmax(0,1fr) 60px;gap:10px;align-items:start;padding:14px 0 4px;border-top:1px solid rgba(128,128,128,.25)}
.it .t{font-weight:800;color:#cf2a2e;font-size:15px;text-align:right;padding-top:2px}
.it .h{font-weight:700;font-size:17px;line-height:1.3}
.it .d{opacity:.75;font-size:15px;margin-top:2px}
.it .ic{background:#f6f7f9;border:1px solid #e4e6eb;border-radius:12px;width:60px;height:60px;display:grid;place-items:center}
.chip{display:inline-block;font-size:12px;font-weight:600;padding:2px 9px;border-radius:999px;margin:6px 6px 0 0;background:#e6f3f5;color:#0f6f7c}
.chip.b{background:#fff1d6;color:#7a4b00}
.chip.p{background:#f3e8ff;color:#5b21b6}
.it.eve .t::after{content:" ●";color:#cf2a2e}
.next{background:#0f6f7c;color:#fff;border-radius:12px;padding:10px 14px;margin:6px 0 12px}
.next b{color:#fff}
.legs a{color:#0f6f7c;font-weight:600}
@media(max-width:520px){.it{grid-template-columns:58px minmax(0,1fr) 48px}.it .ic{width:48px;height:48px}.it .ic svg{width:42px;height:42px}}
</style>
""",
    unsafe_allow_html=True,
)

ss = st.session_state


# ---------------------------------------------------------------- persistență
class Conflict(Exception):
    pass


def secret(key, default=None):
    try:
        return st.secrets.get(key, default)
    except Exception:
        return default


def gh_cfg():
    tok, repo = secret("GITHUB_TOKEN"), secret("GITHUB_REPO")
    if tok and repo:
        return {"tok": tok, "repo": repo, "branch": secret("DATA_BRANCH", "data"), "path": secret("DATA_FILE", "data.json")}
    return None


def gh_h(c):
    return {"Authorization": f"Bearer {c['tok']}", "Accept": "application/vnd.github+json", "X-GitHub-Api-Version": "2022-11-28"}


def gh_ensure_branch(c):
    r = requests.get(f"{GH}/repos/{c['repo']}/git/ref/heads/{c['branch']}", headers=gh_h(c), timeout=15)
    if r.status_code == 200:
        return
    info = requests.get(f"{GH}/repos/{c['repo']}", headers=gh_h(c), timeout=15)
    info.raise_for_status()
    base = info.json()["default_branch"]
    ref = requests.get(f"{GH}/repos/{c['repo']}/git/ref/heads/{base}", headers=gh_h(c), timeout=15)
    ref.raise_for_status()
    r = requests.post(f"{GH}/repos/{c['repo']}/git/refs", headers=gh_h(c), timeout=15,
                      json={"ref": f"refs/heads/{c['branch']}", "sha": ref.json()["object"]["sha"]})
    if r.status_code not in (201, 422):
        r.raise_for_status()


def gh_load(c):
    gh_ensure_branch(c)
    r = requests.get(f"{GH}/repos/{c['repo']}/contents/{c['path']}", params={"ref": c["branch"]}, headers=gh_h(c), timeout=15)
    if r.status_code == 404:
        return None, None
    r.raise_for_status()
    j = r.json()
    return json.loads(base64.b64decode(j["content"]).decode("utf-8")), j["sha"]


def gh_save(c, data, sha, msg):
    body = {"message": msg, "branch": c["branch"],
            "content": base64.b64encode(json.dumps(data, ensure_ascii=False, indent=2).encode("utf-8")).decode()}
    if sha:
        body["sha"] = sha
    r = requests.put(f"{GH}/repos/{c['repo']}/contents/{c['path']}", headers=gh_h(c), json=body, timeout=20)
    if r.status_code in (409, 422):
        raise Conflict()
    r.raise_for_status()
    return r.json()["content"]["sha"]


def load_all():
    c = gh_cfg()
    if c:
        data, sha = gh_load(c)
        if data is None:
            data = json.loads(SEED.read_text("utf-8"))
            sha = gh_save(c, data, None, "Inițializare program")
        return data, sha, "github"
    path = LOCAL if LOCAL.exists() else SEED
    return json.loads(path.read_text("utf-8")), None, "local"


def reload():
    ss.data, ss.sha, ss.backend = load_all()
    ss.loaded_at = datetime.now(TZ).strftime("%H:%M")


def save(msg):
    try:
        if ss.backend == "github":
            ss.sha = gh_save(gh_cfg(), ss.data, ss.sha, msg)
        else:
            LOCAL.write_text(json.dumps(ss.data, ensure_ascii=False, indent=2), "utf-8")
        ss.flash = ("ok", f"Salvat: {msg}")
    except Conflict:
        reload()
        ss.flash = ("warn", "Cineva a modificat programul între timp. L-am reîncărcat, refă ultima modificare.")
    except Exception as e:  # noqa: BLE001
        ss.flash = ("err", f"Nu s-a putut salva ({e}).")
    st.rerun()


if "data" not in ss:
    try:
        reload()
    except Exception as e:  # noqa: BLE001
        st.error(f"Nu pot încărca programul: {e}")
        st.stop()

D = ss.data
D.setdefault("places", {})
D.setdefault("members", [])
D.setdefault("checklist", [])
D.setdefault("expenses", [])


# ---------------------------------------------------------------- utilitare
def esc(x):
    return html.escape(str(x or ""))


def new_id(prefix="a"):
    return prefix + uuid.uuid4().hex[:8]


def hav(a, b):
    la1, lo1, la2, lo2 = map(math.radians, (a["lat"], a["lon"], b["lat"], b["lon"]))
    x = math.sin((la2 - la1) / 2) ** 2 + math.cos(la1) * math.cos(la2) * math.sin((lo2 - lo1) / 2) ** 2
    return 12742 * math.asin(math.sqrt(x))


def fkm(k):
    return f"{k:.1f}".replace(".", ",") if k < 10 else str(round(k))


def walk(k):
    m = round(k * 1.25 / 4.8 * 60)
    return f"{m} min" if m < 60 else f"{m // 60} h {m % 60} min"


def gmaps_dir(a, b):
    return f"https://www.google.com/maps/dir/?api=1&origin={a['lat']},{a['lon']}&destination={b['lat']},{b['lon']}&travelmode=transit"


def gmaps_pt(p):
    return f"https://www.google.com/maps/search/?api=1&query={p['lat']},{p['lon']}"


COORD_PATTERNS = [
    r"@(-?\d+\.\d+),(-?\d+\.\d+)",
    r"!3d(-?\d+\.\d+)!4d(-?\d+\.\d+)",
    r"[?&](?:q|ll|query|center|destination)=(-?\d+\.\d+)(?:,|%2C)\s*(-?\d+\.\d+)",
    r"^\s*(-?\d{1,2}\.\d+)\s*[,; ]\s*(-?\d{1,3}\.\d+)\s*$",
]


def parse_coords(text):
    """Coordonate din link Google Maps sau din „lat, lng”."""
    text = (text or "").strip()
    if not text:
        return None
    for pat in COORD_PATTERNS:
        m = re.search(pat, text)
        if m:
            return float(m.group(1)), float(m.group(2))
    if text.startswith("http"):
        try:  # link scurt maps.app.goo.gl → urmăm redirecționarea
            r = requests.get(text, allow_redirects=True, timeout=10, headers={"User-Agent": "Mozilla/5.0"})
            for cand in [r.url] + [h.url for h in r.history]:
                for pat in COORD_PATTERNS[:3]:
                    m = re.search(pat, cand)
                    if m:
                        return float(m.group(1)), float(m.group(2))
            for pat in COORD_PATTERNS[:3]:
                m = re.search(pat, r.text[:200000])
                if m:
                    return float(m.group(1)), float(m.group(2))
        except Exception:  # noqa: BLE001
            return None
    return None


def start_minutes(t):
    m = re.search(r"(\d{1,2})[:.](\d{2})", t or "")
    return int(m.group(1)) * 60 + int(m.group(2)) if m else None


def day_by_id(did):
    return next(d for d in D["days"] if d["id"] == did)


# ---------------------------------------------------------------- editare (parolă)
def edit_allowed():
    pw = secret("EDIT_PASSWORD")
    return not pw or ss.get("pw_ok", False)


top_l, top_r = st.columns([3, 1])
with top_r:
    with st.popover("Editare", icon=":material/edit:", width="stretch"):
        if not secret("EDIT_PASSWORD"):
            st.caption("Nu e setată parolă (EDIT_PASSWORD), oricine cu linkul poate modifica.")
            ss.pw_ok = True
        elif ss.get("pw_ok"):
            st.success("Ești în modul editare.")
            if st.button("Ieși din editare", width="stretch"):
                ss.pw_ok = False
                st.rerun()
        else:
            pw = st.text_input("Parola", type="password", key="pw_in")
            if st.button("Intră", type="primary", width="stretch"):
                ss.pw_ok = pw == secret("EDIT_PASSWORD")
                if not ss.pw_ok:
                    st.error("Parolă greșită.")
                else:
                    st.rerun()
        st.divider()
        if st.button("Reîncarcă programul", icon=":material/refresh:", width="stretch"):
            reload()
            st.rerun()
        st.caption(f"Încărcat la {ss.get('loaded_at', '?')} · stocare: {'GitHub' if ss.backend == 'github' else 'locală'}")

EDIT = edit_allowed() and ss.get("edit_on", True)
with top_l:
    if edit_allowed():
        ss.edit_on = st.toggle("Mod editare", value=ss.get("edit_on", True))
        EDIT = ss.edit_on

if ss.backend == "local" and EDIT:
    st.warning("Salvare locală: pe Streamlit Cloud, modificările se pot pierde la repornire. Pune secretele GitHub (vezi README).", icon=":material/warning:")

if "flash" in ss:
    kind, msg = ss.pop("flash")
    {"ok": st.toast, "warn": st.warning, "err": st.error}[kind](msg)

T = D["trip"]
st.markdown(
    f"""<div class="hero"><h1>{esc(T.get('title'))}</h1><p>{esc(T.get('subtitle'))}</p>
<div class="facts"><div class="fact"><b>Sosire</b><span>{esc(T.get('arrival'))}</span></div>
<div class="fact"><b>Cazare</b><span>{esc(T.get('stay'))}</span></div>
<div class="fact"><b>Plecare</b><span>{esc(T.get('departure'))}</span></div></div></div>""",
    unsafe_allow_html=True,
)

# ---------------------------------------------------------------- „Urmează”
now = datetime.now(TZ)
today = next((d for d in D["days"] if d.get("date") == now.strftime("%Y-%m-%d")), None)
if today:
    nm = now.hour * 60 + now.minute
    upcoming = [i for i in today["items"] if (start_minutes(i["time"]) or -1) >= nm]
    if upcoming:
        u = upcoming[0]
        st.markdown(f'<div class="next">Urmează azi: <b>{esc(u["time"])} · {esc(u["title"])}</b></div>', unsafe_allow_html=True)

tab_prog, tab_check, tab_bani, tab_grup = st.tabs(["Program", "De bifat", "Cheltuieli", "Grup și setări"], key="section")


# ================================================================= PROGRAM
def place_options():
    return {pid: p["name"] for pid, p in sorted(D["places"].items(), key=lambda kv: kv[1]["name"].lower())}


def item_form(prefix, item, day_id):
    """Formular comun pentru adăugare / editare. Returnează dict sau None."""
    pl = place_options()
    keys = ["", *pl.keys(), "__new"]
    labels = {"": "Fără loc pe hartă", "__new": "Loc nou (link Google Maps sau coordonate)", **pl}
    with st.form(f"{prefix}_form", clear_on_submit=item is None):
        c1, c2 = st.columns([1, 2])
        time = c1.text_input("Ora", value=item.get("time", "") if item else "", placeholder="ex. 10:00 sau 15–17")
        title = c2.text_input("Activitate", value=item.get("title", "") if item else "")
        desc = st.text_area("Detalii", value=item.get("desc", "") if item else "", height=80)
        who = st.multiselect("Cine merge (gol = toți)", D["members"],
                             default=[w for w in (item.get("who", []) if item else []) if w in D["members"]])
        cur = (item or {}).get("place") or ""
        place = st.selectbox("Loc", keys, index=keys.index(cur) if cur in keys else 0, format_func=lambda k: labels[k])
        n1, n2 = st.columns(2)
        new_name = n1.text_input("Nume loc nou", placeholder="ex. Tower Bridge")
        new_link = n2.text_input("Link Google Maps sau „lat, lng”", placeholder="https://maps.app.goo.gl/…")
        c3, c4 = st.columns(2)
        icons = list(ICON_NAMES.keys())
        icon = c3.selectbox("Schiță", icons, index=icons.index(item.get("icon", "pin")) if item and item.get("icon") in icons else 0,
                            format_func=lambda k: ICON_NAMES[k])
        evening = c4.checkbox("Seara", value=bool(item and item.get("evening")))
        c5, c6 = st.columns(2)
        booking = c5.text_input("Rezervare / bilet", value=item.get("booking", "") if item else "", placeholder="cod, ora intrării…")
        link = c6.text_input("Link util", value=item.get("link", "") if item else "", placeholder="https://…")
        days = [d["id"] for d in D["days"]]
        move_to = st.selectbox("Ziua", days, index=days.index(day_id), format_func=lambda k: day_by_id(k)["label"])
        ok = st.form_submit_button("Salvează" if item else "Adaugă", type="primary", width="stretch")
    if not ok:
        return None
    if not title.strip():
        st.error("Scrie numele activității.")
        return None
    if place == "__new":
        co = parse_coords(new_link)
        if not new_name.strip() or not co:
            st.error("Pentru loc nou: scrie numele și un link Google Maps cu coordonate (sau „lat, lng”).")
            return None
        pid = new_id("p")
        D["places"][pid] = {"name": new_name.strip(), "lat": co[0], "lon": co[1]}
        place = pid
    return {"id": item["id"] if item else new_id(), "time": time.strip(), "title": title.strip(), "desc": desc.strip(),
            "who": who, "place": place or None, "icon": icon, "evening": evening, "booking": booking.strip(),
            "link": link.strip(), "_day": move_to}


def render_item(i, n=None):
    p = D["places"].get(i.get("place") or "")
    chips = ""
    if i.get("who"):
        chips += "".join(f'<span class="chip">{esc(w)}</span>' for w in i["who"])
    if i.get("booking"):
        chips += f'<span class="chip b">Rezervare: {esc(i["booking"])}</span>'
    if p:
        num = f"{n}. " if n else ""
        chips += f'<a class="chip p" href="{esc(gmaps_pt(p))}" target="_blank">{num}{esc(p["name"])}</a>'
    if i.get("link", "").startswith("https://"):
        chips += f'<a class="chip p" href="{esc(i["link"])}" target="_blank">Link</a>'
    st.markdown(
        f"""<div class="it {'eve' if i.get('evening') else ''}"><div class="t">{esc(i.get('time')) or '&nbsp;'}</div>
<div><div class="h">{esc(i['title'])}</div>{f'<div class="d">{esc(i["desc"])}</div>' if i.get('desc') else ''}<div>{chips}</div></div>
<div class="ic">{svg(i.get('icon', 'pin'))}</div></div>""",
        unsafe_allow_html=True,
    )


def apply_item(day, idx, res):
    target = day_by_id(res.pop("_day"))
    if idx is None:
        target["items"].append(res)
    elif target is day:
        day["items"][idx] = res
    else:
        day["items"].pop(idx)
        target["items"].append(res)


def day_map(day):
    pts, seq = [], []
    for i in day["items"]:
        p = D["places"].get(i.get("place") or "")
        if p:
            seq.append((i.get("place"), p))
    uniq = []
    for pid, p in seq:
        if pid not in [u[0] for u in uniq]:
            uniq.append((pid, p))
    if not uniq:
        st.info("Nicio activitate din ziua asta nu are loc pe hartă.")
        return {}
    base = T.get("base")
    nums, n = {}, 0
    for pid, _ in uniq:
        if pid != base:
            n += 1
            nums[pid] = n
    if folium:
        lats = [p["lat"] for _, p in uniq]
        lons = [p["lon"] for _, p in uniq]
        m = folium.Map(location=[sum(lats) / len(lats), sum(lons) / len(lons)], zoom_start=13, control_scale=True, tiles="CartoDB positron")
        if len(uniq) > 1:
            m.fit_bounds([[min(lats), min(lons)], [max(lats), max(lons)]], padding=(30, 30))
        line = [[p["lat"], p["lon"]] for _, p in seq]
        if len(line) > 1:
            folium.PolyLine(line, color="#cf2a2e", weight=4, dash_array="8 8", opacity=.85).add_to(m)
        for pid, p in uniq:
            home = pid == base
            label = "" if home else str(nums[pid])
            bg = "#cf2a2e" if home else "#15171c"
            folium.Marker(
                [p["lat"], p["lon"]], tooltip=p["name"],
                popup=folium.Popup(f'<b>{esc(p["name"])}</b><br><a href="{esc(gmaps_pt(p))}" target="_blank">Google Maps</a>', max_width=220),
                icon=folium.DivIcon(icon_size=(28, 28), icon_anchor=(14, 14),
                                    html=f'<div style="width:28px;height:28px;border-radius:50%;background:{bg};color:#fff;border:3px solid #fff;'
                                         f'box-shadow:0 1px 4px rgba(0,0,0,.4);display:grid;place-items:center;font:800 13px sans-serif">{label}</div>'),
            ).add_to(m)
        st_folium(m, height=380, use_container_width=True, returned_objects=[], key=f"map_{day['id']}")
    legs = []
    for (a_id, a), (b_id, b) in zip(seq, seq[1:]):
        if a_id == b_id:
            continue
        k = hav(a, b)
        tip = f"Mai bine cu metroul (pe jos ~{walk(k)})" if k > 2.5 else f"Pe jos ~{walk(k)}"
        legs.append(f'<li><b>{esc(a["name"])} → {esc(b["name"])}</b>: {fkm(k)} km · {tip} · <a href="{esc(gmaps_dir(a, b))}" target="_blank">Traseu</a></li>')
    if legs:
        st.markdown(f'<ul class="legs">{"".join(legs)}</ul>', unsafe_allow_html=True)
    st.caption("Distanțele sunt în linie dreaptă; pentru traseul exact apasă „Traseu”.")
    return nums


with tab_prog:
    labels = {d["id"]: d["label"] for d in D["days"]}
    default_day = (today or D["days"][0])["id"]
    sel = st.segmented_control("Ziua", list(labels.keys()), format_func=lambda k: labels[k],
                               default=ss.get("day", default_day), key="day_pick", label_visibility="collapsed")
    ss.day = sel or ss.get("day", default_day)
    day = day_by_id(ss.day)

    st.subheader(datetime.strptime(day["date"], "%Y-%m-%d").strftime("%d.%m.%Y") + " · " + day["label"])
    if EDIT:
        with st.expander("Notița zilei", icon=":material/sticky_note_2:"):
            note = st.text_area("Notiță", value=day.get("note", ""), label_visibility="collapsed", key=f"note_{day['id']}")
            if st.button("Salvează notița", key=f"savenote_{day['id']}"):
                day["note"] = note
                save(f"Notiță {day['label']}")
    if day.get("note"):
        st.caption(day["note"])

    # numerele locurilor (ca pe hartă)
    base = T.get("base")
    nums, n = {}, 0
    for it_ in day["items"]:
        pid = it_.get("place")
        if pid and pid in D["places"] and pid != base and pid not in nums:
            n += 1
            nums[pid] = n

    if not day["items"]:
        st.info("Nimic în program încă pentru ziua asta.")

    for idx, item in enumerate(day["items"]):
        render_item(item, nums.get(item.get("place")))
        if EDIT:
            with st.popover("Modifică", icon=":material/edit:", type="tertiary", key=f"pop_{item['id']}"):
                with st.container(horizontal=True):
                    if st.button("Sus", icon=":material/arrow_upward:", key=f"up_{item['id']}", disabled=idx == 0):
                        day["items"][idx - 1], day["items"][idx] = day["items"][idx], day["items"][idx - 1]
                        save(f"Reordonare {day['label']}")
                    if st.button("Jos", icon=":material/arrow_downward:", key=f"dn_{item['id']}", disabled=idx == len(day["items"]) - 1):
                        day["items"][idx + 1], day["items"][idx] = day["items"][idx], day["items"][idx + 1]
                        save(f"Reordonare {day['label']}")
                res = item_form(f"ed_{item['id']}", item, day["id"])
                if res:
                    apply_item(day, idx, res)
                    save(f"Editat: {res['title']}")
                st.divider()
                with st.container(horizontal=True, vertical_alignment="center"):
                    sure = st.checkbox("Confirm", key=f"sure_{item['id']}")
                    if st.button("Șterge activitatea", icon=":material/delete:", key=f"del_{item['id']}", disabled=not sure):
                        ss.undo = (day["id"], idx, copy.deepcopy(item))
                        day["items"].pop(idx)
                        save(f"Șters: {item['title']}")

    if EDIT and ss.get("undo"):
        did, uidx, uitem = ss.undo
        if st.button(f"Anulează ștergerea „{uitem['title']}”", icon=":material/undo:"):
            day_by_id(did)["items"].insert(uidx, uitem)
            ss.undo = None
            save(f"Restaurat: {uitem['title']}")

    if EDIT:
        with st.expander("Adaugă activitate", icon=":material/add:", expanded=not day["items"]):
            res = item_form(f"add_{day['id']}", None, day["id"])
            if res:
                apply_item(day, None, res)
                save(f"Adăugat: {res['title']}")
        if len(day["items"]) > 1:
            with st.expander("Reordonează prin tragere", icon=":material/drag_indicator:"):
                if sort_items:
                    labels_ = [f"{k + 1}. {(i['time'] + ' · ') if i['time'] else ''}{i['title']}" for k, i in enumerate(day["items"])]
                    new = sort_items(labels_, key=f"sort_{day['id']}_{len(labels_)}")
                    if new != labels_:
                        order = [labels_.index(x) for x in new]
                        if st.button("Salvează ordinea", type="primary"):
                            day["items"] = [day["items"][k] for k in order]
                            save(f"Ordine nouă {day['label']}")
                else:
                    st.caption("Tragerea nu e disponibilă, folosește săgețile.")
                if st.button("Sortează după oră", icon=":material/schedule:"):
                    day["items"].sort(key=lambda i: (start_minutes(i["time"]) is None, start_minutes(i["time"]) or 0))
                    save(f"Sortat după oră {day['label']}")

    st.markdown("#### Harta zilei")
    day_map(day)


# ================================================================= DE BIFAT
with tab_check:
    st.subheader("De bifat înainte de plecare")
    for k, c in enumerate(D["checklist"]):
        cols = st.columns([8, 1]) if EDIT else [st.container()]
        v = cols[0].checkbox(c["text"], value=c["done"], key=f"chk_{c['id']}", disabled=not EDIT)
        if EDIT and v != c["done"]:
            c["done"] = v
            save(("Bifat: " if v else "Debifat: ") + c["text"])
        if EDIT and cols[1].button("", icon=":material/close:", key=f"chkdel_{c['id']}", help="Șterge"):
            D["checklist"].pop(k)
            save(f"Șters din listă: {c['text']}")
    if EDIT:
        with st.form("chk_add", clear_on_submit=True):
            t = st.text_input("Adaugă în listă", placeholder="ex. Adaptor priză UK")
            if st.form_submit_button("Adaugă", width="stretch") and t.strip():
                D["checklist"].append({"id": new_id("c"), "text": t.strip(), "done": False})
                save(f"Adăugat în listă: {t.strip()}")


# ================================================================= CHELTUIELI
with tab_bani:
    st.subheader("Cheltuieli împărțite")
    ex = D["expenses"]
    members = D["members"]
    if ex:
        total = sum(e["amount"] for e in ex)
        st.metric("Total cheltuit", f"£{total:,.2f}")
        bal = {m: 0.0 for m in members}
        for e in ex:
            split = [m for m in (e.get("split") or members) if m in bal] or members
            share = e["amount"] / len(split)
            if e["payer"] in bal:
                bal[e["payer"]] += e["amount"]
            for m in split:
                bal[m] -= share
        st.markdown("**Cine cui datorează**")
        cred = sorted([[m, v] for m, v in bal.items() if v > 0.005], key=lambda x: -x[1])
        debt = sorted([[m, -v] for m, v in bal.items() if v < -0.005], key=lambda x: -x[1])
        lines = []
        while cred and debt:
            pay = min(cred[0][1], debt[0][1])
            lines.append(f"- **{debt[0][0]}** îi dă lui **{cred[0][0]}** £{pay:.2f}")
            cred[0][1] -= pay
            debt[0][1] -= pay
            if cred[0][1] < .005:
                cred.pop(0)
            if debt[0][1] < .005:
                debt.pop(0)
        st.markdown("\n".join(lines) or "Sunteți chit.")
        st.markdown("**Toate cheltuielile**")
        for k, e in enumerate(ex):
            c1, c2 = st.columns([8, 1]) if EDIT else (st.container(), None)
            split = ", ".join(e.get("split") or ["toți"])
            c1.markdown(f"£{e['amount']:.2f} · {esc(e['desc'])} · plătit de **{esc(e['payer'])}** · împărțit: {esc(split)}")
            if EDIT and c2.button("", icon=":material/close:", key=f"exdel_{e['id']}"):
                D["expenses"].pop(k)
                save(f"Șters: {e['desc']}")
    else:
        st.caption("Nicio cheltuială încă.")
    if EDIT and members:
        with st.form("ex_add", clear_on_submit=True):
            c1, c2 = st.columns([2, 1])
            desc = c1.text_input("Pe ce", placeholder="ex. Cină Chinatown")
            amount = c2.number_input("Sumă (£)", min_value=0.0, step=1.0, format="%.2f")
            payer = st.selectbox("Cine a plătit", members)
            split = st.multiselect("Împărțit între (gol = toți)", members)
            if st.form_submit_button("Adaugă cheltuiala", width="stretch") and desc.strip() and amount > 0:
                D["expenses"].append({"id": new_id("e"), "desc": desc.strip(), "amount": round(amount, 2), "payer": payer,
                                      "split": split, "date": datetime.now(TZ).strftime("%Y-%m-%d")})
                save(f"Cheltuială: {desc.strip()}")


# ================================================================= GRUP ȘI SETĂRI
with tab_grup:
    st.subheader("Membri")
    st.write(", ".join(D["members"]) or "Niciun membru încă.")
    if EDIT:
        with st.form("mem_add", clear_on_submit=True):
            nm_ = st.text_input("Adaugă membru")
            if st.form_submit_button("Adaugă", width="stretch") and nm_.strip() and nm_.strip() not in D["members"]:
                D["members"].append(nm_.strip())
                save(f"Membru nou: {nm_.strip()}")
        if D["members"]:
            with st.form("mem_edit"):
                old = st.selectbox("Membru", D["members"])
                newn = st.text_input("Nume nou (gol = șterge membrul)")
                if st.form_submit_button("Aplică", width="stretch"):
                    for d in D["days"]:
                        for i in d["items"]:
                            i["who"] = [newn.strip() if w == old else w for w in i.get("who", []) if newn.strip() or w != old]
                    for e in D["expenses"]:
                        e["split"] = [newn.strip() if w == old else w for w in e.get("split", []) if newn.strip() or w != old]
                        if e["payer"] == old and newn.strip():
                            e["payer"] = newn.strip()
                    if newn.strip():
                        D["members"][D["members"].index(old)] = newn.strip()
                        save(f"Redenumit {old} → {newn.strip()}")
                    else:
                        D["members"].remove(old)
                        save(f"Șters membru {old}")

        st.subheader("Excursia")
        with st.form("trip_edit"):
            title = st.text_input("Titlu", T.get("title", ""))
            sub = st.text_input("Subtitlu", T.get("subtitle", ""))
            c1, c2, c3 = st.columns(3)
            arr = c1.text_input("Sosire", T.get("arrival", ""))
            stay = c2.text_input("Cazare", T.get("stay", ""))
            dep = c3.text_input("Plecare", T.get("departure", ""))
            if st.form_submit_button("Salvează", width="stretch"):
                T.update(title=title, subtitle=sub, arrival=arr, stay=stay, departure=dep)
                save("Date excursie")

        st.subheader("Zile")
        with st.form("day_edit"):
            did = st.selectbox("Ziua", [d["id"] for d in D["days"]], format_func=lambda k: day_by_id(k)["label"])
            c1, c2 = st.columns(2)
            lab = c1.text_input("Nume nou (gol = neschimbat)")
            dat = c2.text_input("Data AAAA-LL-ZZ (gol = neschimbată)")
            if st.form_submit_button("Salvează ziua", width="stretch"):
                d = day_by_id(did)
                if lab.strip():
                    d["label"] = lab.strip()
                if re.fullmatch(r"\d{4}-\d{2}-\d{2}", dat.strip()):
                    d["date"] = dat.strip()
                save(f"Zi modificată: {d['label']}")
        with st.form("day_add", clear_on_submit=True):
            c1, c2 = st.columns(2)
            lab = c1.text_input("Zi nouă: nume", placeholder="ex. Duminică 3")
            dat = c2.text_input("Data AAAA-LL-ZZ", placeholder="2027-01-03")
            if st.form_submit_button("Adaugă zi", width="stretch") and lab.strip() and re.fullmatch(r"\d{4}-\d{2}-\d{2}", dat.strip()):
                D["days"].append({"id": new_id("d"), "date": dat.strip(), "label": lab.strip(), "note": "", "status": "set", "items": []})
                D["days"].sort(key=lambda d: d["date"])
                save(f"Zi nouă: {lab.strip()}")

        st.subheader("Locuri salvate")
        with st.form("place_add", clear_on_submit=True):
            c1, c2 = st.columns(2)
            pn = c1.text_input("Nume loc")
            pl = c2.text_input("Link Google Maps sau „lat, lng”")
            if st.form_submit_button("Salvează locul", width="stretch"):
                co = parse_coords(pl)
                if pn.strip() and co:
                    D["places"][new_id("p")] = {"name": pn.strip(), "lat": co[0], "lon": co[1]}
                    save(f"Loc nou: {pn.strip()}")
                else:
                    st.error("Nu am găsit coordonate în link.")
        base_opts = list(D["places"].keys())
        with st.form("base_edit"):
            b = st.selectbox("Cazarea pe hartă (punctul roșu)", base_opts,
                             index=base_opts.index(T["base"]) if T.get("base") in base_opts else 0,
                             format_func=lambda k: D["places"][k]["name"])
            if st.form_submit_button("Setează cazarea", width="stretch"):
                T["base"] = b
                save("Cazare pe hartă")

        st.subheader("Copie de siguranță")
        st.download_button("Descarcă programul (JSON)", json.dumps(D, ensure_ascii=False, indent=2), "program-londra.json",
                           "application/json", width="stretch")
        up = st.file_uploader("Restaurează dintr-un JSON", type="json")
        if up and st.button("Restaurează acum", type="primary"):
            try:
                new = json.loads(up.read().decode("utf-8"))
                assert "days" in new and "trip" in new
                ss.data = new
                save("Restaurat din copie")
            except Exception:  # noqa: BLE001
                st.error("Fișier invalid.")
    else:
        st.caption("Intră în modul editare ca să modifici membrii, zilele și locurile.")
