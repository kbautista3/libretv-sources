# LibreTV 点播源猎手（仿 lx-hunter v2.1）检测报告

- **生成时间 (UTC)**：`2026-12-12T11:55:59.809140+00:00`
- **候选池总数**：`378`（L1 目录通过 `76` / L2 真实搜索通过 `52` / L3 播放流通过 `36`）
- **本次输出有效订阅源**：`61` 个（按质量分降序，上限 100）
- **搜索测试词**：`我的有罪之人、向往的冒险、凡人`
- **上游发现统计**：Feeds 成功 `31/32`（提取 `1189` 条，哈希去重跳过 `0`）；GitHub 仓库扫描 `12` 个（状态 `ok`，抓取文件 `65` 个，提取 `427` 条）

## 1. 状态变动摘要（连续 3 轮失败宽限机制）

- **新增入库**：`0` 个（无）
- **宽限保留（单次抖动未满 3 轮）**：`16` 个（百度采集(streak=1)、红牛采集(streak=1)、红牛资源3(streak=1)、红牛资源站(streak=1)、红牛M3U8(streak=1)、iqiyi资源(streak=2)、金鹰点播(streak=1)、金鹰HTTP(streak=1)、无尽影视(streak=2)、无尽资源me(streak=1)、wujinapi无尽(streak=2)、无尽资源3(streak=2)、艾旦影视(streak=1)、艾旦影视(streak=1)、ext(streak=1)、麒麟资源(streak=1)）
- **连续失败满 3 轮自动撤回**：`1` 个（金鹰云播）

## 2. 当前订阅有效源列表（按质量分排序）

