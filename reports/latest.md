# LibreTV 点播源猎手（仿 lx-hunter v2.1）检测报告

- **生成时间 (UTC)**：`2026-12-04T11:10:49.817274+00:00`
- **候选池总数**：`380`（L1 目录通过 `82` / L2 真实搜索通过 `59` / L3 播放流通过 `25`）
- **本次输出有效订阅源**：`62` 个（按质量分降序，上限 100）
- **搜索测试词**：`我的有罪之人、向往的冒险、凡人`
- **上游发现统计**：Feeds 成功 `32/32`（提取 `1214` 条，哈希去重跳过 `0`）；GitHub 仓库扫描 `12` 个（状态 `ok`，抓取文件 `65` 个，提取 `426` 条）

## 1. 状态变动摘要（连续 3 轮失败宽限机制）

- **新增入库**：`1` 个（金鹰云播）
- **宽限保留（单次抖动未满 3 轮）**：`12` 个（非凡采集(streak=1)、红牛采集(streak=1)、非凡资源(streak=1)、红牛资源3(streak=1)、红牛资源站(streak=1)、红牛M3U8(streak=1)、金鹰点播(streak=1)、金鹰HTTP(streak=1)、金鹰影视(streak=1)、金鹰资源(streak=1)、金鹰资源3(streak=1)、ext(streak=1)）
- **连续失败满 3 轮自动撤回**：`0` 个（无）

## 2. 当前订阅有效源列表（按质量分排序）

