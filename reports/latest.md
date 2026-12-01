# LibreTV 点播源猎手（仿 lx-hunter v2.1）检测报告

- **生成时间 (UTC)**：`2026-12-01T11:06:07.602329+00:00`
- **候选池总数**：`379`（L1 目录通过 `102` / L2 真实搜索通过 `80` / L3 播放流通过 `35`）
- **本次输出有效订阅源**：`61` 个（按质量分降序，上限 100）
- **搜索测试词**：`我的有罪之人、向往的冒险、凡人`
- **上游发现统计**：Feeds 成功 `32/32`（提取 `1215` 条，哈希去重跳过 `0`）；GitHub 仓库扫描 `12` 个（状态 `ok`，抓取文件 `65` 个，提取 `467` 条）

## 1. 状态变动摘要（连续 3 轮失败宽限机制）

- **新增入库**：`7` 个（高清2K、优质资源、天堂资源、巨量资源、暴风资源、优质资源、麒麟资源）
- **宽限保留（单次抖动未满 3 轮）**：`2` 个（淘片资源mc10(streak=1)、淘片资源mc(streak=1)）
- **连续失败满 3 轮自动撤回**：`6` 个（虎牙采集、极速采集、火狐采集、天涯资源、索尼采集、索尼资源）

## 2. 当前订阅有效源列表（按质量分排序）