| 排名 | 名称 | 质量分 | L1延迟 | L2搜索命中 | L3流校验 | 连续失败 | 接口地址 |
|---:|---|---:|---:|---:|---|---:|---|
| 1 | IK | 100 | 115ms | 3/3 | m3u8+ts_0x47 | 0 | `https://ikunzyapi.com/api.php/provide/vod/from/ikm3u8` |
| 2 | iKun资源 | 100 | 165ms | 3/3 | m3u8+ts_0x47 | 0 | `https://ikunzyapi.com/api.php/provide/vod` |
| 3 | 爱坤影视 | 100 | 172ms | 3/3 | m3u8+ts_0x47 | 0 | `https://ikunzyapi.com/api.php/provide/vod/from/ikm3u8/at/json` |
| 4 | 优质资源 | 100 | 358ms | 3/3 | m3u8+ts_0x47 | 0 | `https://api.yzzy-api.com/inc/apijson.php` |
| 5 | 高清2K | 100 | 370ms | 3/3 | m3u8+ts_0x47 | 0 | `https://api.1080zyku.com/inc/apijson.php` |
| 6 | 魔都动漫 | 100 | 391ms | 3/3 | m3u8+ts_0x47 | 0 | `https://caiji.moduapi.cc/api.php/provide/vod` |
| 7 | 量子资源 | 100 | 488ms | 3/3 | m3u8+ts_0x47 | 0 | `https://lzizy1.com/api.php/provide/vod` |
| 8 | 量子資源 | 100 | 496ms | 3/3 | m3u8+ts_0x47 | 0 | `http://cj.lziapi.com/api.php/provide/vod/from/lzm3u8` |
| 9 | 魔都资源 | 95 | 520ms | 3/3 | m3u8+ts_0x47 | 0 | `https://www.mdzyapi.com/api.php/provide/vod` |
| 10 | 优质资源 | 95 | 540ms | 3/3 | m3u8+ts_0x47 | 0 | `https://api.yyzy-tv.vip/inc/apijson.php` |
| 11 | 如意资源 | 95 | 553ms | 3/3 | m3u8+ts_0x47 | 0 | `http://cj.rycjapi.com/api.php/provide/vod` |
| 12 | 量子直连 | 90 | 1316ms | 3/3 | m3u8+ts_0x47 | 0 | `https://cj.lziapi.com/api.php/provide/vod` |
| 13 | 360采集 | 90 | 1327ms | 3/3 | m3u8+aes_seg(16384B) | 0 | `https://360zy.com/api.php/provide/vod` |
| 14 | 爱奇艺资源 | 90 | 1358ms | 3/3 | m3u8+jpg_ts_disguise | 0 | `https://iqiyizyapi.com/api.php/provide/vod` |
| 15 | 魔都影视 | 90 | 1619ms | 3/3 | m3u8+ts_0x47 | 0 | `https://www.moduzy.com/api.php/provide/vod` |
| 16 | 如意资源 | 90 | 1849ms | 3/3 | m3u8+ts_0x47 | 0 | `https://cj.rycjapi.com/api.php/provide/vod` |
| 17 | 金鹰M3U8 | 88 | 67ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `http://jyzyapi.com/provide/vod/from/jinyingm3u8` |
| 18 | 金鹰资源 | 88 | 75ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://jyzyapi.com/api.php/provide/vod` |
| 19 | 金鹰资源3 | 88 | 85ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://jyzyapi.com/provide/vod/from/jinyingm3u8/at/json` |
| 20 | 非凡影视 | 88 | 100ms | 2/3 | m3u8+ts_0x47 | 0 | `https://cj.ffzyapi.com/api.php/provide/vod` |
| 21 | 非凡二月红 | 88 | 116ms | 2/3 | m3u8+ts_0x47 | 0 | `http://ffzy5.tv/api.php/provide/vod` |
| 22 | 非凡资源 | 88 | 122ms | 2/3 | m3u8+ts_0x47 | 0 | `http://ffzy1.tv/api.php/provide/vod` |
| 23 | 金鹰影视 | 88 | 123ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://jyzyapi.com/provide/vod` |
| 24 | 无广非凡线 | 88 | 153ms | 2/3 | m3u8+ts_0x47 | 0 | `https://yonghu.ffzyapi8.com/api.php/provide/vod/from/ffm3u8/at/json` |
| 25 | 樱花资源 | 83 | 515ms | 2/3 | m3u8+ts_0x47 | 0 | `https://yhzy.cc/api.php/provide/vod` |
| 26 | 猫眼资源com | 83 | 553ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://maoyanzy.com/api.php/provide/vod` |
| 27 | 非凡采集 | 83 | 575ms | 2/3 | m3u8+ts_0x47 | 0 | `http://ffzy.tv/api.php/provide/vod` |
| 28 | 猫眼资源top | 83 | 622ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://api.maoyanapi.top/api.php/provide/vod` |
| 29 | 非凡资源HTTPS | 83 | 722ms | 2/3 | m3u8+ts_0x47 | 0 | `https://ffzy5.tv/api.php/provide/vod` |
| 30 | 量子资源 | 83 | 1129ms | 2/3 | m3u8+ts_0x47 | 0 | `http://cj.lziapi.com/api.php/provide/vod` |
| 31 | 非凡资源 | 78 | 1267ms | 2/3 | m3u8+ts_0x47 | 0 | `http://cj.ffzyapi.com/api.php/provide/vod` |
| 32 | 非凡API | 78 | 1418ms | 2/3 | m3u8+ts_0x47 | 0 | `https://api.ffzyapi.com/api.php/provide/vod` |
| 33 | 量子资源 | 78 | 1516ms | 2/3 | m3u8+ts_0x47 | 0 | `https://cj.lzcaiji.com/api.php/provide/vod` |
| 34 | 大众资源 | 77 | 119ms | 1/3 | m3u8+aes_seg(16384B) | 0 | `https://cdn.dzzyapi.com/api.php/provide/vod` |
| 35 | 淘片资源mc10 | 77 | 206ms | 1/3 | m3u8+ts_0x47 | 0 | `https://taopianapi.com/cjapi/mc10/vod/json.html` |
| 36 | 淘片资源mc | 77 | 291ms | 1/3 | m3u8+ts_0x47 | 0 | `https://taopianapi.com/cjapi/mc/vod/json.html` |
| 37 | 360资源站 | 75 | 190ms | 3/3 | play_timeout | 0 | `https://360zyzz.com/api.php/provide/vod` |
| 38 | 天堂资源 | 75 | 245ms | 3/3 | play_HTTP403 | 0 | `https://api.dyttcj.com/api.php/provide/vod` |
| 39 | 电影天堂 | 75 | 446ms | 3/3 | play_HTTP403 | 0 | `http://caiji.dyttzyapi.com/api.php/provide/vod` |
| 40 | 巨量资源 | 65 | 1591ms | 3/3 | play_HTTP403 | 0 | `https://api.juliang.live/api/provide/vod` |
| 41 | U酷影视 | 63 | 126ms | 2/3 | play_HTTP403 | 0 | `https://api.ukuapi88.com/api.php/provide/vod` |
| 42 | U酷资源 | 63 | 144ms | 2/3 | play_HTTP403 | 0 | `https://api.ukuapi.com/api.php/provide/vod` |
| 43 | 暴风资源 | 63 | 256ms | 2/3 | play_HTTP404 | 0 | `https://bfzy2.tv/api.php/provide/vod` |
| 44 | 暴风采集 | 63 | 407ms | 2/3 | play_HTTP404 | 0 | `https://bfzyapi.com/api.php/provide/vod` |
| 45 | 暴风影音 | 63 | 422ms | 2/3 | play_HTTP404 | 0 | `https://app.bfzyapi.com/api.php/provide/vod` |
| 46 | iqiyi资源 | 65 | 1898ms | 3/3 | seg_invalid(unknown_magic:1f8b0800) | 2 | `https://www.iqiyizyapi.com/api.php/provide/vod` |
| 47 | 无尽资源me | 40 | 139ms | 0/3 | fake_unfiltered_search | 1 | `https://api.wujinapi.me/api.php/provide/vod` |
| 48 | 无尽资源3 | 40 | 165ms | 0/3 | fake_unfiltered_search | 2 | `https://api.wujinapi.net/api.php/provide/vod` |
| 49 | 无尽影视 | 40 | 184ms | 0/3 | fake_unfiltered_search | 2 | `https://api.wujinapi.com/api.php/provide/vod` |
| 50 | wujinapi无尽 | 40 | 210ms | 0/3 | fake_unfiltered_search | 2 | `https://api.wujinapi.cc/api.php/provide/vod` |
| 51 | 红牛资源站 | 10 | 0ms | 0/3 | not_run | 1 | `http://hongniuzy2.com/api.php/provide/vod` |
| 52 | 红牛M3U8 | 10 | 0ms | 0/3 | not_run | 1 | `http://hongniuzy2.com/api.php/provide/vod/from/hnm3u8` |
| 53 | 金鹰HTTP | 10 | 0ms | 0/3 | not_run | 1 | `http://jinyingzy.com/provide/vod` |
| 54 | 艾旦影视 | 10 | 0ms | 0/3 | not_run | 1 | `http://lovedan.net/api.php/provide/vod` |
| 55 | 百度采集 | 10 | 0ms | 0/3 | not_run | 1 | `https://api.apibdzy.com/api.php/provide/vod` |
| 56 | 金鹰点播 | 10 | 0ms | 0/3 | not_run | 1 | `https://jinyingzy.com/api.php/provide/vod` |
| 57 | 艾旦影视 | 10 | 0ms | 0/3 | not_run | 1 | `https://lovedan.net/api.php/provide/vod` |
| 58 | 红牛采集 | 10 | 0ms | 0/3 | not_run | 1 | `https://www.hongniuzy2.com/api.php/provide/vod` |
| 59 | ext | 10 | 0ms | 0/3 | not_run | 1 | `https://www.hongniuzy2.com/api.php/provide/vod/from/hnm3u8` |
| 60 | 红牛资源3 | 10 | 0ms | 0/3 | not_run | 1 | `https://www.hongniuzy3.com/api.php/provide/vod` |
| 61 | 麒麟资源 | 10 | 0ms | 0/3 | not_run | 1 | `https://www.qlys.cc/api.php/provide/vod` |