| 排名 | 名称 | 质量分 | L1延迟 | L2搜索命中 | L3流校验 | 连续失败 | 接口地址 |
|---:|---|---:|---:|---:|---|---:|---|
| 1 | iKun资源 | 100 | 149ms | 3/3 | m3u8+ts_0x47 | 0 | `https://ikunzyapi.com/api.php/provide/vod` |
| 2 | IK | 100 | 162ms | 3/3 | m3u8+ts_0x47 | 0 | `https://ikunzyapi.com/api.php/provide/vod/from/ikm3u8` |
| 3 | 魔都动漫 | 100 | 328ms | 3/3 | m3u8+ts_0x47 | 0 | `https://caiji.moduapi.cc/api.php/provide/vod` |
| 4 | 360资源站 | 100 | 332ms | 3/3 | m3u8+aes_seg(16384B) | 0 | `https://360zyzz.com/api.php/provide/vod` |
| 5 | 爱坤影视 | 100 | 368ms | 3/3 | m3u8+ts_0x47 | 0 | `https://ikunzyapi.com/api.php/provide/vod/from/ikm3u8/at/json` |
| 6 | 魔都资源 | 95 | 616ms | 3/3 | m3u8+ts_0x47 | 0 | `https://www.mdzyapi.com/api.php/provide/vod` |
| 7 | 如意资源 | 95 | 1017ms | 3/3 | m3u8+ts_0x47 | 0 | `http://cj.rycjapi.com/api.php/provide/vod` |
| 8 | 360采集 | 90 | 1249ms | 3/3 | m3u8+aes_seg(16384B) | 0 | `https://360zy.com/api.php/provide/vod` |
| 9 | 魔都影视 | 90 | 1536ms | 3/3 | m3u8+ts_0x47 | 0 | `https://www.moduzy.com/api.php/provide/vod` |
| 10 | 爱奇艺资源 | 90 | 1547ms | 3/3 | m3u8+jpg_ts_disguise | 0 | `https://iqiyizyapi.com/api.php/provide/vod` |
| 11 | 如意资源 | 90 | 1558ms | 3/3 | m3u8+ts_0x47 | 0 | `https://cj.rycjapi.com/api.php/provide/vod` |
| 12 | iqiyi资源 | 90 | 1871ms | 3/3 | m3u8+jpg_ts_disguise | 0 | `https://www.iqiyizyapi.com/api.php/provide/vod` |
| 13 | 金鹰M3U8 | 88 | 119ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `http://jyzyapi.com/provide/vod/from/jinyingm3u8` |
| 14 | 非凡资源HTTPS | 88 | 254ms | 2/3 | m3u8+ts_0x47 | 0 | `https://ffzy5.tv/api.php/provide/vod` |
| 15 | 樱花资源 | 88 | 295ms | 2/3 | m3u8+ts_0x47 | 0 | `https://yhzy.cc/api.php/provide/vod` |
| 16 | 非凡影视 | 83 | 625ms | 2/3 | m3u8+ts_0x47 | 0 | `https://cj.ffzyapi.com/api.php/provide/vod` |
| 17 | 非凡二月红 | 83 | 644ms | 2/3 | m3u8+ts_0x47 | 0 | `http://ffzy5.tv/api.php/provide/vod` |
| 18 | 猫眼资源top | 83 | 732ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://api.maoyanapi.top/api.php/provide/vod` |
| 19 | 非凡资源 | 83 | 765ms | 2/3 | m3u8+ts_0x47 | 0 | `http://cj.ffzyapi.com/api.php/provide/vod` |
| 20 | 非凡API | 83 | 859ms | 2/3 | m3u8+ts_0x47 | 0 | `https://api.ffzyapi.com/api.php/provide/vod` |
| 21 | 无广非凡线 | 83 | 910ms | 2/3 | m3u8+ts_0x47 | 0 | `https://yonghu.ffzyapi8.com/api.php/provide/vod/from/ffm3u8/at/json` |
| 22 | 大众资源 | 77 | 277ms | 1/3 | m3u8+aes_seg(16384B) | 0 | `https://cdn.dzzyapi.com/api.php/provide/vod` |
| 23 | 淘片资源mc10 | 77 | 442ms | 1/3 | m3u8+ts_0x47 | 0 | `https://taopianapi.com/cjapi/mc10/vod/json.html` |
| 24 | 电影天堂 | 75 | 279ms | 3/3 | play_HTTP403 | 0 | `http://caiji.dyttzyapi.com/api.php/provide/vod` |
| 25 | 天堂资源 | 75 | 359ms | 3/3 | play_HTTP403 | 0 | `https://api.dyttcj.com/api.php/provide/vod` |
| 26 | 量子资源 | 75 | 409ms | 3/3 | play_HTTP404 | 0 | `https://lzizy1.com/api.php/provide/vod` |
| 27 | 优质资源 | 75 | 486ms | 3/3 | play_HTTP403 | 0 | `https://api.yyzy-tv.vip/inc/apijson.php` |
| 28 | 淘片资源mc | 72 | 700ms | 1/3 | m3u8+ts_0x47 | 0 | `https://taopianapi.com/cjapi/mc/vod/json.html` |
| 29 | 猫眼资源com | 72 | 801ms | 1/3 | m3u8+aes_seg(16384B) | 0 | `https://maoyanzy.com/api.php/provide/vod` |
| 30 | 艾旦影视 | 70 | 678ms | 3/3 | play_HTTP403 | 0 | `http://lovedan.net/api.php/provide/vod` |
| 31 | 优质资源 | 70 | 707ms | 3/3 | play_HTTP403 | 0 | `https://api.yzzy-api.com/inc/apijson.php` |
| 32 | 高清2K | 70 | 744ms | 3/3 | play_HTTP403 | 0 | `https://api.1080zyku.com/inc/apijson.php` |
| 33 | 量子资源 | 70 | 903ms | 3/3 | play_HTTP404 | 0 | `https://cj.lzcaiji.com/api.php/provide/vod` |
| 34 | 量子資源 | 70 | 920ms | 3/3 | play_HTTP404 | 0 | `http://cj.lziapi.com/api.php/provide/vod/from/lzm3u8` |
| 35 | 艾旦影视 | 70 | 1047ms | 3/3 | play_HTTP403 | 0 | `https://lovedan.net/api.php/provide/vod` |
| 36 | 麒麟资源 | 70 | 1102ms | 3/3 | play_HTTP403 | 0 | `https://www.qlys.cc/api.php/provide/vod` |
| 37 | 量子资源 | 70 | 1193ms | 3/3 | play_HTTP404 | 0 | `http://cj.lziapi.com/api.php/provide/vod` |
| 38 | 量子直连 | 65 | 1275ms | 3/3 | play_HTTP404 | 0 | `https://cj.lziapi.com/api.php/provide/vod` |
| 39 | 巨量资源 | 65 | 1791ms | 3/3 | play_HTTP403 | 0 | `https://api.juliang.live/api/provide/vod` |
| 40 | 金鹰云播 | 63 | 84ms | 2/3 | play_URLError | 0 | `https://jyzyapi.com/provide/vod/from/jinyingyun/at/json` |
| 41 | 无尽资源me | 63 | 100ms | 2/3 | play_HTTP403 | 0 | `https://api.wujinapi.me/api.php/provide/vod` |
| 42 | 百度采集 | 63 | 207ms | 2/3 | play_HTTP403 | 0 | `https://api.apibdzy.com/api.php/provide/vod` |
| 43 | U酷影视 | 63 | 323ms | 2/3 | play_HTTP403 | 0 | `https://api.ukuapi88.com/api.php/provide/vod` |
| 44 | U酷资源 | 63 | 340ms | 2/3 | play_HTTP403 | 0 | `https://api.ukuapi.com/api.php/provide/vod` |
| 45 | 无尽资源3 | 63 | 457ms | 2/3 | play_HTTP403 | 0 | `https://api.wujinapi.net/api.php/provide/vod` |
| 46 | wujinapi无尽 | 63 | 461ms | 2/3 | play_HTTP403 | 0 | `https://api.wujinapi.cc/api.php/provide/vod` |
| 47 | 无尽影视 | 58 | 508ms | 2/3 | play_HTTP403 | 0 | `https://api.wujinapi.com/api.php/provide/vod` |
| 48 | 暴风资源 | 58 | 541ms | 2/3 | play_HTTP404 | 0 | `https://bfzy2.tv/api.php/provide/vod` |
| 49 | 暴风影音 | 58 | 624ms | 2/3 | play_HTTP404 | 0 | `https://app.bfzyapi.com/api.php/provide/vod` |
| 50 | 暴风采集 | 58 | 709ms | 2/3 | play_HTTP404 | 0 | `https://bfzyapi.com/api.php/provide/vod` |
| 51 | 非凡采集 | 10 | 0ms | 0/3 | not_run | 1 | `http://ffzy.tv/api.php/provide/vod` |
| 52 | 非凡资源 | 10 | 0ms | 0/3 | not_run | 1 | `http://ffzy1.tv/api.php/provide/vod` |
| 53 | 红牛资源站 | 10 | 0ms | 0/3 | not_run | 1 | `http://hongniuzy2.com/api.php/provide/vod` |
| 54 | 红牛M3U8 | 10 | 0ms | 0/3 | not_run | 1 | `http://hongniuzy2.com/api.php/provide/vod/from/hnm3u8` |
| 55 | 金鹰HTTP | 10 | 0ms | 0/3 | not_run | 1 | `http://jinyingzy.com/provide/vod` |
| 56 | 金鹰点播 | 10 | 0ms | 0/3 | not_run | 1 | `https://jinyingzy.com/api.php/provide/vod` |
| 57 | 金鹰资源 | 10 | 0ms | 0/3 | not_run | 1 | `https://jyzyapi.com/api.php/provide/vod` |
| 58 | 金鹰影视 | 10 | 0ms | 0/3 | not_run | 1 | `https://jyzyapi.com/provide/vod` |
| 59 | 金鹰资源3 | 10 | 0ms | 0/3 | not_run | 1 | `https://jyzyapi.com/provide/vod/from/jinyingm3u8/at/json` |
| 60 | 红牛采集 | 10 | 0ms | 0/3 | not_run | 1 | `https://www.hongniuzy2.com/api.php/provide/vod` |
| 61 | ext | 10 | 0ms | 0/3 | not_run | 1 | `https://www.hongniuzy2.com/api.php/provide/vod/from/hnm3u8` |
| 62 | 红牛资源3 | 10 | 0ms | 0/3 | not_run | 1 | `https://www.hongniuzy3.com/api.php/provide/vod` |

