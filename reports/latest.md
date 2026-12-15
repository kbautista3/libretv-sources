# LibreTV 点播源猎手（仿 lx-hunter v2.1）检测报告

- **生成时间 (UTC)**：`2026-12-15T16:09:35.187020+00:00`
- **候选池总数**：`379`（L1 目录通过 `101` / L2 真实搜索通过 `70` / L3 播放流通过 `55`）
- **本次输出有效订阅源**：`67` 个（按质量分降序，上限 100）
- **搜索测试词**：`我的有罪之人、向往的冒险、凡人`
- **上游发现统计**：Feeds 成功 `32/32`（提取 `1207` 条，哈希去重跳过 `0`）；GitHub 仓库扫描 `12` 个（状态 `ok`，抓取文件 `65` 个，提取 `427` 条）

## 1. 状态变动摘要（连续 3 轮失败宽限机制）

- **新增入库**：`18` 个（火狐采集、虎牙资源站、豪华资源、豪华采集、速播采集、速播资源站、新浪资源、光速资源、虎牙采集、速播资源、虎牙资源、虎牙资源、光速资源、TV-新浪资源、ext、ext、ext、ext）
- **宽限保留（单次抖动未满 3 轮）**：`1` 个（iqiyi资源(streak=1)）
- **连续失败满 3 轮自动撤回**：`0` 个（无）

## 2. 当前订阅有效源列表（按质量分排序）

