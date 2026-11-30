#!/usr/bin/env python3
# LibreTV Source Hunter v2.1 (inspired by lx-hunter) - run daily by GitHub Actions
# Stage 1: L1 Catalog + L2 Real Search (with title relevance check) + L3 M3U8/Segment Deep Probe + Quality Score + liveSources preservation
# Stage 2: Persistent state (failStreak 3-round grace, 7-day retention) + Markdown diagnostic report
# Stage 3: Multi-ecosystem recursive harvesting (TVBox / LunaTV / MoonTV / KVideo / ZY-Player / Ziyuanzhan) + GitHub tree crawl with SHA-256 dedupe
import hashlib, json, os, re, ssl, socket, time, urllib.request, urllib.parse, urllib.error
from datetime import datetime, timezone
from concurrent.futures import ThreadPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
if os.path.exists(os.path.join(ROOT, "candidates.json")):
    os.chdir(ROOT)

CAND = os.path.join(ROOT, "candidates.json") if os.path.basename(HERE) == "scripts" else os.path.join(HERE, "candidates.json")
OUT  = os.path.join(ROOT, "libretv-sources.json") if os.path.basename(HERE) == "scripts" else os.path.join(HERE, "libretv-sources.json")
CFG_PATH = os.path.join(ROOT if os.path.basename(HERE) == "scripts" else HERE, "config", "repos.json")
REPORT_PATH = os.path.join(ROOT if os.path.basename(HERE) == "scripts" else HERE, "reports", "latest.md")

SEED = [
    ("非凡二月红", "http://ffzy5.tv/api.php/provide/vod"),
    ("非凡资源HTTPS", "https://ffzy5.tv/api.php/provide/vod"),
    ("非凡采集", "http://ffzy.tv/api.php/provide/vod"),
    ("非凡API", "https://api.ffzyapi.com/api.php/provide/vod"),
    ("无广非凡线", "https://yonghu.ffzyapi8.com/api.php/provide/vod/from/ffm3u8/at/json"),
    ("非凡资源1", "http://ffzy1.tv/api.php/provide/vod"),
    ("360采集", "https://360zy.com/api.php/provide/vod"),
    ("360资源站", "https://360zyzz.com/api.php/provide/vod"),
    ("火狐采集", "https://hhzyapi.com/api.php/provide/vod"),
    ("百度采集", "https://api.apibdzy.com/api.php/provide/vod"),
    ("量子资源", "https://lzizy1.com/api.php/provide/vod"),
    ("量子直连", "https://cj.lziapi.com/api.php/provide/vod"),
    ("红牛采集", "https://www.hongniuzy2.com/api.php/provide/vod"),
    ("红牛资源3", "https://www.hongniuzy3.com/api.php/provide/vod"),
    ("红牛资源站", "http://hongniuzy2.com/api.php/provide/vod"),
    ("红牛M3U8", "http://hongniuzy2.com/api.php/provide/vod/from/hnm3u8"),
    ("U酷影视", "https://api.ukuapi88.com/api.php/provide/vod"),
    ("爱奇艺资源", "https://iqiyizyapi.com/api.php/provide/vod"),
    ("iqiyi资源", "https://www.iqiyizyapi.com/api.php/provide/vod"),
    ("金鹰点播", "https://jinyingzy.com/api.php/provide/vod"),
    ("金鹰HTTP", "http://jinyingzy.com/provide/vod"),
    ("金鹰影视", "https://jyzyapi.com/provide/vod"),
    ("金鹰云播", "https://jyzyapi.com/provide/vod/from/jinyingyun/at/json"),
    ("金鹰M3U8", "http://jyzyapi.com/provide/vod/from/jinyingm3u8"),
    ("大众资源", "https://cdn.dzzyapi.com/api.php/provide/vod"),
    ("无尽影视", "https://api.wujinapi.com/api.php/provide/vod"),
    ("无尽资源me", "https://api.wujinapi.me/api.php/provide/vod"),
    ("无尽资源com", "https://wujinzy.com/api.php/provide/vod"),
    ("樱花资源", "https://yhzy.cc/api.php/provide/vod"),
    ("樱花动漫", "https://m3u8.apiyhzy.com/api.php/provide/vod"),
    ("橘猫影视", "http://www.zitv.cc/api.php/provide/vod"),
    ("虎牙资源站", "https://huyazy.net/api.php/provide/vod"),
    ("豪华资源", "https://haohuazy.com/api.php/provide/vod"),
    ("豪华采集", "https://hhzyapi.com/api.php/provide/vod/from/hhm3u8/at/json"),
    ("速播采集", "https://subocj.com/api.php/provide/vod"),
    ("速播资源站", "https://www.suboziyuan.net/api.php/provide/vod"),
    ("魔都动漫", "https://caiji.moduapi.cc/api.php/provide/vod"),
    ("魔都资源", "https://www.mdzyapi.com/api.php/provide/vod"),
    ("淘片资源mc10", "https://taopianapi.com/cjapi/mc10/vod/json.html"),
    ("淘片资源mc", "https://taopianapi.com/cjapi/mc/vod/json.html"),
    ("猫眼资源top", "https://api.maoyanapi.top/api.php/provide/vod"),
    ("猫眼资源com", "https://maoyanzy.com/api.php/provide/vod"),
    ("索尼采集", "https://suoniapi.com/api.php/provide/vod"),
    ("四九资源", "https://49zy1.com/api.php/provide/vod"),
    ("奇虎采集", "https://caiji.qhzyapi.com/api.php/provide/vod"),
    ("可可采集", "https://kekezy1.com/api.php/provide/vod"),
    ("飞速采集", "https://www.feisuzyapi.com/api.php/provide/vod"),
    ("暴风采集", "https://bfzyapi.com/api.php/provide/vod"),
    ("小胡资源", "http://c.xiaohu.icu/api.php/provide/vod"),
    ("卧龙资源", "https://wolongzyw.com/api.php/provide/vod"),
    ("卧龙cc", "https://collect.wolongzy.cc/api.php/provide/vod"),
    ("天空资源", "https://api.tiankongapi.com/api.php/provide/vod"),
    ("极速资源", "https://api.jszyapi.com/api.php/provide/vod"),
    ("iKun资源", "https://ikunzyapi.com/api.php/provide/vod"),
    ("电影天堂", "http://caiji.dyttzyapi.com/api.php/provide/vod"),
    ("快车资源", "https://caiji.kuaichezy.org/api.php/provide/vod"),
    ("如意资源", "https://cj.rycjapi.com/api.php/provide/vod"),
    ("新浪资源", "https://api.xinlangapi.com/xinlangapi.php/provide/vod"),
    ("闪电资源", "https://xsd.sdzyapi.com/api.php/provide/vod"),
    ("光速资源", "https://api.guangsuapi.com/api.php/provide/vod"),
    ("牛牛资源", "https://api.niuniuzy.me/api.php/provide/vod"),
    ("豆瓣资源", "https://caiji.dbzy5.com/api.php/provide/vod"),
]