| 排名 | 名称 | 质量分 | L1延迟 | L2搜索命中 | L3流校验 | 连续失败 | 接口地址 |
|---:|---|---:|---:|---:|---|---:|---|
| 1 | IK | 100 | 217ms | 3/3 | m3u8+ts_0x47 | 0 | `https://ikunzyapi.com/api.php/provide/vod/from/ikm3u8` |
| 2 | 魔都资源 | 100 | 222ms | 3/3 | m3u8+ts_0x47 | 0 | `https://www.mdzyapi.com/api.php/provide/vod` |
| 3 | 360资源站 | 100 | 270ms | 3/3 | m3u8+aes_seg(16384B) | 0 | `https://360zyzz.com/api.php/provide/vod` |
| 4 | iKun资源 | 100 | 273ms | 3/3 | m3u8+ts_0x47 | 0 | `https://ikunzyapi.com/api.php/provide/vod` |
| 5 | 魔都动漫 | 100 | 316ms | 3/3 | m3u8+ts_0x47 | 0 | `https://caiji.moduapi.cc/api.php/provide/vod` |
| 6 | 爱坤影视 | 100 | 354ms | 3/3 | m3u8+ts_0x47 | 0 | `https://ikunzyapi.com/api.php/provide/vod/from/ikm3u8/at/json` |
| 7 | 如意资源 | 95 | 607ms | 3/3 | m3u8+ts_0x47 | 0 | `http://cj.rycjapi.com/api.php/provide/vod` |
| 8 | 魔都影视 | 90 | 1371ms | 3/3 | m3u8+ts_0x47 | 0 | `https://www.moduzy.com/api.php/provide/vod` |
| 9 | 360采集 | 90 | 1910ms | 3/3 | m3u8+aes_seg(16384B) | 0 | `https://360zy.com/api.php/provide/vod` |
| 10 | 如意资源 | 90 | 2118ms | 3/3 | m3u8+ts_0x47 | 0 | `https://cj.rycjapi.com/api.php/provide/vod` |
| 11 | 金鹰资源 | 88 | 40ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://jyzyapi.com/api.php/provide/vod` |
| 12 | 金鹰影视 | 88 | 105ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://jyzyapi.com/provide/vod` |
| 13 | 金鹰资源3 | 88 | 108ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://jyzyapi.com/provide/vod/from/jinyingm3u8/at/json` |
| 14 | 金鹰M3U8 | 88 | 114ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `http://jyzyapi.com/provide/vod/from/jinyingm3u8` |
| 15 | 红牛M3U8 | 88 | 141ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `http://hongniuzy2.com/api.php/provide/vod/from/hnm3u8` |
| 16 | 非凡二月红 | 88 | 149ms | 2/3 | m3u8+ts_0x47 | 0 | `http://ffzy5.tv/api.php/provide/vod` |
| 17 | 非凡资源 | 88 | 150ms | 2/3 | m3u8+ts_0x47 | 0 | `http://ffzy1.tv/api.php/provide/vod` |
| 18 | 金鹰HTTP | 88 | 182ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `http://jinyingzy.com/provide/vod` |
| 19 | ext | 88 | 216ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://www.hongniuzy2.com/api.php/provide/vod/from/hnm3u8` |
| 20 | 红牛资源站 | 88 | 253ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `http://hongniuzy2.com/api.php/provide/vod` |
| 21 | 无广非凡线 | 88 | 255ms | 2/3 | m3u8+ts_0x47 | 0 | `https://yonghu.ffzyapi8.com/api.php/provide/vod/from/ffm3u8/at/json` |
| 22 | 红牛资源3 | 88 | 276ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://www.hongniuzy3.com/api.php/provide/vod` |
| 23 | 红牛采集 | 88 | 309ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://www.hongniuzy2.com/api.php/provide/vod` |
| 24 | 樱花资源 | 88 | 310ms | 2/3 | m3u8+ts_0x47 | 0 | `https://yhzy.cc/api.php/provide/vod` |
| 25 | 金鹰点播 | 88 | 355ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://jinyingzy.com/api.php/provide/vod` |
| 26 | 猫眼资源com | 88 | 410ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://maoyanzy.com/api.php/provide/vod` |
| 27 | iqiyi资源 | 85 | 4154ms | 3/3 | m3u8+jpg_ts_disguise | 0 | `https://www.iqiyizyapi.com/api.php/provide/vod` |
| 28 | 爱奇艺资源 | 85 | 4229ms | 3/3 | m3u8+jpg_ts_disguise | 0 | `https://iqiyizyapi.com/api.php/provide/vod` |
| 29 | 非凡采集 | 83 | 597ms | 2/3 | m3u8+ts_0x47 | 0 | `http://ffzy.tv/api.php/provide/vod` |
| 30 | 非凡影视 | 83 | 612ms | 2/3 | m3u8+ts_0x47 | 0 | `https://cj.ffzyapi.com/api.php/provide/vod` |
| 31 | 非凡资源HTTPS | 83 | 860ms | 2/3 | m3u8+ts_0x47 | 0 | `https://ffzy5.tv/api.php/provide/vod` |
| 32 | 猫眼资源top | 83 | 891ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://api.maoyanapi.top/api.php/provide/vod` |
| 33 | 非凡资源 | 78 | 1643ms | 2/3 | m3u8+ts_0x47 | 0 | `http://cj.ffzyapi.com/api.php/provide/vod` |
| 34 | 非凡API | 78 | 1774ms | 2/3 | m3u8+ts_0x47 | 0 | `https://api.ffzyapi.com/api.php/provide/vod` |
| 35 | 大众资源 | 77 | 212ms | 1/3 | m3u8+aes_seg(16384B) | 0 | `https://cdn.dzzyapi.com/api.php/provide/vod` |
| 36 | 电影天堂 | 75 | 342ms | 3/3 | play_HTTP403 | 0 | `http://caiji.dyttzyapi.com/api.php/provide/vod` |
| 37 | 天堂资源 | 75 | 363ms | 3/3 | play_HTTP403 | 0 | `https://api.dyttcj.com/api.php/provide/vod` |
| 38 | 优质资源 | 75 | 373ms | 3/3 | play_HTTP403 | 0 | `https://api.yyzy-tv.vip/inc/apijson.php` |
| 39 | 高清2K | 75 | 437ms | 3/3 | play_HTTP403 | 0 | `https://api.1080zyku.com/inc/apijson.php` |
| 40 | 量子资源 | 75 | 471ms | 3/3 | play_HTTP404 | 0 | `https://lzizy1.com/api.php/provide/vod` |
| 41 | 优质资源 | 70 | 590ms | 3/3 | play_HTTP403 | 0 | `https://api.yzzy-api.com/inc/apijson.php` |
| 42 | 艾旦影视 | 70 | 657ms | 3/3 | play_HTTP403 | 0 | `http://lovedan.net/api.php/provide/vod` |
| 43 | 量子資源 | 70 | 717ms | 3/3 | play_HTTP404 | 0 | `http://cj.lziapi.com/api.php/provide/vod/from/lzm3u8` |
| 44 | 艾旦影视 | 70 | 726ms | 3/3 | play_HTTP403 | 0 | `https://lovedan.net/api.php/provide/vod` |
| 45 | 量子资源 | 70 | 1049ms | 3/3 | play_HTTP404 | 0 | `https://cj.lzcaiji.com/api.php/provide/vod` |
| 46 | 麒麟资源 | 70 | 1097ms | 3/3 | play_HTTP403 | 0 | `https://www.qlys.cc/api.php/provide/vod` |
| 47 | 巨量资源 | 65 | 1610ms | 3/3 | play_HTTP403 | 0 | `https://api.juliang.live/api/provide/vod` |
| 48 | 量子资源 | 65 | 1855ms | 3/3 | play_HTTP404 | 0 | `http://cj.lziapi.com/api.php/provide/vod` |
| 49 | 量子直连 | 65 | 1920ms | 3/3 | play_HTTP404 | 0 | `https://cj.lziapi.com/api.php/provide/vod` |
| 50 | 无尽资源me | 63 | 63ms | 2/3 | play_HTTP403 | 0 | `https://api.wujinapi.me/api.php/provide/vod` |
| 51 | U酷资源 | 63 | 155ms | 2/3 | play_HTTP403 | 0 | `https://api.ukuapi.com/api.php/provide/vod` |
| 52 | 无尽影视 | 63 | 269ms | 2/3 | play_HTTP403 | 0 | `https://api.wujinapi.com/api.php/provide/vod` |
| 53 | 无尽资源3 | 63 | 273ms | 2/3 | play_HTTP403 | 0 | `https://api.wujinapi.net/api.php/provide/vod` |
| 54 | wujinapi无尽 | 63 | 296ms | 2/3 | play_HTTP403 | 0 | `https://api.wujinapi.cc/api.php/provide/vod` |
| 55 | U酷影视 | 63 | 319ms | 2/3 | play_HTTP403 | 0 | `https://api.ukuapi88.com/api.php/provide/vod` |
| 56 | 百度采集 | 63 | 327ms | 2/3 | play_HTTP403 | 0 | `https://api.apibdzy.com/api.php/provide/vod` |
| 57 | 暴风资源 | 63 | 330ms | 2/3 | play_HTTP404 | 0 | `https://bfzy2.tv/api.php/provide/vod` |
| 58 | 暴风影音 | 58 | 593ms | 2/3 | play_HTTP404 | 0 | `https://app.bfzyapi.com/api.php/provide/vod` |
| 59 | 暴风采集 | 58 | 659ms | 2/3 | play_HTTP404 | 0 | `https://bfzyapi.com/api.php/provide/vod` |
| 60 | 淘片资源mc | 10 | 0ms | 0/3 | not_run | 1 | `https://taopianapi.com/cjapi/mc/vod/json.html` |
| 61 | 淘片资源mc10 | 10 | 0ms | 0/3 | not_run | 1 | `https://taopianapi.com/cjapi/mc10/vod/json.html` |

