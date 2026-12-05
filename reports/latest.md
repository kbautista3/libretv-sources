# LibreTV 点播源猎手（仿 lx-hunter v2.1）检测报告

- **生成时间 (UTC)**：`2026-12-05T03:44:19.264922+00:00`
- **候选池总数**：`380`（L1 目录通过 `100` / L2 真实搜索通过 `78` / L3 播放流通过 `33`）
- **本次输出有效订阅源**：`62` 个（按质量分降序，上限 100）
- **搜索测试词**：`我的有罪之人、向往的冒险、凡人`
- **上游发现统计**：Feeds 成功 `32/32`（提取 `1208` 条，哈希去重跳过 `0`）；GitHub 仓库扫描 `12` 个（状态 `ok`，抓取文件 `65` 个，提取 `428` 条）

## 1. 状态变动摘要（连续 3 轮失败宽限机制）

- **新增入库**：`0` 个（无）
- **宽限保留（单次抖动未满 3 轮）**：`6` 个（量子直连(streak=1)、爱奇艺资源(streak=1)、金鹰云播(streak=1)、如意资源(streak=1)、量子资源(streak=1)、如意资源(streak=1)）
- **连续失败满 3 轮自动撤回**：`0` 个（无）

## 2. 当前订阅有效源列表（按质量分排序）

