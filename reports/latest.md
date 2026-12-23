# LibreTV 点播源猎手（仿 lx-hunter v2.1）检测报告

- **生成时间 (UTC)**：`2026-12-23T02:44:32.370434+00:00`
- **候选池总数**：`381`（L1 目录通过 `101` / L2 真实搜索通过 `75` / L3 播放流通过 `32`）
- **本次输出有效订阅源**：`73` 个（按质量分降序，上限 100）
- **搜索测试词**：`我的有罪之人、向往的冒险、凡人`
- **上游发现统计**：Feeds 成功 `32/32`（提取 `1207` 条，哈希去重跳过 `0`）；GitHub 仓库扫描 `12` 个（状态 `ok`，抓取文件 `65` 个，提取 `424` 条）

## 1. 状态变动摘要（连续 3 轮失败宽限机制）

- **新增入库**：`3` 个（暴风采集、暴风影音、暴风资源）
- **宽限保留（单次抖动未满 3 轮）**：`22` 个（火狐采集(streak=1)、无尽影视(streak=2)、无尽资源me(streak=2)、虎牙资源站(streak=1)、豪华资源(streak=1)、豪华采集(streak=1)、速播采集(streak=1)、速播资源站(streak=1)、新浪资源(streak=1)、光速资源(streak=1)、虎牙采集(streak=1)、速播资源(streak=1)、虎牙资源(streak=1)、虎牙资源(streak=1)、光速资源(streak=1)、TV-新浪资源(streak=1)、ext(streak=1)、ext(streak=1)、ext(streak=1)、ext(streak=1)、wujinapi无尽(streak=2)、无尽资源3(streak=2)）
- **连续失败满 3 轮自动撤回**：`3` 个（爱坤影视、iKun资源、IK）

## 2. 当前订阅有效源列表（按质量分排序）