## 3. 未入选 / 失效候选源诊断明细（Top 80）

| 名称 | 状态 | 质量分 | L1 | L2搜索 | L3流校验 | 连续失败 | 接口地址 |
|---|---|---:|---|---|---|---|---|
| 光速资源 | 已撤回 | 63 | OK(111ms) | 2/3 | play_RemoteDisconnected | 13 | `https://api.guangsuapi.com/api.php/provide/vod` |
| 虎牙资源站 | 已撤回 | 63 | OK(192ms) | 2/3 | play_RemoteDisconnected | 13 | `https://huyazy.net/api.php/provide/vod` |
| 金鹰云播 | 已撤回 | 63 | OK(32ms) | 2/3 | not_m3u8(bad_ct:text/html) | 3 | `https://jyzyapi.com/provide/vod/from/jinyingyun/at/json` |
| 虎牙资源 | 已撤回 | 63 | OK(68ms) | 2/3 | play_RemoteDisconnected | 4 | `https://www.huyaapi.com/api.php/provide/vod` |
| 虎牙资源 | 已撤回 | 63 | OK(83ms) | 2/3 | play_RemoteDisconnected | 4 | `https://www.huyaapi.com/api.php/provide/vod/at/json` |
| 虎牙采集 | 已撤回 | 63 | OK(118ms) | 2/3 | play_RemoteDisconnected | 4 | `https://www.huyaapi.com/api.php/provide/vod/from/hym3u8` |
| 建安资源站 | 已撤回 | 40 | OK(401ms) | 0/3 | fake_unfiltered_search | 4 | `http://154.219.117.232:9981/jacloudapi.php/provide/vod` |
| sdzyapi.com | 已撤回 | 40 | OK(138ms) | 0/3 | search_non_json | 4 | `http://sdzyapi.com/api.php/provide/vod` |
| 最大资源站 | 已撤回 | 40 | OK(135ms) | 0/3 | fake_unfiltered_search | 4 | `http://zuidazy.me/api.php/provide/vod` |
| 1080资源库 | 已撤回 | 40 | OK(273ms) | 0/3 | fake_unfiltered_search | 4 | `https://api.1080zyku.com/inc/api_mac10.php` |
| 牛牛资源 | 已撤回 | 40 | OK(264ms) | 0/3 | search_non_json | 13 | `https://api.niuniuzy.me/api.php/provide/vod` |
| OK资源 | 已撤回 | 40 | OK(240ms) | 0/3 | search_non_json | 4 | `https://api.okzyw.net/api.php/provide/vod` |
| 无水印资源网采集接口 | 已撤回 | 40 | OK(289ms) | 0/3 | search_non_json | 4 | `https://api.wsyzy.net/api.php/provide/vod` |
| 最大资源 | 已撤回 | 40 | OK(81ms) | 0/3 | fake_unfiltered_search | 4 | `https://api.zuidapi.com/api.php/provide/vod` |
| 快车资源 | 已撤回 | 40 | OK(351ms) | 0/3 | search_non_json | 13 | `https://caiji.kuaichezy.org/api.php/provide/vod` |
| 鸭鸭资源 | 已撤回 | 40 | OK(248ms) | 0/3 | search_non_json | 4 | `https://cj.yayazy.net/api.php/provide/vod` |
| 樱花动漫 | 已撤回 | 40 | OK(477ms) | 0/3 | search_HTTP403 | 13 | `https://m3u8.apiyhzy.com/api.php/provide/vod` |
| 闪电资源 | 已撤回 | 40 | OK(244ms) | 0/3 | search_non_json | 4 | `https://sdzyapi.com/api.php/provide/vod` |
| 索尼采集 | 已撤回 | 40 | OK(265ms) | 0/3 | search_non_json | 14 | `https://suoniapi.com/api.php/provide/vod` |
| 索尼资源 | 已撤回 | 40 | OK(319ms) | 0/3 | search_non_json | 4 | `https://suoniapi.com/api.php/provide/vod/from/snm3u8` |
| 索尼采集站 | 已撤回 | 40 | OK(211ms) | 0/3 | search_non_json | 4 | `https://suonizy.net/api.php/provide/vod` |
| 天涯影视 | 已撤回 | 40 | OK(186ms) | 0/3 | search_non_json | 4 | `https://tyyszy.com/api.php/provide/vod` |
| 天涯影视 | 已撤回 | 40 | OK(244ms) | 0/3 | search_non_json | 4 | `https://tyyszyapi.com/api.php/provide/vod` |
| 闪电资源 | 已撤回 | 40 | OK(226ms) | 0/3 | search_non_json | 13 | `https://xsd.sdzyapi.com/api.php/provide/vod` |
| 最大点播 | 已撤回 | 40 | OK(214ms) | 0/3 | fake_unfiltered_search | 4 | `https://zuidazy.me/api.php/provide/vod` |
| 0hzy.cn | 已撤回 | 0 | FAIL | 0/3 | not_run | 4 | `http://0hzy.cn:9990/api.php/provide/vod` |
| 119.29.1.173 | 已撤回 | 0 | FAIL | 0/3 | not_run | 4 | `http://119.29.1.173/api.php/provide/vod` |
| 125.62.68.228 | 已撤回 | 0 | FAIL | 0/3 | not_run | 4 | `http://125.62.68.228/inc/api.php` |
| 175.178.7.35 | 已撤回 | 0 | FAIL | 0/3 | not_run | 4 | `http://175.178.7.35:2020/api.php/provide/vod` |
| 204240.top | 已撤回 | 0 | FAIL | 0/3 | not_run | 4 | `http://204240.top:8899/api.php/provide/vod` |
| 2345.tgzy.cc | 已撤回 | 0 | FAIL | 0/3 | not_run | 4 | `http://2345.tgzy.cc/api.php/provide/vod` |
| 360.tgzy.cc | 已撤回 | 0 | FAIL | 0/3 | not_run | 4 | `http://360.tgzy.cc/api.php/provide/vod` |
| 小蜻蜓 | 已撤回 | 0 | FAIL | 0/3 | not_run | 4 | `http://3ketv.com/api.php/provide/vod` |
| 43.135.75.180 | 已撤回 | 0 | FAIL | 0/3 | not_run | 4 | `http://43.135.75.180:9999/api.php/provide/vod` |
| 45.125.46.41 | 已撤回 | 0 | FAIL | 0/3 | not_run | 4 | `http://45.125.46.41:4433/api.php/provide/vod` |
| 47.102.85.40 | 已撤回 | 0 | FAIL | 0/3 | not_run | 4 | `http://47.102.85.40/api.php/provide/vod` |
| 49.235.107.145 | 已撤回 | 0 | FAIL | 0/3 | not_run | 4 | `http://49.235.107.145:81/api.php/provide/vod` |
| 4kdog.tk | 已撤回 | 0 | FAIL | 0/3 | not_run | 4 | `http://4kdog.tk/api.php/provide/vod` |
| 82.156.186.35 | 已撤回 | 0 | FAIL | 0/3 | not_run | 4 | `http://82.156.186.35:5678/api.php/provide/vod` |
| 99zy.pw | 已撤回 | 0 | FAIL | 0/3 | not_run | 4 | `http://99zy.pw/api.php/provide/vod` |
| aliys.cn | 已撤回 | 0 | FAIL | 0/3 | not_run | 4 | `http://aliys.cn:90/api.php/provide/vod` |
| anltv.cn | 已撤回 | 0 | FAIL | 0/3 | not_run | 4 | `http://anltv.cn/api.php/provide/vod` |
| api.11bat.com | 已撤回 | 0 | FAIL | 0/3 | not_run | 4 | `http://api.11bat.com/api.php/provide/vod` |
| 独播库 | 已撤回 | 0 | FAIL | 0/3 | not_run | 4 | `http://api.dbyunzy.com/api.php/provide/vod` |
| 光速资源 | 已撤回 | 0 | FAIL | 0/3 | not_run | 4 | `http://api.guangsuapi.com/api.php/provide/vod/from/gsm3u8` |
| api.iixxzyapi.com | 已撤回 | 0 | FAIL | 0/3 | not_run | 4 | `http://api.iixxzyapi.com/inc/api.php` |
| 酷播资源 | 已撤回 | 0 | FAIL | 0/3 | not_run | 4 | `http://api.kbzyapi.com/inc/api.php` |
| 乐多资源网 | 已撤回 | 0 | FAIL | 0/3 | not_run | 4 | `http://api.leduozy.com/inc/api.php` |
| 麻雀资源 | 已撤回 | 0 | FAIL | 0/3 | not_run | 4 | `http://api.maquezy.com/inc/api.php` |
| api.nguonphim.tv | 已撤回 | 0 | FAIL | 0/3 | not_run | 4 | `http://api.nguonphim.tv/api.php/provide/vod` |
| TV-新浪资源 | 已撤回 | 0 | FAIL | 0/3 | not_run | 4 | `http://api.xinlangapi.com/xinlangapi.php/provide/vod` |
| 最新资源 | 已撤回 | 0 | FAIL | 0/3 | not_run | 4 | `http://api.zuixinapi.com/inc/api.php` |
| app.7en7.com | 已撤回 | 0 | FAIL | 0/3 | not_run | 4 | `http://app.7en7.com/api.php/provide/vod` |
| 畅视影视 | 已撤回 | 0 | FAIL | 0/3 | not_run | 4 | `http://app.reboju.net/api.php/provide/vod` |
| appimg.ssxmall.cn | 已撤回 | 0 | FAIL | 0/3 | not_run | 4 | `http://appimg.ssxmall.cn/api.php/provide/vod` |
| 小胡资源 | 已撤回 | 0 | FAIL | 0/3 | not_run | 14 | `http://c.xiaohu.icu/api.php/provide/vod` |
| 小胡资源 | 已撤回 | 0 | FAIL | 0/3 | not_run | 4 | `http://c.小胡.icu/api.php/provide/vod` |
| caiji.kuyun98.com | 已撤回 | 0 | FAIL | 0/3 | not_run | 4 | `http://caiji.kuyun98.com/inc/apidown.php` |
| 秒播资源 | 已撤回 | 0 | FAIL | 0/3 | not_run | 4 | `http://caiji.mb77.vip/inc/api.php` |
| caiji.nxflv.com | 已撤回 | 0 | FAIL | 0/3 | not_run | 4 | `http://caiji.nxflv.com/api.php/provide/vod` |
| 209 资源 | 已撤回 | 0 | FAIL | 0/3 | not_run | 4 | `http://cj.1156zy.com/inc/api.php` |
| 33uu资源 | 已撤回 | 0 | FAIL | 0/3 | not_run | 4 | `http://cj.1156zy.net/inc/api.php` |
| 123 资源 | 已撤回 | 0 | FAIL | 0/3 | not_run | 4 | `http://cj.123ku2.com:12315/inc/api.php` |
| 1186资源 | 已撤回 | 0 | FAIL | 0/3 | not_run | 4 | `http://cj.1886zy.co/inc/api.php` |
| 八戒资源 | 已撤回 | 0 | FAIL | 0/3 | not_run | 4 | `http://cj.bajiecaiji.com/inc/api.php` |
| cj.bajiecaiji.com | 已撤回 | 0 | FAIL | 0/3 | not_run | 4 | `http://cj.bajiecaiji.com/inc/apijson_vod.php` |
| cj.baozi66.top | 已撤回 | 0 | FAIL | 0/3 | not_run | 4 | `http://cj.baozi66.top:66/api.php/provide/vod` |
| cj.leduocaiji.com | 已撤回 | 0 | FAIL | 0/3 | not_run | 4 | `http://cj.leduocaiji.com/inc/api.php` |
| OK 资源 | 已撤回 | 0 | FAIL | 0/3 | not_run | 4 | `http://cj.okzy.tv/inc/api.php` |
| cj.okzy.tv | 已撤回 | 0 | FAIL | 0/3 | not_run | 4 | `http://cj.okzy.tv/inc/apidown.php` |
| 新浪资源 | 已撤回 | 0 | FAIL | 0/3 | not_run | 4 | `http://cj.xinlangzy.com/api.php/provide/vod` |
| 永久资源 | 已撤回 | 0 | FAIL | 0/3 | not_run | 4 | `http://cj.yongjiuzyw.com/inc/api.php` |
| 狼少年 | 已撤回 | 0 | FAIL | 0/3 | not_run | 4 | `http://cjmygzy.com/inc/api.php` |
| eh.tvzy.cc | 已撤回 | 0 | FAIL | 0/3 | not_run | 4 | `http://eh.tvzy.cc/api.php/provide/vod` |
| 极速官采 | 已撤回 | 0 | FAIL | 0/3 | not_run | 4 | `http://gc.zhuijuba.vip/api.php/provide/vod` |
| hszy.vip | 已撤回 | 0 | FAIL | 0/3 | not_run | 4 | `http://hszy.vip/api.php/provide/vod` |
| i.ledu8.cn | 已撤回 | 0 | FAIL | 0/3 | not_run | 4 | `http://i.ledu8.cn/api.php/provide/vod` |
| id190.tpddns.cn | 已撤回 | 0 | FAIL | 0/3 | not_run | 4 | `http://id190.tpddns.cn:81/mogai_api.php/provide/vod` |
| jx4.xyui.top | 已撤回 | 0 | FAIL | 0/3 | not_run | 4 | `http://jx4.xyui.top:7001/api.php/provide/vod` |
| lb.gbxy.net.cn | 已撤回 | 0 | FAIL | 0/3 | not_run | 4 | `http://lb.gbxy.net.cn/api.php/provide/vod` |