| 排名 | 名称 | 质量分 | L1延迟 | L2搜索命中 | L3流校验 | 连续失败 | 接口地址 |
|---:|---|---:|---:|---:|---|---:|---|
| 1 | iKun资源 | 100 | 297ms | 3/3 | m3u8+ts_0x47 | 0 | `https://ikunzyapi.com/api.php/provide/vod` |
| 2 | 360资源站 | 100 | 323ms | 3/3 | m3u8+aes_seg(16384B) | 0 | `https://360zyzz.com/api.php/provide/vod` |
| 3 | IK | 95 | 610ms | 3/3 | m3u8+ts_0x47 | 0 | `https://ikunzyapi.com/api.php/provide/vod/from/ikm3u8` |
| 4 | 爱坤影视 | 95 | 675ms | 3/3 | m3u8+ts_0x47 | 0 | `https://ikunzyapi.com/api.php/provide/vod/from/ikm3u8/at/json` |
| 5 | 如意资源 | 95 | 702ms | 3/3 | m3u8+ts_0x47 | 0 | `http://cj.rycjapi.com/api.php/provide/vod` |
| 6 | 魔都资源 | 95 | 702ms | 3/3 | m3u8+ts_0x47 | 0 | `https://www.mdzyapi.com/api.php/provide/vod` |
| 7 | 360采集 | 95 | 923ms | 3/3 | m3u8+aes_seg(16384B) | 0 | `https://360zy.com/api.php/provide/vod` |
| 8 | 魔都影视 | 95 | 959ms | 3/3 | m3u8+ts_0x47 | 0 | `https://www.moduzy.com/api.php/provide/vod` |
| 9 | 爱奇艺资源 | 95 | 1097ms | 3/3 | m3u8+jpg_ts_disguise | 0 | `https://iqiyizyapi.com/api.php/provide/vod` |
| 10 | 魔都动漫 | 95 | 1100ms | 3/3 | m3u8+ts_0x47 | 0 | `https://caiji.moduapi.cc/api.php/provide/vod` |
| 11 | 如意资源 | 90 | 1554ms | 3/3 | m3u8+ts_0x47 | 0 | `https://cj.rycjapi.com/api.php/provide/vod` |
| 12 | 虎牙资源 | 88 | 178ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://www.huyaapi.com/api.php/provide/vod` |
| 13 | TV-新浪资源 | 88 | 208ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `http://api.xinlangapi.com/xinlangapi.php/provide/vod` |
| 14 | 金鹰HTTP | 88 | 228ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `http://jinyingzy.com/provide/vod` |
| 15 | 新浪资源 | 88 | 264ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://api.xinlangapi.com/xinlangapi.php/provide/vod` |
| 16 | 红牛资源3 | 88 | 271ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://www.hongniuzy3.com/api.php/provide/vod` |
| 17 | 非凡资源HTTPS | 88 | 273ms | 2/3 | m3u8+ts_0x47 | 0 | `https://ffzy5.tv/api.php/provide/vod` |
| 18 | 光速资源 | 88 | 288ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://api.guangsuapi.com/api.php/provide/vod` |
| 19 | ext | 88 | 304ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://www.hongniuzy2.com/api.php/provide/vod/from/hnm3u8` |
| 20 | 无广非凡线 | 88 | 307ms | 2/3 | m3u8+ts_0x47 | 0 | `https://yonghu.ffzyapi8.com/api.php/provide/vod/from/ffm3u8/at/json` |
| 21 | 百度采集 | 88 | 323ms | 2/3 | m3u8+jpg_ts_disguise | 0 | `https://api.apibdzy.com/api.php/provide/vod` |
| 22 | ext | 88 | 366ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://hhzyapi.com/api.php/provide/vod/from/hhm3u8` |
| 23 | 火狐采集 | 88 | 395ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://hhzyapi.com/api.php/provide/vod` |
| 24 | 金鹰M3U8 | 88 | 411ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `http://jyzyapi.com/provide/vod/from/jinyingm3u8` |
| 25 | 金鹰资源3 | 83 | 522ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://jyzyapi.com/provide/vod/from/jinyingm3u8/at/json` |
| 26 | 金鹰资源 | 83 | 538ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://jyzyapi.com/api.php/provide/vod` |
| 27 | ext | 83 | 583ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://api.guangsuapi.com/api.php/provide/vod/from/gsm3u8` |
| 28 | 红牛采集 | 83 | 590ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://www.hongniuzy2.com/api.php/provide/vod` |
| 29 | 虎牙资源 | 83 | 595ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://www.huyaapi.com/api.php/provide/vod/at/json` |
| 30 | 樱花资源 | 83 | 605ms | 2/3 | m3u8+ts_0x47 | 0 | `https://yhzy.cc/api.php/provide/vod` |
| 31 | 非凡二月红 | 83 | 611ms | 2/3 | m3u8+ts_0x47 | 0 | `http://ffzy5.tv/api.php/provide/vod` |
| 32 | 非凡采集 | 83 | 612ms | 2/3 | m3u8+ts_0x47 | 0 | `http://ffzy.tv/api.php/provide/vod` |
| 33 | 金鹰影视 | 83 | 626ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://jyzyapi.com/provide/vod` |
| 34 | 非凡资源 | 83 | 633ms | 2/3 | m3u8+ts_0x47 | 0 | `http://ffzy1.tv/api.php/provide/vod` |
| 35 | ext | 83 | 646ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://api.xinlangapi.com/xinlangapi.php/provide/vod/from/xlm3u8` |
| 36 | 猫眼资源com | 83 | 655ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://maoyanzy.com/api.php/provide/vod` |
| 37 | 豪华采集 | 83 | 691ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://hhzyapi.com/api.php/provide/vod/from/hhm3u8/at/json` |
| 38 | 红牛M3U8 | 83 | 697ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `http://hongniuzy2.com/api.php/provide/vod/from/hnm3u8` |
| 39 | 非凡影视 | 83 | 710ms | 2/3 | m3u8+ts_0x47 | 0 | `https://cj.ffzyapi.com/api.php/provide/vod` |
| 40 | 虎牙采集 | 83 | 718ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://www.huyaapi.com/api.php/provide/vod/from/hym3u8` |
| 41 | 猫眼资源top | 83 | 739ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://api.maoyanapi.top/api.php/provide/vod` |
| 42 | 豪华资源 | 83 | 787ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://haohuazy.com/api.php/provide/vod` |
| 43 | ext | 83 | 845ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://subocaiji.com/api.php/provide/vod/from/subm3u8` |
| 44 | 红牛资源站 | 83 | 856ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `http://hongniuzy2.com/api.php/provide/vod` |
| 45 | 金鹰点播 | 83 | 970ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://jinyingzy.com/api.php/provide/vod` |
| 46 | 虎牙资源站 | 83 | 975ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://huyazy.net/api.php/provide/vod` |
| 47 | 非凡资源 | 83 | 1074ms | 2/3 | m3u8+ts_0x47 | 0 | `http://cj.ffzyapi.com/api.php/provide/vod` |
| 48 | 速播资源 | 83 | 1103ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://subocaiji.com/api.php/provide/vod` |
| 49 | 非凡API | 83 | 1136ms | 2/3 | m3u8+ts_0x47 | 0 | `https://api.ffzyapi.com/api.php/provide/vod` |
| 50 | 速播资源站 | 78 | 1256ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://www.suboziyuan.net/api.php/provide/vod` |
| 51 | 速播采集 | 78 | 1558ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://subocj.com/api.php/provide/vod` |
| 52 | 光速资源 | 78 | 1811ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `http://api.guangsuapi.com/api.php/provide/vod/from/gsm3u8` |
| 53 | 淘片资源mc10 | 77 | 400ms | 1/3 | m3u8+ts_0x47 | 0 | `https://taopianapi.com/cjapi/mc10/vod/json.html` |
| 54 | 电影天堂 | 75 | 341ms | 3/3 | play_HTTP403 | 0 | `http://caiji.dyttzyapi.com/api.php/provide/vod` |
| 55 | 淘片资源mc | 72 | 598ms | 1/3 | m3u8+ts_0x47 | 0 | `https://taopianapi.com/cjapi/mc/vod/json.html` |
| 56 | 大众资源 | 72 | 828ms | 1/3 | m3u8+aes_seg(16384B) | 0 | `https://cdn.dzzyapi.com/api.php/provide/vod` |
| 57 | 天堂资源 | 70 | 573ms | 3/3 | play_HTTP403 | 0 | `https://api.dyttcj.com/api.php/provide/vod` |
| 58 | 艾旦影视 | 70 | 657ms | 3/3 | play_HTTP403 | 0 | `http://lovedan.net/api.php/provide/vod` |
| 59 | 优质资源 | 70 | 682ms | 3/3 | play_HTTP403 | 0 | `https://api.yzzy-api.com/inc/apijson.php` |
| 60 | 优质资源 | 70 | 685ms | 3/3 | play_HTTP403 | 0 | `https://api.yyzy-tv.vip/inc/apijson.php` |
| 61 | 高清2K | 70 | 726ms | 3/3 | play_HTTP403 | 0 | `https://api.1080zyku.com/inc/apijson.php` |
| 62 | 麒麟资源 | 70 | 1117ms | 3/3 | play_HTTP404 | 0 | `https://www.qlys.cc/api.php/provide/vod` |
| 63 | 艾旦影视 | 65 | 1660ms | 3/3 | play_HTTP403 | 0 | `https://lovedan.net/api.php/provide/vod` |
| 64 | 巨量资源 | 65 | 1736ms | 3/3 | play_HTTP403 | 0 | `https://api.juliang.live/api/provide/vod` |
| 65 | U酷影视 | 58 | 594ms | 2/3 | play_HTTP403 | 0 | `https://api.ukuapi88.com/api.php/provide/vod` |
| 66 | U酷资源 | 53 | 1435ms | 2/3 | play_HTTP403 | 0 | `https://api.ukuapi.com/api.php/provide/vod` |
| 67 | iqiyi资源 | 65 | 1264ms | 3/3 | seg_invalid(unknown_magic:1f8b0800) | 1 | `https://www.iqiyizyapi.com/api.php/provide/vod` |