| 排名 | 名称 | 质量分 | L1延迟 | L2搜索命中 | L3流校验 | 连续失败 | 接口地址 |
|---:|---|---:|---:|---:|---|---:|---|
| 1 | 魔都资源 | 100 | 162ms | 3/3 | m3u8+ts_0x47 | 0 | `https://www.mdzyapi.com/api.php/provide/vod` |
| 2 | 360资源站 | 100 | 320ms | 3/3 | m3u8+aes_seg(16384B) | 0 | `https://360zyzz.com/api.php/provide/vod` |
| 3 | 魔都动漫 | 100 | 348ms | 3/3 | m3u8+ts_0x47 | 0 | `https://caiji.moduapi.cc/api.php/provide/vod` |
| 4 | 魔都影视 | 95 | 669ms | 3/3 | m3u8+ts_0x47 | 0 | `https://www.moduzy.com/api.php/provide/vod` |
| 5 | 如意资源 | 95 | 862ms | 3/3 | m3u8+ts_0x47 | 0 | `http://cj.rycjapi.com/api.php/provide/vod` |
| 6 | 360采集 | 95 | 891ms | 3/3 | m3u8+aes_seg(16384B) | 0 | `https://360zy.com/api.php/provide/vod` |
| 7 | iqiyi资源 | 95 | 1102ms | 3/3 | m3u8+jpg_ts_disguise | 0 | `https://www.iqiyizyapi.com/api.php/provide/vod` |
| 8 | 爱奇艺资源 | 90 | 1299ms | 3/3 | m3u8+jpg_ts_disguise | 0 | `https://iqiyizyapi.com/api.php/provide/vod` |
| 9 | 如意资源 | 90 | 1538ms | 3/3 | m3u8+ts_0x47 | 0 | `https://cj.rycjapi.com/api.php/provide/vod` |
| 10 | 金鹰资源3 | 88 | 39ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://jyzyapi.com/provide/vod/from/jinyingm3u8/at/json` |
| 11 | 金鹰资源 | 88 | 52ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://jyzyapi.com/api.php/provide/vod` |
| 12 | 金鹰M3U8 | 88 | 121ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `http://jyzyapi.com/provide/vod/from/jinyingm3u8` |
| 13 | 红牛采集 | 88 | 162ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://www.hongniuzy2.com/api.php/provide/vod` |
| 14 | 非凡采集 | 88 | 180ms | 2/3 | m3u8+ts_0x47 | 0 | `http://ffzy.tv/api.php/provide/vod` |
| 15 | 非凡二月红 | 88 | 203ms | 2/3 | m3u8+ts_0x47 | 0 | `http://ffzy5.tv/api.php/provide/vod` |
| 16 | 金鹰影视 | 88 | 203ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://jyzyapi.com/provide/vod` |
| 17 | ext | 88 | 236ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://www.hongniuzy2.com/api.php/provide/vod/from/hnm3u8` |
| 18 | 金鹰HTTP | 88 | 274ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `http://jinyingzy.com/provide/vod` |
| 19 | 非凡资源HTTPS | 88 | 276ms | 2/3 | m3u8+ts_0x47 | 0 | `https://ffzy5.tv/api.php/provide/vod` |
| 20 | 红牛资源3 | 88 | 285ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://www.hongniuzy3.com/api.php/provide/vod` |
| 21 | 红牛资源站 | 88 | 289ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `http://hongniuzy2.com/api.php/provide/vod` |
| 22 | 樱花资源 | 88 | 297ms | 2/3 | m3u8+ts_0x47 | 0 | `https://yhzy.cc/api.php/provide/vod` |
| 23 | 金鹰点播 | 88 | 371ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://jinyingzy.com/api.php/provide/vod` |
| 24 | 红牛M3U8 | 88 | 385ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `http://hongniuzy2.com/api.php/provide/vod/from/hnm3u8` |
| 25 | 非凡资源 | 83 | 759ms | 2/3 | m3u8+ts_0x47 | 0 | `http://ffzy1.tv/api.php/provide/vod` |
| 26 | 无广非凡线 | 83 | 807ms | 2/3 | m3u8+ts_0x47 | 0 | `https://yonghu.ffzyapi8.com/api.php/provide/vod/from/ffm3u8/at/json` |
| 27 | 非凡影视 | 83 | 830ms | 2/3 | m3u8+ts_0x47 | 0 | `https://cj.ffzyapi.com/api.php/provide/vod` |
| 28 | 非凡资源 | 78 | 1631ms | 2/3 | m3u8+ts_0x47 | 0 | `http://cj.ffzyapi.com/api.php/provide/vod` |
| 29 | 非凡API | 78 | 1643ms | 2/3 | m3u8+ts_0x47 | 0 | `https://api.ffzyapi.com/api.php/provide/vod` |
| 30 | 大众资源 | 77 | 226ms | 1/3 | m3u8+aes_seg(16384B) | 0 | `https://cdn.dzzyapi.com/api.php/provide/vod` |
| 31 | 淘片资源mc10 | 77 | 349ms | 1/3 | m3u8+ts_0x47 | 0 | `https://taopianapi.com/cjapi/mc10/vod/json.html` |
| 32 | 电影天堂 | 75 | 448ms | 3/3 | play_HTTP403 | 0 | `http://caiji.dyttzyapi.com/api.php/provide/vod` |
| 33 | 淘片资源mc | 72 | 595ms | 1/3 | m3u8+ts_0x47 | 0 | `https://taopianapi.com/cjapi/mc/vod/json.html` |
| 34 | 天堂资源 | 70 | 508ms | 3/3 | play_HTTP403 | 0 | `https://api.dyttcj.com/api.php/provide/vod` |
| 35 | 量子资源 | 70 | 540ms | 3/3 | play_HTTP404 | 0 | `https://lzizy1.com/api.php/provide/vod` |
| 36 | 艾旦影视 | 70 | 613ms | 3/3 | play_HTTP403 | 0 | `http://lovedan.net/api.php/provide/vod` |
| 37 | 优质资源 | 70 | 615ms | 3/3 | play_HTTP403 | 0 | `https://api.yyzy-tv.vip/inc/apijson.php` |
| 38 | 优质资源 | 70 | 656ms | 3/3 | play_HTTP403 | 0 | `https://api.yzzy-api.com/inc/apijson.php` |
| 39 | 量子資源 | 70 | 685ms | 3/3 | play_HTTP404 | 0 | `http://cj.lziapi.com/api.php/provide/vod/from/lzm3u8` |
| 40 | 高清2K | 70 | 754ms | 3/3 | play_HTTP403 | 0 | `https://api.1080zyku.com/inc/apijson.php` |
| 41 | 艾旦影视 | 70 | 792ms | 3/3 | play_HTTP403 | 0 | `https://lovedan.net/api.php/provide/vod` |
| 42 | 量子资源 | 70 | 892ms | 3/3 | play_HTTP404 | 0 | `http://cj.lziapi.com/api.php/provide/vod` |
| 43 | 量子直连 | 70 | 1115ms | 3/3 | play_HTTP404 | 0 | `https://cj.lziapi.com/api.php/provide/vod` |
| 44 | 量子资源 | 65 | 1276ms | 3/3 | play_HTTP404 | 0 | `https://cj.lzcaiji.com/api.php/provide/vod` |
| 45 | 巨量资源 | 65 | 1889ms | 3/3 | play_HTTP403 | 0 | `https://api.juliang.live/api/provide/vod` |
| 46 | U酷资源 | 63 | 198ms | 2/3 | play_HTTP403 | 0 | `https://api.ukuapi.com/api.php/provide/vod` |
| 47 | U酷影视 | 63 | 222ms | 2/3 | play_HTTP403 | 0 | `https://api.ukuapi88.com/api.php/provide/vod` |
| 48 | 百度采集 | 63 | 246ms | 2/3 | play_HTTP403 | 0 | `https://api.apibdzy.com/api.php/provide/vod` |
| 49 | 暴风资源 | 58 | 598ms | 2/3 | play_HTTP404 | 0 | `https://bfzy2.tv/api.php/provide/vod` |
| 50 | 暴风影音 | 58 | 603ms | 2/3 | play_HTTP404 | 0 | `https://app.bfzyapi.com/api.php/provide/vod` |
| 51 | 暴风采集 | 58 | 607ms | 2/3 | play_HTTP404 | 0 | `https://bfzyapi.com/api.php/provide/vod` |
| 52 | ext | 63 | 37ms | 2/3 | play_RemoteDisconnected | 1 | `https://api.guangsuapi.com/api.php/provide/vod/from/gsm3u8` |
| 53 | 虎牙资源 | 63 | 113ms | 2/3 | play_RemoteDisconnected | 1 | `https://www.huyaapi.com/api.php/provide/vod` |
| 54 | 光速资源 | 63 | 138ms | 2/3 | play_RemoteDisconnected | 1 | `https://api.guangsuapi.com/api.php/provide/vod` |
| 55 | TV-新浪资源 | 63 | 170ms | 2/3 | play_RemoteDisconnected | 1 | `http://api.xinlangapi.com/xinlangapi.php/provide/vod` |
| 56 | 虎牙采集 | 63 | 188ms | 2/3 | play_RemoteDisconnected | 1 | `https://www.huyaapi.com/api.php/provide/vod/from/hym3u8` |
| 57 | 光速资源 | 63 | 213ms | 2/3 | play_RemoteDisconnected | 1 | `http://api.guangsuapi.com/api.php/provide/vod/from/gsm3u8` |
| 58 | 豪华采集 | 63 | 294ms | 2/3 | play_RemoteDisconnected | 1 | `https://hhzyapi.com/api.php/provide/vod/from/hhm3u8/at/json` |
| 59 | ext | 63 | 313ms | 2/3 | play_RemoteDisconnected | 1 | `https://hhzyapi.com/api.php/provide/vod/from/hhm3u8` |
| 60 | 火狐采集 | 63 | 356ms | 2/3 | play_RemoteDisconnected | 1 | `https://hhzyapi.com/api.php/provide/vod` |
| 61 | 速播资源 | 63 | 469ms | 2/3 | play_RemoteDisconnected | 1 | `https://subocaiji.com/api.php/provide/vod` |
| 62 | ext | 63 | 477ms | 2/3 | play_RemoteDisconnected | 1 | `https://subocaiji.com/api.php/provide/vod/from/subm3u8` |
| 63 | 虎牙资源 | 58 | 542ms | 2/3 | play_RemoteDisconnected | 1 | `https://www.huyaapi.com/api.php/provide/vod/at/json` |
| 64 | 新浪资源 | 58 | 548ms | 2/3 | play_RemoteDisconnected | 1 | `https://api.xinlangapi.com/xinlangapi.php/provide/vod` |
| 65 | 速播资源站 | 58 | 648ms | 2/3 | play_RemoteDisconnected | 1 | `https://www.suboziyuan.net/api.php/provide/vod` |
| 66 | 虎牙资源站 | 58 | 674ms | 2/3 | play_RemoteDisconnected | 1 | `https://huyazy.net/api.php/provide/vod` |
| 67 | ext | 58 | 681ms | 2/3 | play_RemoteDisconnected | 1 | `https://api.xinlangapi.com/xinlangapi.php/provide/vod/from/xlm3u8` |
| 68 | 豪华资源 | 58 | 725ms | 2/3 | play_RemoteDisconnected | 1 | `https://haohuazy.com/api.php/provide/vod` |
| 69 | 速播采集 | 47 | 862ms | 1/3 | play_RemoteDisconnected | 1 | `https://subocj.com/api.php/provide/vod` |
| 70 | 无尽资源me | 40 | 199ms | 0/3 | fake_unfiltered_search | 2 | `https://api.wujinapi.me/api.php/provide/vod` |
| 71 | 无尽影视 | 40 | 248ms | 0/3 | fake_unfiltered_search | 2 | `https://api.wujinapi.com/api.php/provide/vod` |
| 72 | 无尽资源3 | 40 | 266ms | 0/3 | fake_unfiltered_search | 2 | `https://api.wujinapi.net/api.php/provide/vod` |
| 73 | wujinapi无尽 | 40 | 278ms | 0/3 | fake_unfiltered_search | 2 | `https://api.wujinapi.cc/api.php/provide/vod` |