DEFAULT_FEEDS = [
    "https://raw.githubusercontent.com/TVboxorg/TVbox/main/dist/official.json",
    "https://cdn.jsdelivr.net/gh/liu673cn/box@main/m.json",
    "http://550.3vcn.work/wdjyys.json",
    "https://tv.203511.xyz/0821.json",
    "https://700sjro44343.vicp.fun/eggp/0211/tv.json",
    "https://raw.githubusercontent.com/hafrey1/LunaTV-config/main/jin18.json",
    "https://raw.githubusercontent.com/hafrey1/LunaTV-config/main/LunaTV-config.json",
    "https://raw.githubusercontent.com/qianqikun/LunaTV-config/main/LunaTV-config.json",
    "https://raw.githubusercontent.com/smallmain/moontv-aggr-config/main/full.json",
    "https://raw.githubusercontent.com/smallmain/moontv-aggr-config/main/build/health-report.json",
    "https://raw.githubusercontent.com/mylazily/ziyuanzhan/main/docs/data/sources.json",
    "https://mylazily.github.io/ziyuanzhan/data/latest.json",
    "https://www.ziyuanzu.com/api/v1/sources",
    "https://raw.githubusercontent.com/haojun19980728-prog/libretv-source-list/main/libretv-sources.json",
    "https://raw.githubusercontent.com/ljfbin2/tv-sources/main/sources.json",
    "https://raw.githubusercontent.com/puppet680/KVideo-config/main/KVideo-config.json",
    "https://raw.githubusercontent.com/335459215/kvideo-sources/main/sources.json",
    "https://raw.githubusercontent.com/snowyang228/lunatv-config/main/config.json",
    "https://raw.githubusercontent.com/zhw350442248/tvbox-source/main/tvbox-config-full.json",
    "https://raw.githubusercontent.com/boderline7/kvideo-config/main/dist/kvideo-normal.json",
    "https://raw.githubusercontent.com/vodtv/api/main/LunaTV-config.json",
    "https://raw.githubusercontent.com/oooopera/moontv_config/main/input.json",
    "https://raw.githubusercontent.com/heardic/shipinyuan/main/config.json",
    "https://raw.githubusercontent.com/Stardm0/MoonTV/main/config.json",
    "https://raw.githubusercontent.com/jeffernn/joyflix/main/config.json",
    "https://raw.githubusercontent.com/katelya77/KatelyaTV/main/config.json",
    "https://raw.githubusercontent.com/DaLongZhuaZi/moontv-config/main/config.json",
    "https://raw.githubusercontent.com/haogege8888/KatelyaTV/main/config.json",
    "https://raw.githubusercontent.com/vfdecl/zy-player-kankan-resource/master/resource.json",
    "https://raw.githubusercontent.com/chaoyangya/zyplayer-repo/main/zyplayer-repo.json",
    "https://raw.githubusercontent.com/YuanHsing/freed/master/TVBox/meow.json",
    "https://raw.githubusercontent.com/gaotianliuyun/gao/master/0825.json",
]

DEFAULT_REPOS = [
    "TVboxorg/TVbox",
    "liu673cn/box",
    "gaotianliuyun/gao",
    "YuanHsing/freed",
    "hafrey1/LunaTV-config",
    "smallmain/moontv-aggr-config",
    "mylazily/ziyuanzhan",
    "DaLongZhuaZi/moontv-config",
]

DEFAULT_KEYWORDS = ["我的有罪之人", "向往的冒险", "凡人"]

PROV = re.compile(
    r"(/(?:api\.php|xinlangapi\.php|jacloudapi\.php)/provide/vod|/provide/vod|/cjapi/[^\"'\s<>]*/vod/json|/inc/api[^\s\"'<>]*\.php)(?![^?#]*at/xml)",
    re.I,
)
ADULT_KW = re.compile(
    r"(18\+|AV|色情|情色|成人|伦理|福利|羞羞|蜜桃|番号|麻豆|91|丝袜|玉足|内射|巨乳|人妻|性爱|淫|色猫|色窝|老色逼|黄瓜|辣椒|草莓|香蕉|桃花|杏吧|森林|乐播|大地|鲨鱼|奥斯卡|玉兔|番号|美少女|饮水机|优异|白嫖|幸资源|奶香|哥哥|滴滴|湿点|葡萄|鸡坤|细胞|无套|啪啪|口交|爆乳|绿帽|自慰|下海|插逼|骚逼|嫩妹|约炮|avre|lbapiby|apilj|fhapi|msnii|slapibf|jkun|xibao|putao|didizy|ggmmzy|naixx|xzybb|uyiapi|ysj8|ckzy|sav1024|laosebi|semao|ucazy|yutuzy|shayu|aosika|dadiapi|leboapi|xingba|taohuazy|xiangjiao|caomei|lajiao|huanggua|madou|mitao|xiuxiu|fqzy|bhziyuan|bttcj|xiaojizy|douapi|ddapi|jipinvip|heiliao|apilsb|apiyutu|lbapi9|thzy1|155api|danaizi)",
    re.I,
)
PRIVATE_HOST = re.compile(
    r"^(localhost|127\.\d+\.\d+\.\d+|0\.0\.0\.0|10\.\d+\.\d+\.\d+|192\.168\.\d+\.\d+|172\.(1[6-9]|2\d|3[01])\.\d+\.\d+|169\.254\.\d+\.\d+|\[?::1\]?)$",
    re.I,
)
UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (LibreTV-Hunter/2.1)"}