| 排名 | 名称 | 质量分 | L1延迟 | L2搜索命中 | L3流校验 | 连续失败 | 接口地址 |
|---:|---|---:|---:|---:|---|---:|---|
| 1 | IK | 100 | 89ms | 3/3 | m3u8+ts_0x47 | 0 | `https://ikunzyapi.com/api.php/provide/vod/from/ikm3u8` |
| 2 | iKun资源 | 100 | 91ms | 3/3 | m3u8+ts_0x47 | 0 | `https://ikunzyapi.com/api.php/provide/vod` |
| 3 | 爱坤影视 | 100 | 163ms | 3/3 | m3u8+ts_0x47 | 0 | `https://ikunzyapi.com/api.php/provide/vod/from/ikm3u8/at/json` |
| 4 | 360资源站 | 100 | 197ms | 3/3 | m3u8+aes_seg(16384B) | 0 | `https://360zyzz.com/api.php/provide/vod` |
| 5 | 魔都动漫 | 100 | 498ms | 3/3 | m3u8+ts_0x47 | 0 | `https://caiji.moduapi.cc/api.php/provide/vod` |
| 6 | 魔都资源 | 95 | 653ms | 3/3 | m3u8+ts_0x47 | 0 | `https://www.mdzyapi.com/api.php/provide/vod` |
| 7 | 魔都影视 | 95 | 1083ms | 3/3 | m3u8+ts_0x47 | 0 | `https://www.moduzy.com/api.php/provide/vod` |
| 8 | 360采集 | 90 | 1262ms | 3/3 | m3u8+aes_seg(16384B) | 0 | `https://360zy.com/api.php/provide/vod` |
| 9 | iqiyi资源 | 90 | 1577ms | 3/3 | m3u8+jpg_ts_disguise | 0 | `https://www.iqiyizyapi.com/api.php/provide/vod` |
| 10 | 金鹰M3U8 | 88 | 41ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `http://jyzyapi.com/provide/vod/from/jinyingm3u8` |
| 11 | 金鹰资源 | 88 | 42ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://jyzyapi.com/api.php/provide/vod` |
| 12 | 金鹰资源3 | 88 | 44ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://jyzyapi.com/provide/vod/from/jinyingm3u8/at/json` |
| 13 | 非凡采集 | 88 | 71ms | 2/3 | m3u8+ts_0x47 | 0 | `http://ffzy.tv/api.php/provide/vod` |
| 14 | 非凡二月红 | 88 | 100ms | 2/3 | m3u8+ts_0x47 | 0 | `http://ffzy5.tv/api.php/provide/vod` |
| 15 | 红牛采集 | 88 | 100ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://www.hongniuzy2.com/api.php/provide/vod` |
| 16 | 金鹰影视 | 88 | 103ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://jyzyapi.com/provide/vod` |
| 17 | 无广非凡线 | 88 | 106ms | 2/3 | m3u8+ts_0x47 | 0 | `https://yonghu.ffzyapi8.com/api.php/provide/vod/from/ffm3u8/at/json` |
| 18 | 红牛资源3 | 88 | 131ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://www.hongniuzy3.com/api.php/provide/vod` |
| 19 | 金鹰HTTP | 88 | 167ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `http://jinyingzy.com/provide/vod` |
| 20 | 金鹰点播 | 88 | 185ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://jinyingzy.com/api.php/provide/vod` |
| 21 | ext | 88 | 189ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://www.hongniuzy2.com/api.php/provide/vod/from/hnm3u8` |
| 22 | 红牛M3U8 | 88 | 213ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `http://hongniuzy2.com/api.php/provide/vod/from/hnm3u8` |
| 23 | 红牛资源站 | 88 | 265ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `http://hongniuzy2.com/api.php/provide/vod` |
| 24 | 樱花资源 | 88 | 315ms | 2/3 | m3u8+ts_0x47 | 0 | `https://yhzy.cc/api.php/provide/vod` |
| 25 | 猫眼资源com | 88 | 322ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://maoyanzy.com/api.php/provide/vod` |
| 26 | 猫眼资源top | 83 | 689ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://api.maoyanapi.top/api.php/provide/vod` |
| 27 | 大众资源 | 77 | 109ms | 1/3 | m3u8+aes_seg(16384B) | 0 | `https://cdn.dzzyapi.com/api.php/provide/vod` |
| 28 | 淘片资源mc10 | 77 | 200ms | 1/3 | m3u8+ts_0x47 | 0 | `https://taopianapi.com/cjapi/mc10/vod/json.html` |
| 29 | 淘片资源mc | 77 | 234ms | 1/3 | m3u8+ts_0x47 | 0 | `https://taopianapi.com/cjapi/mc/vod/json.html` |
| 30 | 电影天堂 | 75 | 164ms | 3/3 | play_HTTP403 | 0 | `http://caiji.dyttzyapi.com/api.php/provide/vod` |
| 31 | 天堂资源 | 75 | 225ms | 3/3 | play_HTTP403 | 0 | `https://api.dyttcj.com/api.php/provide/vod` |
| 32 | 非凡资源HTTPS | 73 | 2735ms | 2/3 | m3u8+ts_0x47 | 0 | `https://ffzy5.tv/api.php/provide/vod` |
| 33 | 非凡影视 | 73 | 5120ms | 2/3 | m3u8+ts_0x47 | 0 | `https://cj.ffzyapi.com/api.php/provide/vod` |
| 34 | 非凡API | 73 | 5481ms | 2/3 | m3u8+ts_0x47 | 0 | `https://api.ffzyapi.com/api.php/provide/vod` |
| 35 | 非凡资源 | 73 | 5550ms | 2/3 | m3u8+ts_0x47 | 0 | `http://cj.ffzyapi.com/api.php/provide/vod` |
| 36 | 优质资源 | 70 | 501ms | 3/3 | play_HTTP403 | 0 | `https://api.yzzy-api.com/inc/apijson.php` |
| 37 | 优质资源 | 70 | 532ms | 3/3 | play_HTTP403 | 0 | `https://api.yyzy-tv.vip/inc/apijson.php` |
| 38 | 高清2K | 70 | 561ms | 3/3 | play_HTTP403 | 0 | `https://api.1080zyku.com/inc/apijson.php` |
| 39 | 量子資源 | 70 | 745ms | 3/3 | play_HTTP404 | 0 | `http://cj.lziapi.com/api.php/provide/vod/from/lzm3u8` |
| 40 | 麒麟资源 | 70 | 940ms | 3/3 | play_HTTP403 | 0 | `https://www.qlys.cc/api.php/provide/vod` |
| 41 | 艾旦影视 | 70 | 976ms | 3/3 | play_HTTP403 | 0 | `https://lovedan.net/api.php/provide/vod` |
| 42 | 艾旦影视 | 70 | 995ms | 3/3 | play_HTTP403 | 0 | `http://lovedan.net/api.php/provide/vod` |
| 43 | 量子资源 | 70 | 1122ms | 3/3 | play_HTTP404 | 0 | `https://lzizy1.com/api.php/provide/vod` |
| 44 | 巨量资源 | 65 | 1332ms | 3/3 | play_HTTP403 | 0 | `https://api.juliang.live/api/provide/vod` |
| 45 | 无尽资源me | 63 | 83ms | 2/3 | play_HTTP403 | 0 | `https://api.wujinapi.me/api.php/provide/vod` |
| 46 | wujinapi无尽 | 63 | 105ms | 2/3 | play_HTTP403 | 0 | `https://api.wujinapi.cc/api.php/provide/vod` |
| 47 | U酷影视 | 63 | 120ms | 2/3 | play_HTTP403 | 0 | `https://api.ukuapi88.com/api.php/provide/vod` |
| 48 | 无尽影视 | 63 | 132ms | 2/3 | play_HTTP403 | 0 | `https://api.wujinapi.com/api.php/provide/vod` |
| 49 | 百度采集 | 63 | 172ms | 2/3 | play_HTTP403 | 0 | `https://api.apibdzy.com/api.php/provide/vod` |
| 50 | U酷资源 | 63 | 178ms | 2/3 | play_HTTP403 | 0 | `https://api.ukuapi.com/api.php/provide/vod` |
| 51 | 无尽资源3 | 63 | 179ms | 2/3 | play_HTTP403 | 0 | `https://api.wujinapi.net/api.php/provide/vod` |
| 52 | 暴风资源 | 63 | 308ms | 2/3 | play_HTTP404 | 0 | `https://bfzy2.tv/api.php/provide/vod` |
| 53 | 非凡资源 | 52 | 77ms | 1/3 | play_HTTP403 | 0 | `http://ffzy1.tv/api.php/provide/vod` |
| 54 | 暴风采集 | 52 | 476ms | 1/3 | play_HTTP404 | 0 | `https://bfzyapi.com/api.php/provide/vod` |
| 55 | 量子资源 | 48 | 9602ms | 2/3 | play_HTTP404 | 0 | `http://cj.lziapi.com/api.php/provide/vod` |
| 56 | 暴风影音 | 42 | 1517ms | 1/3 | play_HTTP404 | 0 | `https://app.bfzyapi.com/api.php/provide/vod` |
| 57 | 爱奇艺资源 | 65 | 2140ms | 3/3 | seg_invalid(unknown_magic:1f8b0800) | 1 | `https://iqiyizyapi.com/api.php/provide/vod` |
| 58 | 金鹰云播 | 63 | 54ms | 2/3 | not_m3u8(bad_ct:text/html) | 1 | `https://jyzyapi.com/provide/vod/from/jinyingyun/at/json` |
| 59 | 如意资源 | 10 | 0ms | 0/3 | not_run | 1 | `http://cj.rycjapi.com/api.php/provide/vod` |
| 60 | 量子资源 | 10 | 0ms | 0/3 | not_run | 1 | `https://cj.lzcaiji.com/api.php/provide/vod` |
| 61 | 量子直连 | 10 | 0ms | 0/3 | not_run | 1 | `https://cj.lziapi.com/api.php/provide/vod` |
| 62 | 如意资源 | 10 | 0ms | 0/3 | not_run | 1 | `https://cj.rycjapi.com/api.php/provide/vod` |