## 3. 未入选 / 失效候选源诊断明细（Top 80）

| 名称 | 状态 | 质量分 | L1 | L2搜索 | L3流校验 | 连续失败 | 接口地址 |
|---|---|---:|---|---|---|---|---|
| iKun资源 | 已撤回 | 75 | OK(152ms) | 3/3 | play_RemoteDisconnected | 3 | `https://ikunzyapi.com/api.php/provide/vod` |
| IK | 已撤回 | 75 | OK(235ms) | 3/3 | play_RemoteDisconnected | 3 | `https://ikunzyapi.com/api.php/provide/vod/from/ikm3u8` |
| 爱坤影视 | 已撤回 | 75 | OK(213ms) | 3/3 | play_RemoteDisconnected | 3 | `https://ikunzyapi.com/api.php/provide/vod/from/ikm3u8/at/json` |
| 极速采集 | 已撤回 | 63 | OK(114ms) | 2/3 | play_RemoteDisconnected | 7 | `https://jszyapi.com/api.php/provide/vod` |
| ext | 已撤回 | 63 | OK(336ms) | 2/3 | play_RemoteDisconnected | 7 | `https://jszyapi.com/api.php/provide/vod/from/jsm3u8` |
| 金鹰云播 | 已撤回 | 63 | OK(72ms) | 2/3 | not_m3u8(bad_ct:text/html) | 14 | `https://jyzyapi.com/provide/vod/from/jinyingyun/at/json` |
| 建安资源站 | 已撤回 | 40 | OK(421ms) | 0/3 | fake_unfiltered_search | 7 | `http://154.219.117.232:9981/jacloudapi.php/provide/vod` |
| sdzyapi.com | 已撤回 | 40 | OK(212ms) | 0/3 | search_non_json | 7 | `http://sdzyapi.com/api.php/provide/vod` |
| 1080资源库 | 已撤回 | 40 | OK(411ms) | 0/3 | fake_unfiltered_search | 7 | `https://api.1080zyku.com/inc/api_mac10.php` |
| 牛牛资源 | 已撤回 | 40 | OK(176ms) | 0/3 | search_non_json | 24 | `https://api.niuniuzy.me/api.php/provide/vod` |
| OK资源 | 已撤回 | 40 | OK(244ms) | 0/3 | search_non_json | 7 | `https://api.okzyw.net/api.php/provide/vod` |
| 无水印资源网采集接口 | 已撤回 | 40 | OK(302ms) | 0/3 | search_non_json | 7 | `https://api.wsyzy.net/api.php/provide/vod` |
| 快车资源 | 已撤回 | 40 | OK(234ms) | 0/3 | search_non_json | 24 | `https://caiji.kuaichezy.org/api.php/provide/vod` |
| 鸭鸭资源 | 已撤回 | 40 | OK(245ms) | 0/3 | search_non_json | 7 | `https://cj.yayazy.net/api.php/provide/vod` |
| 樱花动漫 | 已撤回 | 40 | OK(313ms) | 0/3 | search_HTTP403 | 24 | `https://m3u8.apiyhzy.com/api.php/provide/vod` |
| 闪电资源 | 已撤回 | 40 | OK(247ms) | 0/3 | search_non_json | 7 | `https://sdzyapi.com/api.php/provide/vod` |
| 索尼采集 | 已撤回 | 40 | OK(320ms) | 0/3 | search_non_json | 25 | `https://suoniapi.com/api.php/provide/vod` |
| 索尼资源 | 已撤回 | 40 | OK(71ms) | 0/3 | search_non_json | 7 | `https://suoniapi.com/api.php/provide/vod/from/snm3u8` |
| 索尼采集站 | 已撤回 | 40 | OK(248ms) | 0/3 | search_non_json | 7 | `https://suonizy.net/api.php/provide/vod` |
| 天涯影视 | 已撤回 | 40 | OK(245ms) | 0/3 | search_non_json | 7 | `https://tyyszy.com/api.php/provide/vod` |
| 天涯影视 | 已撤回 | 40 | OK(258ms) | 0/3 | search_non_json | 7 | `https://tyyszyapi.com/api.php/provide/vod` |
| 闪电资源 | 已撤回 | 40 | OK(204ms) | 0/3 | search_non_json | 24 | `https://xsd.sdzyapi.com/api.php/provide/vod` |
| 茅台资源 | 已撤回 | 35 | OK(1137ms) | 0/3 | code=1002 | 7 | `https://caiji.maotaizy.cc/api.php/provide/vod` |
| 茅台资源站 | 已撤回 | 35 | OK(856ms) | 0/3 | code=1002 | 7 | `https://mtzy5.com/api.php/provide/vod` |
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
| 小胡资源 | 已撤回 | 0 | FAIL | 0/3 | not_run | 25 | `http://c.xiaohu.icu/api.php/provide/vod` |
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
| lb.gbxy.net.cn | 已撤回 | 0 | FAIL | 0/3 | not_run | 7 | `http://lb.gbxy.net.cn/api.php/provide/vod` |
| luobu.yss6080.com | 已撤回 | 0 | FAIL | 0/3 | not_run | 7 | `http://luobu.yss6080.com/api.php/provide/vod` |
| lz0716.com | 已撤回 | 0 | FAIL | 0/3 | not_run | 7 | `http://lz0716.com/api.php/provide/vod` |
| 色色 | 已撤回 | 0 | FAIL | 0/3 | not_run | 7 | `http://m.7777688.com/inc/api.php` |