def load_config():
    cfg = {
        "feeds": list(DEFAULT_FEEDS),
        "repos": list(DEFAULT_REPOS),
        "search_keywords": list(DEFAULT_KEYWORDS),
        "limits": {
            "max_sources_output": 100,
            "fail_streak_revoke": 3,
            "candidate_retention_days": 7,
            "max_candidates_per_repo": 25,
            "max_file_bytes": 1048576,
        },
    }
    if os.path.exists(CFG_PATH):
        try:
            user_cfg = json.load(open(CFG_PATH, encoding="utf-8"))
            if isinstance(user_cfg.get("feeds"), list):
                cfg["feeds"] = user_cfg["feeds"]
            if isinstance(user_cfg.get("repos"), list):
                cfg["repos"] = user_cfg["repos"]
            if isinstance(user_cfg.get("search_keywords"), list) and user_cfg["search_keywords"]:
                cfg["search_keywords"] = user_cfg["search_keywords"]
            if isinstance(user_cfg.get("limits"), dict):
                cfg["limits"].update(user_cfg["limits"])
        except Exception as e:
            print("[config] load failed, using defaults: %s" % e)
    return cfg


def normalize(u):
    if not isinstance(u, str):
        return ""
    u = u.strip().split("#")[0].split("?")[0].rstrip("/")
    return u


def clean_name(s, url):
    if not s:
        return url
    s = re.sub(r"[\U00010000-\U0010ffff\u2190-\u27bf\u2b00-\u2bff\u2300-\u23ff\uFE0F\u2600-\u26ff]", "", str(s))
    s = re.sub(r"[┃┋|]", " ", s)
    s = re.split(r"·|•", s)[0]
    s = re.sub(r"\s+", " ", s).strip()
    return s or url


def is_adult_source(name, url, group=""):
    combined = "%s %s %s" % (name or "", url or "", group or "")
    return bool(ADULT_KW.search(combined))


def is_private_or_invalid_url(url):
    try:
        sp = urllib.parse.urlsplit(url)
        if sp.scheme.lower() not in ("http", "https"):
            return True
        host = (sp.hostname or "").strip().lower()
        if not host or PRIVATE_HOST.match(host):
            return True
        return False
    except Exception:
        return True


def enc(url):
    try:
        sp = urllib.parse.urlsplit(url)
        host = sp.hostname or ""
        try:
            host = host.encode("idna").decode("ascii")
        except Exception:
            pass
        port = ":%d" % sp.port if sp.port else ""
        path = urllib.parse.quote(sp.path, safe="/%:@$,;~()!*'=")
        q = ("?" + urllib.parse.quote(sp.query, safe="=&/%:@$,;~()!*'")) if sp.query else ""
        f = ("#" + urllib.parse.quote(sp.fragment, safe="")) if sp.fragment else ""
        return "%s://%s%s%s%s%s" % (sp.scheme, host, port, path, q, f)
    except Exception:
        return url


def _open(url, timeout=6, extra_headers=None):
    ctx = ssl.create_default_context()
    ctx.check_hostname = False
    ctx.verify_mode = ssl.CERT_NONE
    headers = dict(UA)
    if extra_headers:
        headers.update(extra_headers)
    req = urllib.request.Request(enc(url), headers=headers)
    return urllib.request.urlopen(req, timeout=timeout, context=ctx)


def tolerant(text):
    text = re.sub(r"^\s*//.*$", "", text, flags=re.M)
    text = re.sub(r",\s*([}\]])", r"\1", text)
    return text


def extract(data, hint=""):
    res = []

    def add(name, url, group=""):
        u = normalize(url)
        if not re.match(r"https?://", u, re.I):
            return
        if is_private_or_invalid_url(u):
            return
        if not PROV.search(u):
            return
        if is_adult_source(name, u, group):
            return
        res.append({"name": clean_name(name, u), "url": u, "origin": hint})

    def walk(node):
        if isinstance(node, list):
            for it in node:
                walk(it)
        elif isinstance(node, dict):
            if node.get("group") == "premium" or node.get("is_adult") is True:
                return
            u = node.get("api") or node.get("url") or node.get("baseUrl") or node.get("ext")
            n = node.get("name") or node.get("key")
            grp = str(node.get("group") or "")
            if isinstance(u, str) and PROV.search(u):
                add(n, u, grp)
            for k, v in node.items():
                if isinstance(v, (dict, list)):
                    if isinstance(v, dict) and not v.get("name") and isinstance(k, str):
                        v = dict(v)
                        v["name"] = k
                    walk(v)

    walk(data)
    return res


def extract_regex_fallback(text, hint=""):
    res = []
    pattern = r"https?://[A-Za-z0-9._\-]+(?::\d+)?(?:/[^\s\"'<>`]*?)?(?:/api\.php/provide/vod|/provide/vod|/cjapi/[^\s\"'<>`]*/vod/json[^\s\"'<>`]*|/inc/api[^\s\"'<>`]*\.php)[^\s\"'<>`]*"
    for m in re.finditer(pattern, text, re.I):
        u = normalize(m.group(0))
        if u and not is_private_or_invalid_url(u) and PROV.search(u) and not is_adult_source("", u):
            host = urllib.parse.urlsplit(u).hostname or u
            res.append({"name": host, "url": u, "origin": hint})
    return res


def gh_headers():
    h = dict(UA)
    h["Accept"] = "application/vnd.github+json"
    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN") or ""
    if token.strip():
        h["Authorization"] = "Bearer " + token.strip()
    return h