## 3. 未入选 / 失效候选源诊断明细（Top 80）

| 名称 | 状态 | 质量分 | L1 | L2搜索 | L3流校验 | 连续失败 | 接口地址 |
|---|---|---:|---|---|---|---|---|
| 光速资源 | 未达标 | 63 | OK(144ms) | 2/3 | play_RemoteDisconnected | 2 | `http://api.guangsuapi.com/api.php/provide/vod/from/gsm3u8` |
| TV-新浪资源 | 未达标 | 63 | OK(126ms) | 2/3 | play_RemoteDisconnected | 2 | `http://api.xinlangapi.com/xinlangapi.php/provide/vod` |
| 光速资源 | 未达标 | 63 | OK(128ms) | 2/3 | play_RemoteDisconnected | 2 | `https://api.guangsuapi.com/api.php/provide/vod` |
| ext | 未达标 | 63 | OK(36ms) | 2/3 | play_RemoteDisconnected | 2 | `https://api.guangsuapi.com/api.php/provide/vod/from/gsm3u8` |
| 新浪资源 | 未达标 | 63 | OK(182ms) | 2/3 | play_RemoteDisconnected | 2 | `https://api.xinlangapi.com/xinlangapi.php/provide/vod` |
| 火狐采集 | 已撤回 | 63 | OK(335ms) | 2/3 | play_RemoteDisconnected | 3 | `https://hhzyapi.com/api.php/provide/vod` |
| ext | 未达标 | 63 | OK(279ms) | 2/3 | play_RemoteDisconnected | 2 | `https://hhzyapi.com/api.php/provide/vod/from/hhm3u8` |
| 豪华采集 | 未达标 | 63 | OK(291ms) | 2/3 | play_RemoteDisconnected | 2 | `https://hhzyapi.com/api.php/provide/vod/from/hhm3u8/at/json` |
| 虎牙资源站 | 未达标 | 63 | OK(323ms) | 2/3 | play_RemoteDisconnected | 2 | `https://huyazy.net/api.php/provide/vod` |
| 极速采集 | 已撤回 | 63 | OK(128ms) | 2/3 | play_RemoteDisconnected | 3 | `https://jszyapi.com/api.php/provide/vod` |
| ext | 未达标 | 63 | OK(87ms) | 2/3 | play_RemoteDisconnected | 2 | `https://jszyapi.com/api.php/provide/vod/from/jsm3u8` |
| 金鹰云播 | 未达标 | 63 | OK(35ms) | 2/3 | not_m3u8(bad_ct:text/html) | 2 | `https://jyzyapi.com/provide/vod/from/jinyingyun/at/json` |
| 速播资源 | 未达标 | 63 | OK(467ms) | 2/3 | play_RemoteDisconnected | 2 | `https://subocaiji.com/api.php/provide/vod` |
| ext | 未达标 | 63 | OK(453ms) | 2/3 | play_RemoteDisconnected | 2 | `https://subocaiji.com/api.php/provide/vod/from/subm3u8` |
| 虎牙资源 | 未达标 | 63 | OK(109ms) | 2/3 | play_RemoteDisconnected | 2 | `https://www.huyaapi.com/api.php/provide/vod` |
| 虎牙资源 | 未达标 | 63 | OK(479ms) | 2/3 | play_RemoteDisconnected | 2 | `https://www.huyaapi.com/api.php/provide/vod/at/json` |
| 虎牙采集 | 已撤回 | 63 | OK(152ms) | 2/3 | play_RemoteDisconnected | 3 | `https://www.huyaapi.com/api.php/provide/vod/from/hym3u8` |
| ext | 未达标 | 58 | OK(599ms) | 2/3 | play_RemoteDisconnected | 2 | `https://api.xinlangapi.com/xinlangapi.php/provide/vod/from/xlm3u8` |
| 豪华资源 | 未达标 | 58 | OK(881ms) | 2/3 | play_RemoteDisconnected | 2 | `https://haohuazy.com/api.php/provide/vod` |
| 速播采集 | 未达标 | 58 | OK(1012ms) | 2/3 | play_RemoteDisconnected | 2 | `https://subocj.com/api.php/provide/vod` |
| 速播资源站 | 未达标 | 58 | OK(689ms) | 2/3 | play_RemoteDisconnected | 2 | `https://www.suboziyuan.net/api.php/provide/vod` |
| 建安资源站 | 未达标 | 40 | OK(445ms) | 0/3 | fake_unfiltered_search | 2 | `http://154.219.117.232:9981/jacloudapi.php/provide/vod` |
| sdzyapi.com | 未达标 | 40 | OK(204ms) | 0/3 | search_non_json | 2 | `http://sdzyapi.com/api.php/provide/vod` |
| 天涯资源 | 已撤回 | 40 | OK(191ms) | 0/3 | search_non_json | 3 | `http://tyyszy.com/api.php/provide/vod` |
| 最大资源站 | 未达标 | 40 | OK(211ms) | 0/3 | fake_unfiltered_search | 2 | `http://zuidazy.me/api.php/provide/vod` |
| 牛牛资源 | 未达标 | 40 | OK(180ms) | 0/3 | search_non_json | 2 | `https://api.niuniuzy.me/api.php/provide/vod` |
| OK资源 | 未达标 | 40 | OK(241ms) | 0/3 | search_non_json | 2 | `https://api.okzyw.net/api.php/provide/vod` |
| 无水印资源网采集接口 | 未达标 | 40 | OK(248ms) | 0/3 | search_non_json | 2 | `https://api.wsyzy.net/api.php/provide/vod` |
| 最大资源 | 未达标 | 40 | OK(68ms) | 0/3 | fake_unfiltered_search | 2 | `https://api.zuidapi.com/api.php/provide/vod` |
| 快车资源 | 未达标 | 40 | OK(251ms) | 0/3 | search_non_json | 2 | `https://caiji.kuaichezy.org/api.php/provide/vod` |
| 鸭鸭资源 | 未达标 | 40 | OK(185ms) | 0/3 | search_non_json | 2 | `https://cj.yayazy.net/api.php/provide/vod` |
| 樱花动漫 | 未达标 | 40 | OK(384ms) | 0/3 | search_HTTP403 | 2 | `https://m3u8.apiyhzy.com/api.php/provide/vod` |
| 闪电资源 | 未达标 | 40 | OK(275ms) | 0/3 | search_non_json | 2 | `https://sdzyapi.com/api.php/provide/vod` |
| 索尼采集 | 已撤回 | 40 | OK(78ms) | 0/3 | search_non_json | 3 | `https://suoniapi.com/api.php/provide/vod` |
| 索尼资源 | 已撤回 | 40 | OK(60ms) | 0/3 | search_non_json | 3 | `https://suoniapi.com/api.php/provide/vod/from/snm3u8` |
| 索尼采集站 | 未达标 | 40 | OK(237ms) | 0/3 | search_non_json | 2 | `https://suonizy.net/api.php/provide/vod` |
| 天涯影视 | 未达标 | 40 | OK(175ms) | 0/3 | search_non_json | 2 | `https://tyyszy.com/api.php/provide/vod` |
| 天涯影视 | 未达标 | 40 | OK(211ms) | 0/3 | search_non_json | 2 | `https://tyyszyapi.com/api.php/provide/vod` |
| 闪电资源 | 未达标 | 40 | OK(426ms) | 0/3 | search_non_json | 2 | `https://xsd.sdzyapi.com/api.php/provide/vod` |
| 最大点播 | 未达标 | 40 | OK(213ms) | 0/3 | fake_unfiltered_search | 2 | `https://zuidazy.me/api.php/provide/vod` |
| 1080资源库 | 未达标 | 35 | OK(617ms) | 0/3 | fake_unfiltered_search | 2 | `https://api.1080zyku.com/inc/api_mac10.php` |
| 茅台资源 | 未达标 | 35 | OK(940ms) | 0/3 | code=1002 | 2 | `https://caiji.maotaizy.cc/api.php/provide/vod` |
| 茅台资源站 | 未达标 | 25 | OK(2703ms) | 0/3 | search_HTTP502 | 2 | `https://mtzy5.com/api.php/provide/vod` |
| 0hzy.cn | 未达标 | 0 | FAIL | 0/3 | not_run | 2 | `http://0hzy.cn:9990/api.php/provide/vod` |
| 119.29.1.173 | 未达标 | 0 | FAIL | 0/3 | not_run | 2 | `http://119.29.1.173/api.php/provide/vod` |
| 125.62.68.228 | 未达标 | 0 | FAIL | 0/3 | not_run | 2 | `http://125.62.68.228/inc/api.php` |
| 175.178.7.35 | 未达标 | 0 | FAIL | 0/3 | not_run | 2 | `http://175.178.7.35:2020/api.php/provide/vod` |
| 204240.top | 未达标 | 0 | FAIL | 0/3 | not_run | 2 | `http://204240.top:8899/api.php/provide/vod` |
| 2345.tgzy.cc | 未达标 | 0 | FAIL | 0/3 | not_run | 2 | `http://2345.tgzy.cc/api.php/provide/vod` |
| 360.tgzy.cc | 未达标 | 0 | FAIL | 0/3 | not_run | 2 | `http://360.tgzy.cc/api.php/provide/vod` |
| 小蜻蜓 | 未达标 | 0 | FAIL | 0/3 | not_run | 2 | `http://3ketv.com/api.php/provide/vod` |
| 43.135.75.180 | 未达标 | 0 | FAIL | 0/3 | not_run | 2 | `http://43.135.75.180:9999/api.php/provide/vod` |
| 45.125.46.41 | 未达标 | 0 | FAIL | 0/3 | not_run | 2 | `http://45.125.46.41:4433/api.php/provide/vod` |
| 47.102.85.40 | 未达标 | 0 | FAIL | 0/3 | not_run | 2 | `http://47.102.85.40/api.php/provide/vod` |
| 49.235.107.145 | 未达标 | 0 | FAIL | 0/3 | not_run | 2 | `http://49.235.107.145:81/api.php/provide/vod` |
| 4kdog.tk | 未达标 | 0 | FAIL | 0/3 | not_run | 2 | `http://4kdog.tk/api.php/provide/vod` |
| 82.156.186.35 | 未达标 | 0 | FAIL | 0/3 | not_run | 2 | `http://82.156.186.35:5678/api.php/provide/vod` |
| 99zy.pw | 未达标 | 0 | FAIL | 0/3 | not_run | 2 | `http://99zy.pw/api.php/provide/vod` |
| aliys.cn | 未达标 | 0 | FAIL | 0/3 | not_run | 2 | `http://aliys.cn:90/api.php/provide/vod` |
| anltv.cn | 未达标 | 0 | FAIL | 0/3 | not_run | 2 | `http://anltv.cn/api.php/provide/vod` |
| api.11bat.com | 未达标 | 0 | FAIL | 0/3 | not_run | 2 | `http://api.11bat.com/api.php/provide/vod` |
| 独播库 | 未达标 | 0 | FAIL | 0/3 | not_run | 2 | `http://api.dbyunzy.com/api.php/provide/vod` |
| api.iixxzyapi.com | 未达标 | 0 | FAIL | 0/3 | not_run | 2 | `http://api.iixxzyapi.com/inc/api.php` |
| 酷播资源 | 未达标 | 0 | FAIL | 0/3 | not_run | 2 | `http://api.kbzyapi.com/inc/api.php` |
| 乐多资源网 | 未达标 | 0 | FAIL | 0/3 | not_run | 2 | `http://api.leduozy.com/inc/api.php` |
| 麻雀资源 | 未达标 | 0 | FAIL | 0/3 | not_run | 2 | `http://api.maquezy.com/inc/api.php` |
| api.nguonphim.tv | 未达标 | 0 | FAIL | 0/3 | not_run | 2 | `http://api.nguonphim.tv/api.php/provide/vod` |
| 最新资源 | 未达标 | 0 | FAIL | 0/3 | not_run | 2 | `http://api.zuixinapi.com/inc/api.php` |
| app.7en7.com | 未达标 | 0 | FAIL | 0/3 | not_run | 2 | `http://app.7en7.com/api.php/provide/vod` |
| 畅视影视 | 未达标 | 0 | FAIL | 0/3 | not_run | 2 | `http://app.reboju.net/api.php/provide/vod` |
| appimg.ssxmall.cn | 未达标 | 0 | FAIL | 0/3 | not_run | 2 | `http://appimg.ssxmall.cn/api.php/provide/vod` |
| 小胡资源 | 已撤回 | 0 | FAIL | 0/3 | not_run | 3 | `http://c.xiaohu.icu/api.php/provide/vod` |
| 小胡资源 | 已撤回 | 0 | FAIL | 0/3 | not_run | 3 | `http://c.小胡.icu/api.php/provide/vod` |
| caiji.kuyun98.com | 未达标 | 0 | FAIL | 0/3 | not_run | 2 | `http://caiji.kuyun98.com/inc/apidown.php` |
| 秒播资源 | 未达标 | 0 | FAIL | 0/3 | not_run | 2 | `http://caiji.mb77.vip/inc/api.php` |
| caiji.nxflv.com | 未达标 | 0 | FAIL | 0/3 | not_run | 2 | `http://caiji.nxflv.com/api.php/provide/vod` |
| 209 资源 | 未达标 | 0 | FAIL | 0/3 | not_run | 2 | `http://cj.1156zy.com/inc/api.php` |
| 33uu资源 | 未达标 | 0 | FAIL | 0/3 | not_run | 2 | `http://cj.1156zy.net/inc/api.php` |
| 123 资源 | 未达标 | 0 | FAIL | 0/3 | not_run | 2 | `http://cj.123ku2.com:12315/inc/api.php` |
| 1186资源 | 未达标 | 0 | FAIL | 0/3 | not_run | 2 | `http://cj.1886zy.co/inc/api.php` |
