#!/usr/bin/env python3
# LibreTV source validator - run daily by GitHub Actions
# seed pool + harvest upstream -> merge persistent candidates -> probe -> write valid-only libretv-sources.json
import json, os, re, ssl, socket, time, urllib.request, urllib.parse, urllib.error
from datetime import datetime, timezone
from concurrent.futures import ThreadPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
CAND = os.path.join(ROOT, "candidates.json")
OUT  = os.path.join(ROOT, "libretv-sources.json")

# known-good / common Apple-CMS provide/vod endpoints (baseline, independent of upstream uptime)
SEED = [
  ("非凡二月红","http://ffzy5.tv/api.php/provide/vod"),
  ("非凡采集","http://ffzy.tv/api.php/provide/vod"),
  ("虎牙采集","https://www.huyaapi.com/api.php/provide/vod/from/hym3u8"),
  ("极速采集","https://jszyapi.com/api.php/provide/vod"),
  ("360采集","https://360zy.com/api.php/provide/vod"),
  ("火狐采集","https://hhzyapi.com/api.php/provide/vod"),
  ("百度采集","https://api.apibdzy.com/api.php/provide/vod"),
  ("量子资源","https://lzizy1.com/api.php/provide/vod"),
  ("红牛采集","https://www.hongniuzy2.com/api.php/provide/vod"),
  ("天涯资源","http://tyyszy.com/api.php/provide/vod"),
  ("索尼采集","https://suoniapi.com/api.php/provide/vod"),
  ("非凡资源","http://ffzy1.tv/api.php/provide/vod"),
  ("四九资源","https://49zy1.com/api.php/provide/vod"),
  ("奇虎采集","https://caiji.qhzyapi.com/api.php/provide/vod"),
  ("可可采集","https://kekezy1.com/api.php/provide/vod"),
  ("飞速采集","https://www.feisuzyapi.com/api.php/provide/vod"),
  ("暴风采集","https://bfzyapi.com/api.php/provide/vod"),
  ("小胡资源","http://c.xiaohu.icu/api.php/provide/vod"),
  ("卧龙资源","https://wolongzyw.com/api.php/provide/vod"),
  ("天空资源","https://api.tiankongapi.com/api.php/provide/vod"),
  ("极速资源","https://api.jszyapi.com/api.php/provide/vod"),
  ("量子直连","https://cj.lziapi.com/api.php/provide/vod"),
]

UPSTREAM = [
    "https://raw.githubusercontent.com/TVboxorg/TVbox/main/dist/official.json",
    "https://cdn.jsdelivr.net/gh/liu673cn/box@main/m.json",
    "http://550.3vcn.work/wdjyys.json",
    "https://tv.203511.xyz/0821.json",
    "https://700sjro44343.vicp.fun/eggp/0211/tv.json",
]
PROV = re.compile(r"/api\.php/provide/vod(?![^?#]*at/xml)", re.I)
UA = {"User-Agent": "Mozilla/5.0 (LibreTV-Validator)"}

def normalize(u):
    if not isinstance(u, str): return ""
    u = u.strip().split("#")[0].split("?")[0].rstrip("/")
    return u

def clean_name(s, url):
    if not s: return url
    s = re.sub(r"[\U00010000-\U0010ffff\u2190-\u27bf\u2b00-\u2bff\u2300-\u23ff\uFE0F\u2600-\u26ff]", "", str(s))
    s = re.sub(r"[┃┋|]", " ", s)
    s = re.split(r"·|•", s)[0]
    s = re.sub(r"\s+", " ", s).strip()
    return s or url

def enc(url):
    try:
        sp = urllib.parse.urlsplit(url)
        host = sp.hostname or ""
        try: host = host.encode("idna").decode("ascii")
        except Exception: pass
        port = ":%d" % sp.port if sp.port else ""
        path = urllib.parse.quote(sp.path, safe="/%")
        q = ("?" + sp.query) if sp.query else ""
        f = ("#" + sp.fragment) if sp.fragment else ""
        return "%s://%s%s%s%s%s" % (sp.scheme, host, port, path, q, f)
    except Exception:
        return url