def check_gh_quota(need):
    try:
        raw = _open("https://api.github.com/rate_limit", timeout=8, extra_headers=gh_headers()).read().decode("utf-8", "replace")
        j = json.loads(raw)
        core = (j.get("resources") or {}).get("core") or {}
        rem = core.get("remaining")
        lim = core.get("limit")
        if isinstance(rem, int):
            has_tok = bool((os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN") or "").strip())
            print("[crawl] GitHub API quota: %d/%d (%s)" % (rem, lim or 0, "token" if has_tok else "unauthenticated"))
            if rem < need:
                return False, "quota_low (%d<%d)" % (rem, need)
        return True, "ok"
    except Exception as e:
        return True, "quota_check_skipped (%s)" % type(e).__name__


def should_scan_repo_blob(path, size, max_bytes):
    if not path or not isinstance(path, str):
        return False
    if isinstance(size, int) and (size <= 20 or size > max_bytes):
        return False
    low = path.lower()
    if any(seg in low for seg in ("node_modules/", ".git/", "dist/assets/", "vendor/", "test/", "tests/", "__tests__/")):
        return False
    base = low.split("/")[-1]
    if base in ("package.json", "package-lock.json", "tsconfig.json", "composer.json", "manifest.json", "plugin.json", "registry.json", "candidates.json"):
        return False
    if not low.endswith(".json"):
        return False
    if re.search(r"(tv|box|vod|source|site|api|official|config|full|lite|normal|latest|m\.json|jsm\.json|XYQ|jar)", low):
        return True
    return "/" not in low


def crawl_repos(cfg, seen_hashes):
    repos = cfg.get("repos") or []
    if not repos:
        return [], {"repos_queried": 0, "files_fetched": 0, "dup_hash_skipped": 0, "extracted": 0, "status": "no_repos"}
    ok_q, q_msg = check_gh_quota(len(repos))
    stats = {"repos_queried": 0, "files_fetched": 0, "dup_hash_skipped": 0, "extracted": 0, "status": q_msg}
    if not ok_q:
        print("[crawl] skipped repo tree crawl: %s" % q_msg)
        return [], stats

    max_per_repo = int((cfg.get("limits") or {}).get("max_candidates_per_repo") or 25)
    max_bytes = int((cfg.get("limits") or {}).get("max_file_bytes") or 1048576)
    found = []

    for repo in repos:
        stats["repos_queried"] += 1
        tree_url = "https://api.github.com/repos/%s/git/trees/HEAD?recursive=1" % repo
        try:
            raw = _open(tree_url, timeout=10, extra_headers=gh_headers()).read().decode("utf-8", "replace")
            tree = json.loads(raw)
            if isinstance(tree, dict) and tree.get("message"):
                msg = str(tree.get("message"))
                print("[crawl] %s -> API message: %s" % (repo, msg[:80]))
                if "rate limit" in msg.lower():
                    stats["status"] = "rate_limited"
                    break
                continue
            items = (tree.get("tree") or []) if isinstance(tree, dict) else []
            cand_paths = []
            for it in items:
                if not isinstance(it, dict) or it.get("type") != "blob":
                    continue
                p = it.get("path") or ""
                sz = it.get("size") or 0
                if should_scan_repo_blob(p, sz, max_bytes):
                    cand_paths.append(p)
                    if len(cand_paths) >= max_per_repo:
                        break
            repo_got = 0
            for p in cand_paths:
                raw_url = "https://raw.githubusercontent.com/%s/HEAD/%s" % (
                    repo,
                    "/".join(urllib.parse.quote(part, safe="") for part in p.split("/")),
                )
                try:
                    content_bytes = _open(raw_url, timeout=10).read(max_bytes + 1)
                    if len(content_bytes) > max_bytes:
                        continue
                    stats["files_fetched"] += 1
                    h = hashlib.sha256(content_bytes).hexdigest()
                    if h in seen_hashes:
                        stats["dup_hash_skipped"] += 1
                        continue
                    seen_hashes.add(h)
                    txt = content_bytes.decode("utf-8-sig", "replace")
                    got = []
                    try:
                        data = json.loads(tolerant(txt))
                        got = extract(data, "repo:%s/%s" % (repo, p))
                    except Exception:
                        pass
                    got_re = extract_regex_fallback(txt, "repo:%s/%s" % (repo, p))
                    existing_u = {x["url"] for x in got}
                    for x in got_re:
                        if x["url"] not in existing_u:
                            got.append(x)
                    repo_got += len(got)
                    found.extend(got)
                except Exception:
                    continue
            print("[crawl] repo %s: %d candidate files -> %d vod endpoints" % (repo, len(cand_paths), repo_got))
        except urllib.error.HTTPError as e:
            print("[crawl] repo %s -> HTTP%d" % (repo, e.code))
            if e.code in (403, 429):
                stats["status"] = "rate_limited_http_%d" % e.code
                break
        except Exception as e:
            print("[crawl] repo %s -> %s: %s" % (repo, type(e).__name__, e))

    stats["extracted"] = len(found)
    return found, stats


def harvest(cfg):
    pool = []
    seen_hashes = set()
    feeds = cfg.get("feeds") or DEFAULT_FEEDS
    feed_stats = {"feeds_total": len(feeds), "feeds_ok": 0, "dup_hash_skipped": 0, "extracted": 0}
    max_bytes = int((cfg.get("limits") or {}).get("max_file_bytes") or 1048576) * 4

    def fetch_one_feed(feed):
        try:
            content_bytes = _open(feed, timeout=12).read(max_bytes)
            return (feed, content_bytes, None)
        except Exception as e:
            return (feed, None, e)

    with ThreadPoolExecutor(max_workers=12) as ex:
        feed_results = list(ex.map(fetch_one_feed, feeds))

    for feed, content_bytes, err in feed_results:
        if err is not None or content_bytes is None:
            print("[harvest] %s -> %s: %s" % (feed, type(err).__name__, err))
            continue
        h = hashlib.sha256(content_bytes).hexdigest()
        if h in seen_hashes:
            feed_stats["dup_hash_skipped"] += 1
            print("[harvest] %s -> skipped (duplicate SHA-256)" % feed)
            continue
        seen_hashes.add(h)
        raw = content_bytes.decode("utf-8-sig", "replace")
        got = []
        try:
            data = json.loads(tolerant(raw))
            got = extract(data, "feed:" + feed)
        except Exception:
            pass
        got_re = extract_regex_fallback(raw, "feed:" + feed)
        existing_u = {x["url"] for x in got}
        for x in got_re:
            if x["url"] not in existing_u:
                got.append(x)
        feed_stats["feeds_ok"] += 1
        feed_stats["extracted"] += len(got)
        print("[harvest] %s -> %d" % (feed, len(got)))
        pool += got

    repo_got, repo_stats = crawl_repos(cfg, seen_hashes)
    pool += repo_got
    return pool, {"feeds": feed_stats, "repos": repo_stats}


def extract_m3u8_candidates(play_url_str):
    if not isinstance(play_url_str, str) or not play_url_str.strip():
        return []
    m3u8s = []
    other = []
    for group in play_url_str.split("$$$"):
        for ep in group.split("#"):
            ep = ep.strip()
            if not ep:
                continue
            u = ep.split("$", 1)[1].strip() if "$" in ep else ep
            if not re.match(r"https?://", u, re.I) or is_private_or_invalid_url(u):
                continue
            if ".m3u8" in u.lower():
                m3u8s.append(u)
            else:
                other.append(u)
    return m3u8s + other[:2]


def looks_like_media_segment(data_bytes, content_type=""):
    if not data_bytes or len(data_bytes) < 4:
        return False, "empty_bytes"
    ct = (content_type or "").lower()
    if any(bad in ct for bad in ("text/html", "application/json", "text/javascript")):
        return False, "bad_ct:%s" % ct.split(";")[0]
    head_str = data_bytes[:64].lstrip().lower()
    if head_str.startswith(b"<!doctype") or head_str.startswith(b"<html") or head_str.startswith(b"{\""):
        return False, "html_or_json_body"
    # MPEG-TS sync byte 0x47 (single or 188-byte stride)
    if data_bytes[0] == 0x47 and (len(data_bytes) < 189 or data_bytes[188] == 0x47):
        return True, "ts_0x47"
    # fMP4 / MP4 box
    if len(data_bytes) >= 8 and data_bytes[4:8] in (b"ftyp", b"moof", b"styp", b"mdat"):
        return True, "fmp4_box"
    # ID3 tagged audio/AAC segment or ADTS sync
    if data_bytes[:3] == b"ID3" or (data_bytes[0] == 0xFF and (data_bytes[1] & 0xF0) == 0xF0):
        return True, "id3_adts"
    # FLV
    if data_bytes[:3] == b"FLV":
        return True, "flv"
    return False, "unknown_magic:%s" % data_bytes[:4].hex()


def verify_m3u8_stream(play_url, timeout=6):
    t0 = time.time()
    try:
        if is_private_or_invalid_url(play_url):
            return False, "private_or_invalid_url", 0
        resp = _open(play_url, timeout=timeout)
        raw = resp.read(262144)
        ct = ""
        try:
            ct = resp.headers.get("Content-Type") or ""
        except Exception:
            pass
        txt = raw.decode("utf-8-sig", "replace")
        if "#EXTM3U" not in txt:
            ok_seg, magic = looks_like_media_segment(raw, ct)
            ms = int((time.time() - t0) * 1000)
            return (True, "direct_%s" % magic, ms) if ok_seg else (False, "not_m3u8(%s)" % magic, ms)

        lines = [l.strip() for l in txt.splitlines() if l.strip() and not l.startswith("#")]
        if not lines:
            return False, "empty_m3u8", int((time.time() - t0) * 1000)

        first_ref = urllib.parse.urljoin(play_url, lines[0])
        if is_private_or_invalid_url(first_ref):
            return False, "private_nested_url", int((time.time() - t0) * 1000)

        if ".m3u8" in first_ref.split("?")[0].lower() or "#EXT-X-STREAM-INF" in txt:
            resp2 = _open(first_ref, timeout=timeout)
            txt2 = resp2.read(262144).decode("utf-8-sig", "replace")
            if "#EXTM3U" not in txt2:
                return False, "bad_sub_m3u8", int((time.time() - t0) * 1000)
            has_aes = "#EXT-X-KEY" in txt2 and "METHOD=AES-128" in txt2
            seg_lines = [l.strip() for l in txt2.splitlines() if l.strip() and not l.startswith("#")]
            if not seg_lines:
                return False, "empty_sub_m3u8", int((time.time() - t0) * 1000)
            seg_url = urllib.parse.urljoin(first_ref, seg_lines[0])
        else:
            has_aes = "#EXT-X-KEY" in txt and "METHOD=AES-128" in txt
            seg_url = first_ref

        if is_private_or_invalid_url(seg_url):
            return False, "private_seg_url", int((time.time() - t0) * 1000)

        seg_resp = _open(seg_url, timeout=timeout, extra_headers={"Range": "bytes=0-16383"})
        seg_ct = ""
        try:
            seg_ct = seg_resp.headers.get("Content-Type") or ""
        except Exception:
            pass
        seg_bytes = seg_resp.read(16384)
        ms = int((time.time() - t0) * 1000)

        if has_aes:
            if len(seg_bytes) >= 512 and not any(b in seg_ct.lower() for b in ("text/html", "application/json")):
                head_s = seg_bytes[:32].lstrip().lower()
                if not (head_s.startswith(b"<!doctype") or head_s.startswith(b"<html") or head_s.startswith(b"{\"")):
                    return True, "m3u8+aes_seg(%dB)" % len(seg_bytes), ms

        ok_seg, magic = looks_like_media_segment(seg_bytes, seg_ct)
        if ok_seg:
            return True, "m3u8+%s" % magic, ms
        if len(seg_bytes) >= 1024:
            if seg_bytes[:8] == b"\x89PNG\r\n\x1a\n":
                return True, "m3u8+png_ts_disguise", ms
            if seg_bytes[:3] == b"\xff\xd8\xff":
                return True, "m3u8+jpg_ts_disguise", ms
            if seg_bytes[:4] == b"GIF8":
                return True, "m3u8+gif_ts_disguise", ms
            if seg_bytes[:2] == b"BM" and 0x47 in seg_bytes[64:512]:
                return True, "m3u8+bmp_ts_disguise", ms
        return False, "seg_invalid(%s)" % magic, ms
    except urllib.error.HTTPError as e:
        return False, "play_HTTP%d" % e.code, int((time.time() - t0) * 1000)
    except socket.timeout:
        return False, "play_timeout", int((time.time() - t0) * 1000)
    except Exception as e:
        return False, "play_%s" % type(e).__name__, int((time.time() - t0) * 1000)


def probe_full(url, keywords):
    res = {
        "l1_ok": False,
        "l2_ok": False,
        "l3_ok": False,
        "ok": False,
        "latencyMs": 0,
        "searchHits": 0,
        "searchTried": len(keywords),
        "playDetail": "not_run",
        "score": 0,
        "detail": "n/a",
    }
    sep = "&" if "?" in url else "?"

    # L1: Catalog check (ac=list or ac=videolist)
    l1_items = []
    l1_reason = "n/a"
    for ac in ("ac=list", "ac=videolist"):
        t0 = time.time()
        try:
            body = _open("%s%s%s" % (url, sep, ac), timeout=6).read(1048576).decode("utf-8-sig", "replace").lstrip()
            ms = int((time.time() - t0) * 1000)
            j = json.loads(body)
            code = j.get("code")
            lst = j.get("list") if isinstance(j.get("list"), list) else []
            total = j.get("total") or j.get("pagecount") or 0
            if (code in (1, "1", 200) or (code is None and len(lst) > 0)) and (len(lst) > 0 or (isinstance(total, int) and total > 0)):
                for it in lst[:10]:
                    if isinstance(it, dict):
                        vn = str(it.get("vod_name") or "")
                        tn = str(it.get("type_name") or "")
                        if ADULT_KW.search(vn) or ADULT_KW.search(tn):
                            res["detail"] = "L1:ADULT_FILTERED"
                            return res
                res["l1_ok"] = True
                res["latencyMs"] = ms
                l1_items = lst
                l1_reason = "%dms" % ms
                break
            l1_reason = "code=%s_empty" % code
        except urllib.error.HTTPError as e:
            l1_reason = "HTTP%d" % e.code
            if e.code in (403, 404, 500, 502, 503, 521, 522):
                break
        except socket.gaierror:
            l1_reason = "DNS失败"
            break
        except socket.timeout:
            l1_reason = "超时"
            break
        except urllib.error.URLError:
            l1_reason = "URLError"
            break
        except Exception as e:
            l1_reason = type(e).__name__

    if not res["l1_ok"]:
        res["detail"] = "L1失败:%s" % l1_reason
        return res

    # L2: Real search check across configured keywords (require title relevance to prevent fake unfiltered responses)
    play_candidates = []
    search_errors = 0
    fake_unfiltered = 0
    adult_detected = False
    last_search_err = ""
    for kw in keywords:
        q_url = "%s%sac=videolist&wd=%s" % (url, sep, urllib.parse.quote(kw))
        try:
            body = _open(q_url, timeout=8).read(1048576).decode("utf-8-sig", "replace").lstrip()
            j = json.loads(body)
            lst_val = j.get("list")
            if (j.get("code") in (1, "1", 200) or (j.get("code") is None and isinstance(lst_val, list))) and isinstance(lst_val, list):
                lst = lst_val
                if len(lst) > 0:
                    matched_items = []
                    for it in lst:
                        if not isinstance(it, dict):
                            continue
                        vname = str(it.get("vod_name") or "")
                        tname = str(it.get("type_name") or "")
                        if ADULT_KW.search(vname) or ADULT_KW.search(tname):
                            adult_detected = True
                        if kw in vname:
                            matched_items.append(it)
                    if matched_items:
                        res["searchHits"] += 1
                        for it in matched_items[:3]:
                            if it.get("vod_play_url"):
                                play_candidates.extend(extract_m3u8_candidates(it.get("vod_play_url")))
                    else:
                        fake_unfiltered += 1
                        last_search_err = "fake_unfiltered_search"
            else:
                search_errors += 1
                last_search_err = "code=%s" % j.get("code")
        except urllib.error.HTTPError as e:
            search_errors += 1
            last_search_err = "search_HTTP%d" % e.code
        except json.JSONDecodeError:
            search_errors += 1
            last_search_err = "search_non_json"
        except Exception as e:
            search_errors += 1
            last_search_err = "search_%s" % type(e).__name__

    if adult_detected:
        res["l2_ok"] = False
        res["playDetail"] = "adult_content_filtered"
        res["detail"] = "L1:%dms L2:ADULT_FILTERED" % res["latencyMs"]
        return res

    if res["searchHits"] > 0:
        res["l2_ok"] = True
    else:
        res["playDetail"] = last_search_err or "search_0_hits"

    # If search hit items lacked vod_play_url (came from ac=list style), fetch detail by vod_id
    if res["l2_ok"] and not play_candidates and l1_items:
        vid = l1_items[0].get("vod_id") if isinstance(l1_items[0], dict) else None
        if vid:
            try:
                body = _open("%s%sac=videolist&ids=%s" % (url, sep, vid), timeout=8).read(1048576).decode("utf-8-sig", "replace").lstrip()
                j = json.loads(body)
                for it in (j.get("list") or [])[:2]:
                    if isinstance(it, dict) and it.get("vod_play_url"):
                        play_candidates.extend(extract_m3u8_candidates(it.get("vod_play_url")))
            except Exception:
                pass

    # L3: Stream & Segment verification (try up to 2 candidate play URLs)
    if play_candidates:
        for pu in play_candidates[:2]:
            ok_s, p_det, p_ms = verify_m3u8_stream(pu, timeout=6)
            res["playDetail"] = p_det
            if ok_s:
                res["l3_ok"] = True
                break
    elif res["playDetail"] == "not_run":
        res["playDetail"] = "no_play_url"

    # Compute quality score (0..100)
    score = 25 if res["l1_ok"] else 0
    if res["searchTried"] > 0:
        score += int(round(35.0 * (res["searchHits"] / float(res["searchTried"]))))
    elif res["l2_ok"]:
        score += 15
    if res["l3_ok"]:
        score += 25
    lat = res["latencyMs"] or 3000
    if lat <= 500:
        score += 15
    elif lat <= 1200:
        score += 10
    elif lat <= 2500:
        score += 5
    res["score"] = min(100, score)

    # Pass criteria: L1 + L2 + L3 (or L1 + L2 with valid M3U8 play URLs when CDN blocks overseas segment fetch)
    res["ok"] = bool(res["l1_ok"] and res["l2_ok"] and (res["l3_ok"] or (res["searchHits"] >= 1 and len(play_candidates) > 0 and res["playDetail"].startswith(("play_HTTP", "play_timeout", "play_URLError")))))
    res["detail"] = "L1:%dms L2:%d/%d L3:%s S:%d" % (
        res["latencyMs"],
        res["searchHits"],
        res["searchTried"],
        "OK(%s)" % res["playDetail"] if res["l3_ok"] else "WARN(%s)" % res["playDetail"],
        res["score"],
    )
    return res


def write_report(now_iso, pool, active_sources, newly_added, grace_kept, newly_revoked, discovery_stats, keywords):
    os.makedirs(os.path.dirname(REPORT_PATH), exist_ok=True)
    l1_cnt = sum(1 for s in pool if s.get("l1Ok"))
    l2_cnt = sum(1 for s in pool if s.get("l2Ok"))
    l3_cnt = sum(1 for s in pool if s.get("playOk"))
    lines = [
        "# LibreTV 点播源猎手（仿 lx-hunter v2.1）检测报告",
        "",
        "- **生成时间 (UTC)**：`%s`" % now_iso,
        "- **候选池总数**：`%d`（L1 目录通过 `%d` / L2 真实搜索通过 `%d` / L3 播放流通过 `%d`）" % (len(pool), l1_cnt, l2_cnt, l3_cnt),
        "- **本次输出有效订阅源**：`%d` 个（按质量分降序，上限 100）" % len(active_sources),
        "- **搜索测试词**：`%s`" % "、".join(keywords),
        "- **上游发现统计**：Feeds 成功 `%d/%d`（提取 `%d` 条，哈希去重跳过 `%d`）；GitHub 仓库扫描 `%d` 个（状态 `%s`，抓取文件 `%d` 个，提取 `%d` 条）"
        % (
            discovery_stats["feeds"]["feeds_ok"],
            discovery_stats["feeds"]["feeds_total"],
            discovery_stats["feeds"]["extracted"],
            discovery_stats["feeds"]["dup_hash_skipped"],
            discovery_stats["repos"]["repos_queried"],
            discovery_stats["repos"]["status"],
            discovery_stats["repos"]["files_fetched"],
            discovery_stats["repos"]["extracted"],
        ),
        "",
        "## 1. 状态变动摘要（连续 3 轮失败宽限机制）",
        "",
        "- **新增入库**：`%d` 个（%s）" % (len(newly_added), "、".join(newly_added) if newly_added else "无"),
        "- **宽限保留（单次抖动未满 3 轮）**：`%d` 个（%s）" % (len(grace_kept), "、".join(grace_kept) if grace_kept else "无"),
        "- **连续失败满 3 轮自动撤回**：`%d` 个（%s）" % (len(newly_revoked), "、".join(newly_revoked) if newly_revoked else "无"),
        "",
        "## 2. 当前订阅有效源列表（按质量分排序）",
        "",
        "| 排名 | 名称 | 质量分 | L1延迟 | L2搜索命中 | L3流校验 | 连续失败 | 接口地址 |",
        "|---:|---|---:|---:|---:|---|---:|---|",
    ]
    for idx, s in enumerate(active_sources, 1):
        lines.append(
            "| %d | %s | %d | %dms | %s | %s | %d | `%s` |"
            % (
                idx,
                s.get("name", ""),
                s.get("score", 0),
                s.get("latencyMs", 0),
                s.get("searchHit", "0/0"),
                s.get("playDetail", ""),
                s.get("failStreak", 0),
                s.get("url", ""),
            )
        )

    lines.extend([
        "",
        "## 3. 未入选 / 失效候选源诊断明细（Top 80）",
        "",
        "| 名称 | 状态 | 质量分 | L1 | L2搜索 | L3流校验 | 连续失败 | 接口地址 |",
        "|---|---|---:|---|---|---|---|---|",
    ])
    active_urls = {s["url"] for s in active_sources}
    inactive_list = [s for s in pool if s["url"] not in active_urls]
    inactive_list.sort(key=lambda x: (-int(x.get("score") or 0), x.get("url") or ""))
    for s in inactive_list[:80]:
        lines.append(
            "| %s | %s | %d | %s | %s | %s | %d | `%s` |"
            % (
                s.get("name", ""),
                "已撤回" if s.get("failStreak", 0) >= 3 else "未达标",
                s.get("score", 0),
                "OK(%dms)" % s.get("latencyMs", 0) if s.get("l1Ok") else "FAIL",
                s.get("searchHit", "0/0"),
                s.get("playDetail", ""),
                s.get("failStreak", 0),
                s.get("url", ""),
            )
        )
    open(REPORT_PATH, "w", encoding="utf-8").write("\n".join(lines) + "\n")


def parse_iso_ts(s):
    if not s or not isinstance(s, str):
        return 0.0
    try:
        return datetime.fromisoformat(s.replace("Z", "+00:00")).timestamp()
    except Exception:
        return 0.0


def main():
    cfg = load_config()
    now_dt = datetime.now(timezone.utc)
    now_iso = now_dt.isoformat()
    now_ts = now_dt.timestamp()
    keywords = cfg["search_keywords"]
    limits = cfg["limits"]
    max_fail_streak = int(limits.get("fail_streak_revoke") or 3)
    retention_sec = float(limits.get("candidate_retention_days") or 7) * 86400.0
    max_output = int(limits.get("max_sources_output") or 100)

    prev_active_urls = set()
    preserved_live_sources = []
    if os.path.exists(OUT):
        try:
            prev_out = json.load(open(OUT, encoding="utf-8"))
            if isinstance(prev_out, dict):
                for s in prev_out.get("sources") or []:
                    if isinstance(s, dict) and s.get("url"):
                        prev_active_urls.add(normalize(s["url"]))
                if isinstance(prev_out.get("liveSources"), list):
                    preserved_live_sources = prev_out["liveSources"]
        except Exception:
            pass

    cand_list = []
    if os.path.exists(CAND):
        try:
            raw_cand = json.load(open(CAND, encoding="utf-8"))
            if isinstance(raw_cand, dict):
                cand_list = raw_cand.get("sources") or []
            elif isinstance(raw_cand, list):
                cand_list = raw_cand
        except Exception:
            cand_list = []

    harvested, discovery_stats = harvest(cfg)
    seed_urls = {normalize(u) for _, u in SEED}
    seed_items = [{"name": clean_name(n, u), "url": normalize(u), "origin": "seed"} for n, u in SEED]

    by_url = {}
    for item in cand_list:
        if not isinstance(item, dict):
            continue
        u = normalize(item.get("url"))
        if not u or is_private_or_invalid_url(u) or is_adult_source(item.get("name"), u):
            continue
        by_url[u] = dict(item)
        by_url[u]["url"] = u
        by_url[u]["name"] = clean_name(item.get("name"), u)

    for item in seed_items + harvested:
        u = normalize((item or {}).get("url"))
        n = clean_name((item or {}).get("name"), u)
        if not u or is_private_or_invalid_url(u) or is_adult_source(n, u):
            continue
        if u not in by_url:
            by_url[u] = {
                "name": n,
                "url": u,
                "firstSeen": now_iso,
                "lastOk": None,
                "failStreak": 0,
                "inSubscription": u in prev_active_urls,
            }
        else:
            if not by_url[u].get("firstSeen"):
                by_url[u]["firstSeen"] = now_iso
            if u in prev_active_urls:
                by_url[u]["inSubscription"] = True
            # Prefer human-readable Chinese/short name over bare hostname
            cur_name = by_url[u].get("name") or ""
            if ("." in cur_name or cur_name == u) and "." not in n:
                by_url[u]["name"] = n

    pool = list(by_url.values())
    print(
        "pool=%d (seed %d + persisted %d + harvested %d)"
        % (len(pool), len(seed_items), len(cand_list), len(harvested))
    )

    with ThreadPoolExecutor(max_workers=32) as ex:
        probe_results = list(ex.map(lambda s: (s, probe_full(s["url"], keywords)), pool))

    updated_pool = []
    active_candidates = []
    newly_added = []
    grace_kept = []
    newly_revoked = []

    for s, pr in probe_results:
        u = s["url"]
        was_in_sub = bool(s.get("inSubscription") or (u in prev_active_urls))
        prev_streak = int(s.get("failStreak") or 0)

        s["lastCheck"] = now_iso
        s["l1Ok"] = pr["l1_ok"]
        s["l2Ok"] = pr["l2_ok"]
        s["playOk"] = pr["l3_ok"]
        s["playDetail"] = pr["playDetail"]
        s["latencyMs"] = pr["latencyMs"]
        s["searchHit"] = "%d/%d" % (pr["searchHits"], pr["searchTried"])
        s["score"] = pr["score"]

        if pr["ok"]:
            s["failStreak"] = 0
            s["lastOk"] = now_iso
            s["inSubscription"] = True
            active_candidates.append(s)
            if not was_in_sub:
                newly_added.append(s["name"])
            status_tag = "OK   "
        else:
            new_streak = prev_streak + 1
            s["failStreak"] = new_streak
            if was_in_sub and new_streak < max_fail_streak and pr["playDetail"] != "adult_content_filtered":
                s["inSubscription"] = True
                s["score"] = max(10, pr["score"])
                active_candidates.append(s)
                grace_kept.append("%s(streak=%d)" % (s["name"], new_streak))
                status_tag = "GRACE"
            else:
                if was_in_sub and new_streak >= max_fail_streak:
                    newly_revoked.append(s["name"])
                s["inSubscription"] = False
                status_tag = "DEAD "

        if status_tag in ("OK   ", "GRACE") or pr["l1_ok"]:
            print(
                "%s %-42s [streak=%d] %-18s %s"
                % (status_tag, pr["detail"][:42], s["failStreak"], s["name"][:18], u)
            )

        ref_ts = parse_iso_ts(s.get("lastOk")) or parse_iso_ts(s.get("firstSeen")) or now_ts
        if u in seed_urls or s.get("inSubscription") or (now_ts - ref_ts) <= retention_sec:
            updated_pool.append(s)

    active_candidates.sort(
        key=lambda x: (
            0 if x.get("failStreak", 0) == 0 else 1,
            -int(x.get("score") or 0),
            int(x.get("latencyMs") or 9999),
            x.get("url") or "",
        )
    )
    active_candidates = active_candidates[:max_output]

    # Deduplicate display names for clean UI rendering
    seen_names = {}
    valid_out = []
    for s in active_candidates:
        base_n = s["name"]
        cnt = seen_names.get(base_n, 0) + 1
        seen_names[base_n] = cnt
        disp_n = base_n if cnt == 1 else "%s(%d)" % (base_n, cnt)
        valid_out.append({"name": disp_n, "url": s["url"]})

    out = {
        "name": "LibreTV-优质点播源聚合",
        "version": 2,
        "generated_at": now_iso,
        "sources": valid_out,
        "liveSources": preserved_live_sources,
    }
    json.dump(out, open(OUT, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    json.dump(
        {"updated_at": now_iso, "sources": updated_pool},
        open(CAND, "w", encoding="utf-8"),
        ensure_ascii=False,
        indent=2,
    )
    write_report(
        now_iso,
        updated_pool,
        active_candidates,
        newly_added,
        grace_kept,
        newly_revoked,
        discovery_stats,
        keywords,
    )
    print(
        "SUMMARY: active=%d (grace=%d, added=%d, revoked=%d) / pool=%d -> %s"
        % (
            len(valid_out),
            len(grace_kept),
            len(newly_added),
            len(newly_revoked),
            len(updated_pool),
            OUT,
        )
    )


if __name__ == "__main__":
    main()