## 3. 未入选 / 失效候选源诊断明细（Top 80）

| 名称 | 状态 | 质量分 | L1 | L2搜索 | L3流校验 | 连续失败 | 接口地址 |
|---|---|---:|---|---|---|---|---|
| 极速采集 | 已撤回 | 63 | OK(109ms) | 2/3 | play_RemoteDisconnected | 6 | `https://jszyapi.com/api.php/provide/vod` |
| ext | 已撤回 | 63 | OK(84ms) | 2/3 | play_RemoteDisconnected | 5 | `https://jszyapi.com/api.php/provide/vod/from/jsm3u8` |
| 速播资源 | 已撤回 | 63 | OK(464ms) | 2/3 | play_RemoteDisconnected | 5 | `https://subocaiji.com/api.php/provide/vod` |
| ext | 已撤回 | 63 | OK(481ms) | 2/3 | play_RemoteDisconnected | 5 | `https://subocaiji.com/api.php/provide/vod/from/subm3u8` |
| 虎牙资源 | 已撤回 | 63 | OK(33ms) | 2/3 | play_RemoteDisconnected | 5 | `https://www.huyaapi.com/api.php/provide/vod` |
| ext | 已撤回 | 58 | OK(692ms) | 2/3 | play_RemoteDisconnected | 5 | `https://api.xinlangapi.com/xinlangapi.php/provide/vod/from/xlm3u8` |
| 虎牙资源站 | 已撤回 | 58 | OK(549ms) | 2/3 | play_RemoteDisconnected | 5 | `https://huyazy.net/api.php/provide/vod` |
| 虎牙资源 | 已撤回 | 58 | OK(538ms) | 2/3 | play_RemoteDisconnected | 5 | `https://www.huyaapi.com/api.php/provide/vod/at/json` |
| 虎牙采集 | 已撤回 | 58 | OK(691ms) | 2/3 | play_RemoteDisconnected | 6 | `https://www.huyaapi.com/api.php/provide/vod/from/hym3u8` |
| 建安资源站 | 已撤回 | 40 | OK(445ms) | 0/3 | fake_unfiltered_search | 5 | `http://154.219.117.232:9981/jacloudapi.php/provide/vod` |
| sdzyapi.com | 已撤回 | 40 | OK(315ms) | 0/3 | search_non_json | 5 | `http://sdzyapi.com/api.php/provide/vod` |
| 天涯资源 | 已撤回 | 40 | OK(314ms) | 0/3 | search_non_json | 6 | `http://tyyszy.com/api.php/provide/vod` |
| 最大资源站 | 已撤回 | 40 | OK(204ms) | 0/3 | fake_unfiltered_search | 5 | `http://zuidazy.me/api.php/provide/vod` |
| 1080资源库 | 已撤回 | 40 | OK(390ms) | 0/3 | fake_unfiltered_search | 5 | `https://api.1080zyku.com/inc/api_mac10.php` |
| 牛牛资源 | 已撤回 | 40 | OK(278ms) | 0/3 | search_non_json | 5 | `https://api.niuniuzy.me/api.php/provide/vod` |
| OK资源 | 已撤回 | 40 | OK(253ms) | 0/3 | search_non_json | 5 | `https://api.okzyw.net/api.php/provide/vod` |
| 无水印资源网采集接口 | 已撤回 | 40 | OK(261ms) | 0/3 | search_non_json | 5 | `https://api.wsyzy.net/api.php/provide/vod` |
| 最大资源 | 已撤回 | 40 | OK(50ms) | 0/3 | fake_unfiltered_search | 5 | `https://api.zuidapi.com/api.php/provide/vod` |
| 快车资源 | 已撤回 | 40 | OK(329ms) | 0/3 | search_non_json | 5 | `https://caiji.kuaichezy.org/api.php/provide/vod` |
| 鸭鸭资源 | 已撤回 | 40 | OK(186ms) | 0/3 | search_non_json | 5 | `https://cj.yayazy.net/api.php/provide/vod` |
| 樱花动漫 | 已撤回 | 40 | OK(354ms) | 0/3 | search_HTTP403 | 5 | `https://m3u8.apiyhzy.com/api.php/provide/vod` |
| 闪电资源 | 已撤回 | 40 | OK(306ms) | 0/3 | search_non_json | 5 | `https://sdzyapi.com/api.php/provide/vod` |
| 索尼采集 | 已撤回 | 40 | OK(156ms) | 0/3 | search_non_json | 6 | `https://suoniapi.com/api.php/provide/vod` |
| 索尼资源 | 已撤回 | 40 | OK(400ms) | 0/3 | search_non_json | 6 | `https://suoniapi.com/api.php/provide/vod/from/snm3u8` |
| 索尼采集站 | 已撤回 | 40 | OK(264ms) | 0/3 | search_non_json | 5 | `https://suonizy.net/api.php/provide/vod` |
| 天涯影视 | 已撤回 | 40 | OK(225ms) | 0/3 | search_non_json | 5 | `https://tyyszy.com/api.php/provide/vod` |
| 天涯影视 | 已撤回 | 40 | OK(257ms) | 0/3 | search_non_json | 5 | `https://tyyszyapi.com/api.php/provide/vod` |
| 闪电资源 | 已撤回 | 40 | OK(305ms) | 0/3 | search_non_json | 5 | `https://xsd.sdzyapi.com/api.php/provide/vod` |
| 最大点播 | 已撤回 | 40 | OK(286ms) | 0/3 | fake_unfiltered_search | 5 | `https://zuidazy.me/api.php/provide/vod` |
| 茅台资源站 | 已撤回 | 35 | OK(1135ms) | 0/3 | code=1002 | 5 | `https://mtzy5.com/api.php/provide/vod` |
| 茅台资源 | 已撤回 | 30 | OK(1352ms) | 0/3 | code=1002 | 5 | `https://caiji.maotaizy.cc/api.php/provide/vod` |
| 0hzy.cn | 已撤回 | 0 | FAIL | 0/3 | not_run | 5 | `http://0hzy.cn:9990/api.php/provide/vod` |
| 119.29.1.173 | 已撤回 | 0 | FAIL | 0/3 | not_run | 5 | `http://119.29.1.173/api.php/provide/vod` |
| 125.62.68.228 | 已撤回 | 0 | FAIL | 0/3 | not_run | 5 | `http://125.62.68.228/inc/api.php` |
| 175.178.7.35 | 已撤回 | 0 | FAIL | 0/3 | not_run | 5 | `http://175.178.7.35:2020/api.php/provide/vod` |
| 204240.top | 已撤回 | 0 | FAIL | 0/3 | not_run | 5 | `http://204240.top:8899/api.php/provide/vod` |
| 2345.tgzy.cc | 已撤回 | 0 | FAIL | 0/3 | not_run | 5 | `http://2345.tgzy.cc/api.php/provide/vod` |
| 360.tgzy.cc | 已撤回 | 0 | FAIL | 0/3 | not_run | 5 | `http://360.tgzy.cc/api.php/provide/vod` |
| 小蜻蜓 | 已撤回 | 0 | FAIL | 0/3 | not_run | 5 | `http://3ketv.com/api.php/provide/vod` |
| 43.135.75.180 | 已撤回 | 0 | FAIL | 0/3 | not_run | 5 | `http://43.135.75.180:9999/api.php/provide/vod` |
| 45.125.46.41 | 已撤回 | 0 | FAIL | 0/3 | not_run | 5 | `http://45.125.46.41:4433/api.php/provide/vod` |
| 47.102.85.40 | 已撤回 | 0 | FAIL | 0/3 | not_run | 5 | `http://47.102.85.40/api.php/provide/vod` |
| 49.235.107.145 | 已撤回 | 0 | FAIL | 0/3 | not_run | 5 | `http://49.235.107.145:81/api.php/provide/vod` |
| 4kdog.tk | 已撤回 | 0 | FAIL | 0/3 | not_run | 5 | `http://4kdog.tk/api.php/provide/vod` |
| 82.156.186.35 | 已撤回 | 0 | FAIL | 0/3 | not_run | 5 | `http://82.156.186.35:5678/api.php/provide/vod` |
| 99zy.pw | 已撤回 | 0 | FAIL | 0/3 | not_run | 5 | `http://99zy.pw/api.php/provide/vod` |
| aliys.cn | 已撤回 | 0 | FAIL | 0/3 | not_run | 5 | `http://aliys.cn:90/api.php/provide/vod` |
| anltv.cn | 已撤回 | 0 | FAIL | 0/3 | not_run | 5 | `http://anltv.cn/api.php/provide/vod` |
| api.11bat.com | 已撤回 | 0 | FAIL | 0/3 | not_run | 5 | `http://api.11bat.com/api.php/provide/vod` |
| 独播库 | 已撤回 | 0 | FAIL | 0/3 | not_run | 5 | `http://api.dbyunzy.com/api.php/provide/vod` |
| 光速资源 | 已撤回 | 0 | FAIL | 0/3 | not_run | 5 | `http://api.guangsuapi.com/api.php/provide/vod/from/gsm3u8` |
| api.iixxzyapi.com | 已撤回 | 0 | FAIL | 0/3 | not_run | 5 | `http://api.iixxzyapi.com/inc/api.php` |
| 酷播资源 | 已撤回 | 0 | FAIL | 0/3 | not_run | 5 | `http://api.kbzyapi.com/inc/api.php` |
| 乐多资源网 | 已撤回 | 0 | FAIL | 0/3 | not_run | 5 | `http://api.leduozy.com/inc/api.php` |
| 麻雀资源 | 已撤回 | 0 | FAIL | 0/3 | not_run | 5 | `http://api.maquezy.com/inc/api.php` |
| api.nguonphim.tv | 已撤回 | 0 | FAIL | 0/3 | not_run | 5 | `http://api.nguonphim.tv/api.php/provide/vod` |
| TV-新浪资源 | 已撤回 | 0 | FAIL | 0/3 | not_run | 5 | `http://api.xinlangapi.com/xinlangapi.php/provide/vod` |
| 最新资源 | 已撤回 | 0 | FAIL | 0/3 | not_run | 5 | `http://api.zuixinapi.com/inc/api.php` |
| app.7en7.com | 已撤回 | 0 | FAIL | 0/3 | not_run | 5 | `http://app.7en7.com/api.php/provide/vod` |
| 畅视影视 | 已撤回 | 0 | FAIL | 0/3 | not_run | 5 | `http://app.reboju.net/api.php/provide/vod` |
| appimg.ssxmall.cn | 已撤回 | 0 | FAIL | 0/3 | not_run | 5 | `http://appimg.ssxmall.cn/api.php/provide/vod` |
| 小胡资源 | 已撤回 | 0 | FAIL | 0/3 | not_run | 6 | `http://c.xiaohu.icu/api.php/provide/vod` |
| 小胡资源 | 已撤回 | 0 | FAIL | 0/3 | not_run | 6 | `http://c.小胡.icu/api.php/provide/vod` |
| caiji.kuyun98.com | 已撤回 | 0 | FAIL | 0/3 | not_run | 5 | `http://caiji.kuyun98.com/inc/apidown.php` |
| 秒播资源 | 已撤回 | 0 | FAIL | 0/3 | not_run | 5 | `http://caiji.mb77.vip/inc/api.php` |
| caiji.nxflv.com | 已撤回 | 0 | FAIL | 0/3 | not_run | 5 | `http://caiji.nxflv.com/api.php/provide/vod` |
| 209 资源 | 已撤回 | 0 | FAIL | 0/3 | not_run | 5 | `http://cj.1156zy.com/inc/api.php` |
| 33uu资源 | 已撤回 | 0 | FAIL | 0/3 | not_run | 5 | `http://cj.1156zy.net/inc/api.php` |
| 123 资源 | 已撤回 | 0 | FAIL | 0/3 | not_run | 5 | `http://cj.123ku2.com:12315/inc/api.php` |
| 1186资源 | 已撤回 | 0 | FAIL | 0/3 | not_run | 5 | `http://cj.1886zy.co/inc/api.php` |
| 八戒资源 | 已撤回 | 0 | FAIL | 0/3 | not_run | 5 | `http://cj.bajiecaiji.com/inc/api.php` |
| cj.bajiecaiji.com | 已撤回 | 0 | FAIL | 0/3 | not_run | 5 | `http://cj.bajiecaiji.com/inc/apijson_vod.php` |
| cj.baozi66.top | 已撤回 | 0 | FAIL | 0/3 | not_run | 5 | `http://cj.baozi66.top:66/api.php/provide/vod` |
| cj.leduocaiji.com | 已撤回 | 0 | FAIL | 0/3 | not_run | 5 | `http://cj.leduocaiji.com/inc/api.php` |
| OK 资源 | 已撤回 | 0 | FAIL | 0/3 | not_run | 5 | `http://cj.okzy.tv/inc/api.php` |
| cj.okzy.tv | 已撤回 | 0 | FAIL | 0/3 | not_run | 5 | `http://cj.okzy.tv/inc/apidown.php` |
| 新浪资源 | 已撤回 | 0 | FAIL | 0/3 | not_run | 5 | `http://cj.xinlangzy.com/api.php/provide/vod` |
| 永久资源 | 已撤回 | 0 | FAIL | 0/3 | not_run | 5 | `http://cj.yongjiuzyw.com/inc/api.php` |
| 狼少年 | 已撤回 | 0 | FAIL | 0/3 | not_run | 5 | `http://cjmygzy.com/inc/api.php` |
| eh.tvzy.cc | 已撤回 | 0 | FAIL | 0/3 | not_run | 5 | `http://eh.tvzy.cc/api.php/provide/vod` |