## 3. 未入选 / 失效候选源诊断明细（Top 80）

| 名称 | 状态 | 质量分 | L1 | L2搜索 | L3流校验 | 连续失败 | 接口地址 |
|---|---|---:|---|---|---|---|---|
| 极速采集 | 已撤回 | 63 | OK(267ms) | 2/3 | play_RemoteDisconnected | 7 | `https://jszyapi.com/api.php/provide/vod` |
| ext | 已撤回 | 63 | OK(258ms) | 2/3 | play_RemoteDisconnected | 7 | `https://jszyapi.com/api.php/provide/vod/from/jsm3u8` |
| 金鹰云播 | 已撤回 | 63 | OK(144ms) | 2/3 | not_m3u8(bad_ct:text/html) | 6 | `https://jyzyapi.com/provide/vod/from/jinyingyun/at/json` |
| sdzyapi.com | 已撤回 | 40 | OK(488ms) | 0/3 | search_non_json | 7 | `http://sdzyapi.com/api.php/provide/vod` |
| 最大资源站 | 已撤回 | 40 | OK(237ms) | 0/3 | fake_unfiltered_search | 7 | `http://zuidazy.me/api.php/provide/vod` |
| 快车资源 | 已撤回 | 40 | OK(300ms) | 0/3 | search_non_json | 16 | `https://caiji.kuaichezy.org/api.php/provide/vod` |
| 闪电资源 | 已撤回 | 40 | OK(320ms) | 0/3 | search_non_json | 7 | `https://sdzyapi.com/api.php/provide/vod` |
| 索尼采集 | 已撤回 | 40 | OK(331ms) | 0/3 | search_non_json | 17 | `https://suoniapi.com/api.php/provide/vod` |
| 最大点播 | 已撤回 | 40 | OK(283ms) | 0/3 | fake_unfiltered_search | 7 | `https://zuidazy.me/api.php/provide/vod` |
| 建安资源站 | 已撤回 | 35 | OK(593ms) | 0/3 | fake_unfiltered_search | 7 | `http://154.219.117.232:9981/jacloudapi.php/provide/vod` |
| 1080资源库 | 已撤回 | 35 | OK(525ms) | 0/3 | fake_unfiltered_search | 7 | `https://api.1080zyku.com/inc/api_mac10.php` |
| 牛牛资源 | 已撤回 | 35 | OK(628ms) | 0/3 | search_non_json | 16 | `https://api.niuniuzy.me/api.php/provide/vod` |
| OK资源 | 已撤回 | 35 | OK(1028ms) | 0/3 | search_non_json | 7 | `https://api.okzyw.net/api.php/provide/vod` |
| 无水印资源网采集接口 | 已撤回 | 35 | OK(818ms) | 0/3 | search_non_json | 7 | `https://api.wsyzy.net/api.php/provide/vod` |
| wujinapi无尽 | 已撤回 | 35 | OK(768ms) | 0/3 | fake_unfiltered_search | 5 | `https://api.wujinapi.cc/api.php/provide/vod` |
| 无尽影视 | 已撤回 | 35 | OK(818ms) | 0/3 | fake_unfiltered_search | 5 | `https://api.wujinapi.com/api.php/provide/vod` |
| 无尽资源me | 已撤回 | 35 | OK(610ms) | 0/3 | fake_unfiltered_search | 4 | `https://api.wujinapi.me/api.php/provide/vod` |
| 无尽资源3 | 已撤回 | 35 | OK(738ms) | 0/3 | fake_unfiltered_search | 5 | `https://api.wujinapi.net/api.php/provide/vod` |
| 最大资源 | 已撤回 | 35 | OK(815ms) | 0/3 | fake_unfiltered_search | 7 | `https://api.zuidapi.com/api.php/provide/vod` |
| 鸭鸭资源 | 已撤回 | 35 | OK(779ms) | 0/3 | search_non_json | 7 | `https://cj.yayazy.net/api.php/provide/vod` |
| 樱花动漫 | 已撤回 | 35 | OK(526ms) | 0/3 | search_HTTP403 | 16 | `https://m3u8.apiyhzy.com/api.php/provide/vod` |
| 索尼资源 | 已撤回 | 35 | OK(998ms) | 0/3 | search_non_json | 7 | `https://suoniapi.com/api.php/provide/vod/from/snm3u8` |
| 索尼采集站 | 已撤回 | 35 | OK(705ms) | 0/3 | search_non_json | 7 | `https://suonizy.net/api.php/provide/vod` |
| 天涯影视 | 已撤回 | 35 | OK(571ms) | 0/3 | search_non_json | 7 | `https://tyyszy.com/api.php/provide/vod` |
| 天涯影视 | 已撤回 | 35 | OK(603ms) | 0/3 | search_non_json | 7 | `https://tyyszyapi.com/api.php/provide/vod` |
| 闪电资源 | 已撤回 | 30 | OK(1344ms) | 0/3 | search_non_json | 16 | `https://xsd.sdzyapi.com/api.php/provide/vod` |
| 0hzy.cn | 已撤回 | 0 | FAIL | 0/3 | not_run | 7 | `http://0hzy.cn:9990/api.php/provide/vod` |
| 119.29.1.173 | 已撤回 | 0 | FAIL | 0/3 | not_run | 7 | `http://119.29.1.173/api.php/provide/vod` |
| 125.62.68.228 | 已撤回 | 0 | FAIL | 0/3 | not_run | 7 | `http://125.62.68.228/inc/api.php` |
| 175.178.7.35 | 已撤回 | 0 | FAIL | 0/3 | not_run | 7 | `http://175.178.7.35:2020/api.php/provide/vod` |
| 204240.top | 已撤回 | 0 | FAIL | 0/3 | not_run | 7 | `http://204240.top:8899/api.php/provide/vod` |
| 2345.tgzy.cc | 已撤回 | 0 | FAIL | 0/3 | not_run | 7 | `http://2345.tgzy.cc/api.php/provide/vod` |
| 360.tgzy.cc | 已撤回 | 0 | FAIL | 0/3 | not_run | 7 | `http://360.tgzy.cc/api.php/provide/vod` |
| 小蜻蜓 | 已撤回 | 0 | FAIL | 0/3 | not_run | 7 | `http://3ketv.com/api.php/provide/vod` |
| 43.135.75.180 | 已撤回 | 0 | FAIL | 0/3 | not_run | 7 | `http://43.135.75.180:9999/api.php/provide/vod` |
| 45.125.46.41 | 已撤回 | 0 | FAIL | 0/3 | not_run | 7 | `http://45.125.46.41:4433/api.php/provide/vod` |
| 47.102.85.40 | 已撤回 | 0 | FAIL | 0/3 | not_run | 7 | `http://47.102.85.40/api.php/provide/vod` |
| 49.235.107.145 | 已撤回 | 0 | FAIL | 0/3 | not_run | 7 | `http://49.235.107.145:81/api.php/provide/vod` |
| 4kdog.tk | 已撤回 | 0 | FAIL | 0/3 | not_run | 7 | `http://4kdog.tk/api.php/provide/vod` |
| 82.156.186.35 | 已撤回 | 0 | FAIL | 0/3 | not_run | 7 | `http://82.156.186.35:5678/api.php/provide/vod` |
| 99zy.pw | 已撤回 | 0 | FAIL | 0/3 | not_run | 7 | `http://99zy.pw/api.php/provide/vod` |
| aliys.cn | 已撤回 | 0 | FAIL | 0/3 | not_run | 7 | `http://aliys.cn:90/api.php/provide/vod` |
| anltv.cn | 已撤回 | 0 | FAIL | 0/3 | not_run | 7 | `http://anltv.cn/api.php/provide/vod` |
| api.11bat.com | 已撤回 | 0 | FAIL | 0/3 | not_run | 7 | `http://api.11bat.com/api.php/provide/vod` |
| 独播库 | 已撤回 | 0 | FAIL | 0/3 | not_run | 7 | `http://api.dbyunzy.com/api.php/provide/vod` |
| api.iixxzyapi.com | 已撤回 | 0 | FAIL | 0/3 | not_run | 7 | `http://api.iixxzyapi.com/inc/api.php` |
| 酷播资源 | 已撤回 | 0 | FAIL | 0/3 | not_run | 7 | `http://api.kbzyapi.com/inc/api.php` |
| 乐多资源网 | 已撤回 | 0 | FAIL | 0/3 | not_run | 7 | `http://api.leduozy.com/inc/api.php` |
| 麻雀资源 | 已撤回 | 0 | FAIL | 0/3 | not_run | 7 | `http://api.maquezy.com/inc/api.php` |
| api.nguonphim.tv | 已撤回 | 0 | FAIL | 0/3 | not_run | 7 | `http://api.nguonphim.tv/api.php/provide/vod` |
| 最新资源 | 已撤回 | 0 | FAIL | 0/3 | not_run | 7 | `http://api.zuixinapi.com/inc/api.php` |
| app.7en7.com | 已撤回 | 0 | FAIL | 0/3 | not_run | 7 | `http://app.7en7.com/api.php/provide/vod` |
| 畅视影视 | 已撤回 | 0 | FAIL | 0/3 | not_run | 7 | `http://app.reboju.net/api.php/provide/vod` |
| appimg.ssxmall.cn | 已撤回 | 0 | FAIL | 0/3 | not_run | 7 | `http://appimg.ssxmall.cn/api.php/provide/vod` |
| 小胡资源 | 已撤回 | 0 | FAIL | 0/3 | not_run | 17 | `http://c.xiaohu.icu/api.php/provide/vod` |
| 小胡资源 | 已撤回 | 0 | FAIL | 0/3 | not_run | 7 | `http://c.小胡.icu/api.php/provide/vod` |
| caiji.kuyun98.com | 已撤回 | 0 | FAIL | 0/3 | not_run | 7 | `http://caiji.kuyun98.com/inc/apidown.php` |
| 秒播资源 | 已撤回 | 0 | FAIL | 0/3 | not_run | 7 | `http://caiji.mb77.vip/inc/api.php` |
| caiji.nxflv.com | 已撤回 | 0 | FAIL | 0/3 | not_run | 7 | `http://caiji.nxflv.com/api.php/provide/vod` |
| 209 资源 | 已撤回 | 0 | FAIL | 0/3 | not_run | 7 | `http://cj.1156zy.com/inc/api.php` |
| 33uu资源 | 已撤回 | 0 | FAIL | 0/3 | not_run | 7 | `http://cj.1156zy.net/inc/api.php` |
| 123 资源 | 已撤回 | 0 | FAIL | 0/3 | not_run | 7 | `http://cj.123ku2.com:12315/inc/api.php` |
| 1186资源 | 已撤回 | 0 | FAIL | 0/3 | not_run | 7 | `http://cj.1886zy.co/inc/api.php` |
| 八戒资源 | 已撤回 | 0 | FAIL | 0/3 | not_run | 7 | `http://cj.bajiecaiji.com/inc/api.php` |
| cj.bajiecaiji.com | 已撤回 | 0 | FAIL | 0/3 | not_run | 7 | `http://cj.bajiecaiji.com/inc/apijson_vod.php` |
| cj.baozi66.top | 已撤回 | 0 | FAIL | 0/3 | not_run | 7 | `http://cj.baozi66.top:66/api.php/provide/vod` |
| cj.leduocaiji.com | 已撤回 | 0 | FAIL | 0/3 | not_run | 7 | `http://cj.leduocaiji.com/inc/api.php` |
| 量子资源 | 未达标 | 0 | OK(1132ms) | 3/3 | adult_content_filtered | 1 | `http://cj.lziapi.com/api.php/provide/vod` |
| 量子資源 | 未达标 | 0 | OK(871ms) | 3/3 | adult_content_filtered | 1 | `http://cj.lziapi.com/api.php/provide/vod/from/lzm3u8` |
| OK 资源 | 已撤回 | 0 | FAIL | 0/3 | not_run | 7 | `http://cj.okzy.tv/inc/api.php` |
| cj.okzy.tv | 已撤回 | 0 | FAIL | 0/3 | not_run | 7 | `http://cj.okzy.tv/inc/apidown.php` |
| 新浪资源 | 已撤回 | 0 | FAIL | 0/3 | not_run | 7 | `http://cj.xinlangzy.com/api.php/provide/vod` |
| 永久资源 | 已撤回 | 0 | FAIL | 0/3 | not_run | 7 | `http://cj.yongjiuzyw.com/inc/api.php` |
| 狼少年 | 已撤回 | 0 | FAIL | 0/3 | not_run | 7 | `http://cjmygzy.com/inc/api.php` |
| eh.tvzy.cc | 已撤回 | 0 | FAIL | 0/3 | not_run | 7 | `http://eh.tvzy.cc/api.php/provide/vod` |
| 极速官采 | 已撤回 | 0 | FAIL | 0/3 | not_run | 7 | `http://gc.zhuijuba.vip/api.php/provide/vod` |
| hszy.vip | 已撤回 | 0 | FAIL | 0/3 | not_run | 7 | `http://hszy.vip/api.php/provide/vod` |
| i.ledu8.cn | 已撤回 | 0 | FAIL | 0/3 | not_run | 7 | `http://i.ledu8.cn/api.php/provide/vod` |
| id190.tpddns.cn | 已撤回 | 0 | FAIL | 0/3 | not_run | 7 | `http://id190.tpddns.cn:81/mogai_api.php/provide/vod` |
| jx4.xyui.top | 已撤回 | 0 | FAIL | 0/3 | not_run | 7 | `http://jx4.xyui.top:7001/api.php/provide/vod` |