def _open(url, timeout):
    ctx = ssl.create_default_context()
    ctx.check_hostname = False
    ctx.verify_mode = ssl.CERT_NONE
    req = urllib.request.Request(enc(url), headers=UA)
    return urllib.request.urlopen(req, timeout=timeout, context=ctx)

def tolerant(text):
    text = re.sub(r"^\s*//.*$", "", text, flags=re.M)
    text = re.sub(r",\s*([}\]])", r"\1", text)
    return text

def extract(data, hint=""):
    res = []
    def add(name, url):
        u = normalize(url)
        if not re.match(r"https?://", u, re.I): return
        if not PROV.search(u): return
        res.append({"name": clean_name(name, u), "url": u})
    if isinstance(data, list):
        for it in data:
            if isinstance(it, dict): add(it.get("name"), it.get("baseUrl") or it.get("url"))
    elif isinstance(data, dict):
        for s in (data.get("sources") or []):
            if isinstance(s, dict): add(s.get("name"), s.get("url"))
        for s in (data.get("sites") or []):
            if isinstance(s, dict): add(s.get("name"), s.get("api"))
    return res

def harvest():
    pool = []
    for feed in UPSTREAM:
        try:
            raw = _open(feed, 15).read().decode("utf-8-sig", "replace")
            data = json.loads(tolerant(raw))
            got = extract(data, feed)
            print("[harvest] %s -> %d" % (feed, len(got)))
            pool += got
        except Exception as e:
            print("[harvest] %s -> %s: %s" % (feed, type(e).__name__, e))
    return pool

def probe(url):
    last = "n/a"
    for u in (url + "?ac=list", url + "?ac=videolist"):
        t0 = time.time()
        try:
            body = _open(u, 12).read().decode("utf-8-sig", "replace")
            ms = int((time.time() - t0) * 1000)
            try: j = json.loads(body)
            except Exception:
                last = "JSONDecodeError"; continue
            code = j.get("code")
            lst = j.get("list")
            total = j.get("total") or j.get("pagecount") or 0
            n = len(lst) if isinstance(lst, list) else 0
            if code == 1 and (n > 0 or (isinstance(total, int) and total > 0)):
                return True, "%dms n=%d" % (ms, n or total), ms
            last = "code=%s empty" % code
        except urllib.error.HTTPError as e:
            last = "HTTP%d" % e.code
        except socket.gaierror:
            last = "DNS失败"
        except socket.timeout:
            last = "超时"
        except Exception as e:
            last = type(e).__name__
    return False, last, 0

def main():
    cand = []
    if os.path.exists(CAND):
        try:
            cand = json.load(open(CAND, encoding="utf-8"))
            if isinstance(cand, dict): cand = cand.get("sources", [])
        except Exception: cand = []
    harvested = harvest()
    seed = [{"name": clean_name(n, u), "url": normalize(u)} for n, u in SEED]
    seen = {}
    for s in seed + cand + harvested:
        u = normalize((s or {}).get("url"))
        if u and u not in seen: seen[u] = {"name": s.get("name") or u, "url": u}
    pool = list(seen.values())
    print("pool=%d (seed %d + persisted %d + harvested %d)" % (len(pool), len(seed), len(cand), len(harvested)))
    with ThreadPoolExecutor(max_workers=16) as ex:
        results = list(ex.map(lambda s: (s, probe(s["url"])), pool))
    valid = []
    for s, (ok, detail, _) in results:
        print("%s %-22s %-22s %s" % ("OK  " if ok else "DEAD", detail, s["name"][:22], s["url"]))
        if ok: valid.append({"name": s["name"], "url": s["url"]})
    vu = {}
    for s in valid: vu[s["url"]] = s
    valid = list(vu.values())
    out = {"name": "LibreTV-优质点播源聚合", "version": 2,
           "generated_at": datetime.now(timezone.utc).isoformat(),
           "sources": valid, "liveSources": []}
    json.dump(out, open(OUT, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    json.dump({"sources": pool}, open(CAND, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    print("VALID %d / %d -> %s" % (len(valid), len(pool), OUT))

if __name__ == "__main__":
    main()