## 3. 未入选 / 失效候选源诊断明细（Top 80）

| 名称 | 状态 | 质量分 | L1 | L2搜索 | L3流校验 | 连续失败 | 接口地址 |
|---|---|---:|---|---|---|---|---|
| 光速资源 | 已撤回 | 63 | OK(141ms) | 2/3 | play_RemoteDisconnected | 6 | `http://api.guangsuapi.com/api.php/provide/vod/from/gsm3u8` |
| TV-新浪资源 | 已撤回 | 63 | OK(167ms) | 2/3 | play_RemoteDisconnected | 6 | `http://api.xinlangapi.com/xinlangapi.php/provide/vod` |
| 光速资源 | 已撤回 | 63 | OK(97ms) | 2/3 | play_RemoteDisconnected | 6 | `https://api.guangsuapi.com/api.php/provide/vod` |
| ext | 已撤回 | 63 | OK(50ms) | 2/3 | play_RemoteDisconnected | 6 | `https://api.guangsuapi.com/api.php/provide/vod/from/gsm3u8` |
| 新浪资源 | 已撤回 | 63 | OK(207ms) | 2/3 | play_RemoteDisconnected | 6 | `https://api.xinlangapi.com/xinlangapi.php/provide/vod` |
| 火狐采集 | 已撤回 | 63 | OK(134ms) | 2/3 | play_RemoteDisconnected | 7 | `https://hhzyapi.com/api.php/provide/vod` |
| ext | 已撤回 | 63 | OK(236ms) | 2/3 | play_RemoteDisconnected | 6 | `https://hhzyapi.com/api.php/provide/vod/from/hhm3u8` |
| 豪华采集 | 已撤回 | 63 | OK(287ms) | 2/3 | play_RemoteDisconnected | 6 | `https://hhzyapi.com/api.php/provide/vod/from/hhm3u8/at/json` |
| 虎牙资源站 | 已撤回 | 63 | OK(370ms) | 2/3 | play_RemoteDisconnected | 6 | `https://huyazy.net/api.php/provide/vod` |
| 极速采集 | 已撤回 | 63 | OK(108ms) | 2/3 | play_RemoteDisconnected | 7 | `https://jszyapi.com/api.php/provide/vod` |
| ext | 已撤回 | 63 | OK(103ms) | 2/3 | play_RemoteDisconnected | 6 | `https://jszyapi.com/api.php/provide/vod/from/jsm3u8` |
| 速播资源 | 已撤回 | 63 | OK(447ms) | 2/3 | play_RemoteDisconnected | 6 | `https://subocaiji.com/api.php/provide/vod` |
| ext | 已撤回 | 63 | OK(426ms) | 2/3 | play_RemoteDisconnected | 6 | `https://subocaiji.com/api.php/provide/vod/from/subm3u8` |
| 虎牙资源 | 已撤回 | 63 | OK(47ms) | 2/3 | play_RemoteDisconnected | 6 | `https://www.huyaapi.com/api.php/provide/vod` |
| 虎牙资源 | 已撤回 | 63 | OK(302ms) | 2/3 | play_RemoteDisconnected | 6 | `https://www.huyaapi.com/api.php/provide/vod/at/json` |
| 虎牙采集 | 已撤回 | 63 | OK(125ms) | 2/3 | play_RemoteDisconnected | 7 | `https://www.huyaapi.com/api.php/provide/vod/from/hym3u8` |
| ext | 已撤回 | 58 | OK(637ms) | 2/3 | play_RemoteDisconnected | 6 | `https://api.xinlangapi.com/xinlangapi.php/provide/vod/from/xlm3u8` |
| 豪华资源 | 已撤回 | 58 | OK(622ms) | 2/3 | play_RemoteDisconnected | 6 | `https://haohuazy.com/api.php/provide/vod` |
| 速播采集 | 已撤回 | 58 | OK(722ms) | 2/3 | play_RemoteDisconnected | 6 | `https://subocj.com/api.php/provide/vod` |
| 速播资源站 | 已撤回 | 58 | OK(577ms) | 2/3 | play_RemoteDisconnected | 6 | `https://www.suboziyuan.net/api.php/provide/vod` |
| 建安资源站 | 已撤回 | 40 | OK(330ms) | 0/3 | fake_unfiltered_search | 6 | `http://154.219.117.232:9981/jacloudapi.php/provide/vod` |
| sdzyapi.com | 已撤回 | 40 | OK(122ms) | 0/3 | search_non_json | 6 | `http://sdzyapi.com/api.php/provide/vod` |
| 天涯资源 | 已撤回 | 40 | OK(222ms) | 0/3 | search_non_json | 7 | `http://tyyszy.com/api.php/provide/vod` |
| 最大资源站 | 已撤回 | 40 | OK(135ms) | 0/3 | fake_unfiltered_search | 6 | `http://zuidazy.me/api.php/provide/vod` |
| 1080资源库 | 已撤回 | 40 | OK(400ms) | 0/3 | fake_unfiltered_search | 6 | `https://api.1080zyku.com/inc/api_mac10.php` |
| 牛牛资源 | 已撤回 | 40 | OK(184ms) | 0/3 | search_non_json | 6 | `https://api.niuniuzy.me/api.php/provide/vod` |
| OK资源 | 已撤回 | 40 | OK(183ms) | 0/3 | search_non_json | 6 | `https://api.okzyw.net/api.php/provide/vod` |
| 无水印资源网采集接口 | 已撤回 | 40 | OK(172ms) | 0/3 | search_non_json | 6 | `https://api.wsyzy.net/api.php/provide/vod` |
| 最大资源 | 已撤回 | 40 | OK(89ms) | 0/3 | fake_unfiltered_search | 6 | `https://api.zuidapi.com/api.php/provide/vod` |
| 快车资源 | 已撤回 | 40 | OK(173ms) | 0/3 | search_non_json | 6 | `https://caiji.kuaichezy.org/api.php/provide/vod` |
| 鸭鸭资源 | 已撤回 | 40 | OK(199ms) | 0/3 | search_non_json | 6 | `https://cj.yayazy.net/api.php/provide/vod` |
| 樱花动漫 | 已撤回 | 40 | OK(336ms) | 0/3 | search_HTTP403 | 6 | `https://m3u8.apiyhzy.com/api.php/provide/vod` |
| 闪电资源 | 已撤回 | 40 | OK(199ms) | 0/3 | search_non_json | 6 | `https://sdzyapi.com/api.php/provide/vod` |
| 索尼采集 | 已撤回 | 40 | OK(123ms) | 0/3 | search_non_json | 7 | `https://suoniapi.com/api.php/provide/vod` |
| 索尼资源 | 已撤回 | 40 | OK(100ms) | 0/3 | search_non_json | 7 | `https://suoniapi.com/api.php/provide/vod/from/snm3u8` |
| 索尼采集站 | 已撤回 | 40 | OK(169ms) | 0/3 | search_non_json | 6 | `https://suonizy.net/api.php/provide/vod` |
| 天涯影视 | 已撤回 | 40 | OK(150ms) | 0/3 | search_non_json | 6 | `https://tyyszy.com/api.php/provide/vod` |
| 天涯影视 | 已撤回 | 40 | OK(235ms) | 0/3 | search_non_json | 6 | `https://tyyszyapi.com/api.php/provide/vod` |
| 闪电资源 | 已撤回 | 40 | OK(173ms) | 0/3 | search_non_json | 6 | `https://xsd.sdzyapi.com/api.php/provide/vod` |
| 最大点播 | 已撤回 | 40 | OK(174ms) | 0/3 | fake_unfiltered_search | 6 | `https://zuidazy.me/api.php/provide/vod` |
| 茅台资源 | 已撤回 | 25 | OK(3412ms) | 0/3 | code=1002 | 6 | `https://caiji.maotaizy.cc/api.php/provide/vod` |
| 茅台资源站 | 已撤回 | 25 | OK(4345ms) | 0/3 | code=1002 | 6 | `https://mtzy5.com/api.php/provide/vod` |
| 0hzy.cn | 已撤回 | 0 | FAIL | 0/3 | not_run | 6 | `http://0hzy.cn:9990/api.php/provide/vod` |
| 119.29.1.173 | 已撤回 | 0 | FAIL | 0/3 | not_run | 6 | `http://119.29.1.173/api.php/provide/vod` |
| 125.62.68.228 | 已撤回 | 0 | FAIL | 0/3 | not_run | 6 | `http://125.62.68.228/inc/api.php` |
| 175.178.7.35 | 已撤回 | 0 | FAIL | 0/3 | not_run | 6 | `http://175.178.7.35:2020/api.php/provide/vod` |
| 204240.top | 已撤回 | 0 | FAIL | 0/3 | not_run | 6 | `http://204240.top:8899/api.php/provide/vod` |
| 2345.tgzy.cc | 已撤回 | 0 | FAIL | 0/3 | not_run | 6 | `http://2345.tgzy.cc/api.php/provide/vod` |
| 360.tgzy.cc | 已撤回 | 0 | FAIL | 0/3 | not_run | 6 | `http://360.tgzy.cc/api.php/provide/vod` |
| 小蜻蜓 | 已撤回 | 0 | FAIL | 0/3 | not_run | 6 | `http://3ketv.com/api.php/provide/vod` |
| 43.135.75.180 | 已撤回 | 0 | FAIL | 0/3 | not_run | 6 | `http://43.135.75.180:9999/api.php/provide/vod` |
| 45.125.46.41 | 已撤回 | 0 | FAIL | 0/3 | not_run | 6 | `http://45.125.46.41:4433/api.php/provide/vod` |
| 47.102.85.40 | 已撤回 | 0 | FAIL | 0/3 | not_run | 6 | `http://47.102.85.40/api.php/provide/vod` |
| 49.235.107.145 | 已撤回 | 0 | FAIL | 0/3 | not_run | 6 | `http://49.235.107.145:81/api.php/provide/vod` |
| 4kdog.tk | 已撤回 | 0 | FAIL | 0/3 | not_run | 6 | `http://4kdog.tk/api.php/provide/vod` |
| 82.156.186.35 | 已撤回 | 0 | FAIL | 0/3 | not_run | 6 | `http://82.156.186.35:5678/api.php/provide/vod` |
| 99zy.pw | 已撤回 | 0 | FAIL | 0/3 | not_run | 6 | `http://99zy.pw/api.php/provide/vod` |
| aliys.cn | 已撤回 | 0 | FAIL | 0/3 | not_run | 6 | `http://aliys.cn:90/api.php/provide/vod` |
| anltv.cn | 已撤回 | 0 | FAIL | 0/3 | not_run | 6 | `http://anltv.cn/api.php/provide/vod` |
| api.11bat.com | 已撤回 | 0 | FAIL | 0/3 | not_run | 6 | `http://api.11bat.com/api.php/provide/vod` |
| 独播库 | 已撤回 | 0 | FAIL | 0/3 | not_run | 6 | `http://api.dbyunzy.com/api.php/provide/vod` |
| api.iixxzyapi.com | 已撤回 | 0 | FAIL | 0/3 | not_run | 6 | `http://api.iixxzyapi.com/inc/api.php` |
| 酷播资源 | 已撤回 | 0 | FAIL | 0/3 | not_run | 6 | `http://api.kbzyapi.com/inc/api.php` |
| 乐多资源网 | 已撤回 | 0 | FAIL | 0/3 | not_run | 6 | `http://api.leduozy.com/inc/api.php` |
| 麻雀资源 | 已撤回 | 0 | FAIL | 0/3 | not_run | 6 | `http://api.maquezy.com/inc/api.php` |
| api.nguonphim.tv | 已撤回 | 0 | FAIL | 0/3 | not_run | 6 | `http://api.nguonphim.tv/api.php/provide/vod` |
| 最新资源 | 已撤回 | 0 | FAIL | 0/3 | not_run | 6 | `http://api.zuixinapi.com/inc/api.php` |
| app.7en7.com | 已撤回 | 0 | FAIL | 0/3 | not_run | 6 | `http://app.7en7.com/api.php/provide/vod` |
| 畅视影视 | 已撤回 | 0 | FAIL | 0/3 | not_run | 6 | `http://app.reboju.net/api.php/provide/vod` |
| appimg.ssxmall.cn | 已撤回 | 0 | FAIL | 0/3 | not_run | 6 | `http://appimg.ssxmall.cn/api.php/provide/vod` |
| 小胡资源 | 已撤回 | 0 | FAIL | 0/3 | not_run | 7 | `http://c.xiaohu.icu/api.php/provide/vod` |
| 小胡资源 | 已撤回 | 0 | FAIL | 0/3 | not_run | 7 | `http://c.小胡.icu/api.php/provide/vod` |
| caiji.kuyun98.com | 已撤回 | 0 | FAIL | 0/3 | not_run | 6 | `http://caiji.kuyun98.com/inc/apidown.php` |
| 秒播资源 | 已撤回 | 0 | FAIL | 0/3 | not_run | 6 | `http://caiji.mb77.vip/inc/api.php` |
| caiji.nxflv.com | 已撤回 | 0 | FAIL | 0/3 | not_run | 6 | `http://caiji.nxflv.com/api.php/provide/vod` |
| 209 资源 | 已撤回 | 0 | FAIL | 0/3 | not_run | 6 | `http://cj.1156zy.com/inc/api.php` |
| 33uu资源 | 已撤回 | 0 | FAIL | 0/3 | not_run | 6 | `http://cj.1156zy.net/inc/api.php` |
| 123 资源 | 已撤回 | 0 | FAIL | 0/3 | not_run | 6 | `http://cj.123ku2.com:12315/inc/api.php` |
| 1186资源 | 已撤回 | 0 | FAIL | 0/3 | not_run | 6 | `http://cj.1886zy.co/inc/api.php` |
| 八戒资源 | 已撤回 | 0 | FAIL | 0/3 | not_run | 6 | `http://cj.bajiecaiji.com/inc/api.php` |
