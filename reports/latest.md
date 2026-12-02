# LibreTV 点播源猎手（仿 lx-hunter v2.1）检测报告

- **生成时间 (UTC)**：`2026-12-02T17:43:48.071752+00:00`
- **候选池总数**：`380`（L1 目录通过 `86` / L2 真实搜索通过 `64` / L3 播放流通过 `26`）
- **本次输出有效订阅源**：`61` 个（按质量分降序，上限 100）
- **搜索测试词**：`我的有罪之人、向往的冒险、凡人`
- **上游发现统计**：Feeds 成功 `32/32`（提取 `1220` 条，哈希去重跳过 `0`）；GitHub 仓库扫描 `12` 个（状态 `ok`，抓取文件 `65` 个，提取 `429` 条）

## 1. 状态变动摘要（连续 3 轮失败宽限机制）

- **新增入库**：`0` 个（无）
- **宽限保留（单次抖动未满 3 轮）**：`18` 个（非凡二月红(streak=1)、非凡采集(streak=1)、360采集(streak=1)、量子资源(streak=1)、非凡资源(streak=1)、量子直连(streak=1)、非凡资源(streak=1)、量子资源(streak=1)、非凡资源HTTPS(streak=1)、非凡API(streak=1)、无广非凡线(streak=1)、电影天堂(streak=1)、如意资源(streak=1)、量子资源(streak=1)、非凡影视(streak=1)、量子資源(streak=1)、如意资源(streak=1)、天堂资源(streak=1)）
- **连续失败满 3 轮自动撤回**：`0` 个（无）

## 2. 当前订阅有效源列表（按质量分排序）

| 排名 | 名称 | 质量分 | L1延迟 | L2搜索命中 | L3流校验 | 连续失败 | 接口地址 |
|---:|---|---:|---:|---:|---|---:|---|
| 1 | iKun资源 | 100 | 145ms | 3/3 | m3u8+ts_0x47 | 0 | `https://ikunzyapi.com/api.php/provide/vod` |
| 2 | IK | 100 | 155ms | 3/3 | m3u8+ts_0x47 | 0 | `https://ikunzyapi.com/api.php/provide/vod/from/ikm3u8` |
| 3 | 爱坤影视 | 100 | 232ms | 3/3 | m3u8+ts_0x47 | 0 | `https://ikunzyapi.com/api.php/provide/vod/from/ikm3u8/at/json` |
| 4 | 360资源站 | 100 | 264ms | 3/3 | m3u8+aes_seg(16384B) | 0 | `https://360zyzz.com/api.php/provide/vod` |
| 5 | 魔都动漫 | 100 | 326ms | 3/3 | m3u8+ts_0x47 | 0 | `https://caiji.moduapi.cc/api.php/provide/vod` |
| 6 | 魔都资源 | 100 | 356ms | 3/3 | m3u8+ts_0x47 | 0 | `https://www.mdzyapi.com/api.php/provide/vod` |
| 7 | 魔都影视 | 95 | 529ms | 3/3 | m3u8+ts_0x47 | 0 | `https://www.moduzy.com/api.php/provide/vod` |
| 8 | 爱奇艺资源 | 95 | 1023ms | 3/3 | m3u8+jpg_ts_disguise | 0 | `https://iqiyizyapi.com/api.php/provide/vod` |
| 9 | iqiyi资源 | 90 | 1549ms | 3/3 | m3u8+jpg_ts_disguise | 0 | `https://www.iqiyizyapi.com/api.php/provide/vod` |
| 10 | ext | 88 | 102ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://www.hongniuzy2.com/api.php/provide/vod/from/hnm3u8` |
| 11 | 金鹰资源 | 88 | 121ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://jyzyapi.com/api.php/provide/vod` |
| 12 | 金鹰资源3 | 88 | 129ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://jyzyapi.com/provide/vod/from/jinyingm3u8/at/json` |
| 13 | 金鹰M3U8 | 88 | 141ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `http://jyzyapi.com/provide/vod/from/jinyingm3u8` |
| 14 | 金鹰影视 | 88 | 162ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://jyzyapi.com/provide/vod` |
| 15 | 红牛资源3 | 88 | 222ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://www.hongniuzy3.com/api.php/provide/vod` |
| 16 | 红牛采集 | 88 | 225ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://www.hongniuzy2.com/api.php/provide/vod` |
| 17 | 金鹰HTTP | 88 | 246ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `http://jinyingzy.com/provide/vod` |
| 18 | 红牛M3U8 | 88 | 272ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `http://hongniuzy2.com/api.php/provide/vod/from/hnm3u8` |
| 19 | 红牛资源站 | 88 | 287ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `http://hongniuzy2.com/api.php/provide/vod` |
| 20 | 金鹰点播 | 88 | 368ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://jinyingzy.com/api.php/provide/vod` |
| 21 | 樱花资源 | 88 | 409ms | 2/3 | m3u8+ts_0x47 | 0 | `https://yhzy.cc/api.php/provide/vod` |
| 22 | 猫眼资源top | 83 | 783ms | 2/3 | m3u8+ts_0x47 | 0 | `https://api.maoyanapi.top/api.php/provide/vod` |
| 23 | 猫眼资源com | 83 | 791ms | 2/3 | m3u8+ts_0x47 | 0 | `https://maoyanzy.com/api.php/provide/vod` |
| 24 | 大众资源 | 77 | 218ms | 1/3 | m3u8+aes_seg(16384B) | 0 | `https://cdn.dzzyapi.com/api.php/provide/vod` |
| 25 | 淘片资源mc10 | 77 | 430ms | 1/3 | m3u8+ts_0x47 | 0 | `https://taopianapi.com/cjapi/mc10/vod/json.html` |
| 26 | 淘片资源mc | 77 | 440ms | 1/3 | m3u8+ts_0x47 | 0 | `https://taopianapi.com/cjapi/mc/vod/json.html` |
| 27 | 优质资源 | 75 | 392ms | 3/3 | play_HTTP403 | 0 | `https://api.yyzy-tv.vip/inc/apijson.php` |
| 28 | 优质资源 | 75 | 449ms | 3/3 | play_HTTP403 | 0 | `https://api.yzzy-api.com/inc/apijson.php` |
| 29 | 高清2K | 70 | 765ms | 3/3 | play_HTTP403 | 0 | `https://api.1080zyku.com/inc/apijson.php` |
| 30 | 艾旦影视 | 70 | 813ms | 3/3 | play_HTTP403 | 0 | `http://lovedan.net/api.php/provide/vod` |
| 31 | 麒麟资源 | 70 | 880ms | 3/3 | play_HTTP403 | 0 | `https://www.qlys.cc/api.php/provide/vod` |
| 32 | 艾旦影视 | 70 | 1020ms | 3/3 | play_HTTP403 | 0 | `https://lovedan.net/api.php/provide/vod` |
| 33 | 巨量资源 | 65 | 1493ms | 3/3 | play_HTTP403 | 0 | `https://api.juliang.live/api/provide/vod` |
| 34 | 无尽资源me | 63 | 196ms | 2/3 | play_HTTP403 | 0 | `https://api.wujinapi.me/api.php/provide/vod` |
| 35 | U酷资源 | 63 | 234ms | 2/3 | play_HTTP403 | 0 | `https://api.ukuapi.com/api.php/provide/vod` |
| 36 | wujinapi无尽 | 63 | 283ms | 2/3 | play_HTTP403 | 0 | `https://api.wujinapi.cc/api.php/provide/vod` |
| 37 | 百度采集 | 63 | 311ms | 2/3 | play_HTTP403 | 0 | `https://api.apibdzy.com/api.php/provide/vod` |
| 38 | U酷影视 | 63 | 347ms | 2/3 | play_HTTP403 | 0 | `https://api.ukuapi88.com/api.php/provide/vod` |
| 39 | 无尽资源3 | 63 | 366ms | 2/3 | play_HTTP403 | 0 | `https://api.wujinapi.net/api.php/provide/vod` |
| 40 | 无尽影视 | 63 | 385ms | 2/3 | play_HTTP403 | 0 | `https://api.wujinapi.com/api.php/provide/vod` |
| 41 | 暴风资源 | 58 | 536ms | 2/3 | play_HTTP404 | 0 | `https://bfzy2.tv/api.php/provide/vod` |
| 42 | 暴风采集 | 58 | 561ms | 2/3 | play_HTTP404 | 0 | `https://bfzyapi.com/api.php/provide/vod` |
| 43 | 暴风影音 | 58 | 607ms | 2/3 | play_HTTP404 | 0 | `https://app.bfzyapi.com/api.php/provide/vod` |
| 44 | 电影天堂 | 10 | 0ms | 0/3 | not_run | 1 | `http://caiji.dyttzyapi.com/api.php/provide/vod` |
| 45 | 非凡资源 | 10 | 0ms | 0/3 | not_run | 1 | `http://cj.ffzyapi.com/api.php/provide/vod` |
| 46 | 量子资源 | 10 | 0ms | 0/3 | not_run | 1 | `http://cj.lziapi.com/api.php/provide/vod` |
| 47 | 量子資源 | 10 | 0ms | 0/3 | not_run | 1 | `http://cj.lziapi.com/api.php/provide/vod/from/lzm3u8` |
| 48 | 如意资源 | 10 | 0ms | 0/3 | not_run | 1 | `http://cj.rycjapi.com/api.php/provide/vod` |
| 49 | 非凡采集 | 10 | 0ms | 0/3 | not_run | 1 | `http://ffzy.tv/api.php/provide/vod` |
| 50 | 非凡资源 | 10 | 0ms | 0/3 | not_run | 1 | `http://ffzy1.tv/api.php/provide/vod` |
| 51 | 非凡二月红 | 10 | 0ms | 0/3 | not_run | 1 | `http://ffzy5.tv/api.php/provide/vod` |
| 52 | 360采集 | 10 | 0ms | 0/3 | not_run | 1 | `https://360zy.com/api.php/provide/vod` |
| 53 | 天堂资源 | 10 | 0ms | 0/3 | not_run | 1 | `https://api.dyttcj.com/api.php/provide/vod` |
| 54 | 非凡API | 10 | 0ms | 0/3 | not_run | 1 | `https://api.ffzyapi.com/api.php/provide/vod` |
| 55 | 非凡影视 | 10 | 0ms | 0/3 | not_run | 1 | `https://cj.ffzyapi.com/api.php/provide/vod` |
| 56 | 量子资源 | 10 | 0ms | 0/3 | not_run | 1 | `https://cj.lzcaiji.com/api.php/provide/vod` |
| 57 | 量子直连 | 10 | 0ms | 0/3 | not_run | 1 | `https://cj.lziapi.com/api.php/provide/vod` |
| 58 | 如意资源 | 10 | 0ms | 0/3 | not_run | 1 | `https://cj.rycjapi.com/api.php/provide/vod` |
| 59 | 非凡资源HTTPS | 10 | 0ms | 0/3 | not_run | 1 | `https://ffzy5.tv/api.php/provide/vod` |
| 60 | 量子资源 | 10 | 0ms | 0/3 | not_run | 1 | `https://lzizy1.com/api.php/provide/vod` |
| 61 | 无广非凡线 | 10 | 0ms | 0/3 | not_run | 1 | `https://yonghu.ffzyapi8.com/api.php/provide/vod/from/ffm3u8/at/json` |

## 3. 未入选 / 失效候选源诊断明细（Top 80）

| 名称 | 状态 | 质量分 | L1 | L2搜索 | L3流校验 | 连续失败 | 接口地址 |
|---|---|---:|---|---|---|---|---|
| 光速资源 | 已撤回 | 63 | OK(270ms) | 2/3 | play_RemoteDisconnected | 3 | `http://api.guangsuapi.com/api.php/provide/vod/from/gsm3u8` |
| TV-新浪资源 | 已撤回 | 63 | OK(150ms) | 2/3 | play_RemoteDisconnected | 3 | `http://api.xinlangapi.com/xinlangapi.php/provide/vod` |
| 光速资源 | 已撤回 | 63 | OK(173ms) | 2/3 | play_RemoteDisconnected | 3 | `https://api.guangsuapi.com/api.php/provide/vod` |
| ext | 已撤回 | 63 | OK(44ms) | 2/3 | play_RemoteDisconnected | 3 | `https://api.guangsuapi.com/api.php/provide/vod/from/gsm3u8` |
| 新浪资源 | 已撤回 | 63 | OK(198ms) | 2/3 | play_RemoteDisconnected | 3 | `https://api.xinlangapi.com/xinlangapi.php/provide/vod` |
| 火狐采集 | 已撤回 | 63 | OK(359ms) | 2/3 | play_RemoteDisconnected | 4 | `https://hhzyapi.com/api.php/provide/vod` |
| ext | 已撤回 | 63 | OK(271ms) | 2/3 | play_RemoteDisconnected | 3 | `https://hhzyapi.com/api.php/provide/vod/from/hhm3u8` |
| 豪华采集 | 已撤回 | 63 | OK(300ms) | 2/3 | play_RemoteDisconnected | 3 | `https://hhzyapi.com/api.php/provide/vod/from/hhm3u8/at/json` |
| 极速采集 | 已撤回 | 63 | OK(154ms) | 2/3 | play_RemoteDisconnected | 4 | `https://jszyapi.com/api.php/provide/vod` |
| ext | 已撤回 | 63 | OK(112ms) | 2/3 | play_RemoteDisconnected | 3 | `https://jszyapi.com/api.php/provide/vod/from/jsm3u8` |
| 金鹰云播 | 已撤回 | 63 | OK(159ms) | 2/3 | not_m3u8(bad_ct:text/html) | 3 | `https://jyzyapi.com/provide/vod/from/jinyingyun/at/json` |
| ext | 已撤回 | 63 | OK(470ms) | 2/3 | play_RemoteDisconnected | 3 | `https://subocaiji.com/api.php/provide/vod/from/subm3u8` |
| 虎牙资源 | 已撤回 | 63 | OK(118ms) | 2/3 | play_RemoteDisconnected | 3 | `https://www.huyaapi.com/api.php/provide/vod` |
| 虎牙资源 | 已撤回 | 63 | OK(414ms) | 2/3 | play_RemoteDisconnected | 3 | `https://www.huyaapi.com/api.php/provide/vod/at/json` |
| 虎牙采集 | 已撤回 | 63 | OK(225ms) | 2/3 | play_RemoteDisconnected | 4 | `https://www.huyaapi.com/api.php/provide/vod/from/hym3u8` |
| ext | 已撤回 | 58 | OK(640ms) | 2/3 | play_RemoteDisconnected | 3 | `https://api.xinlangapi.com/xinlangapi.php/provide/vod/from/xlm3u8` |
| 豪华资源 | 已撤回 | 58 | OK(782ms) | 2/3 | play_RemoteDisconnected | 3 | `https://haohuazy.com/api.php/provide/vod` |
| 虎牙资源站 | 已撤回 | 58 | OK(605ms) | 2/3 | play_RemoteDisconnected | 3 | `https://huyazy.net/api.php/provide/vod` |
| 速播资源 | 已撤回 | 58 | OK(668ms) | 2/3 | play_RemoteDisconnected | 3 | `https://subocaiji.com/api.php/provide/vod` |
| 速播采集 | 已撤回 | 58 | OK(890ms) | 2/3 | play_RemoteDisconnected | 3 | `https://subocj.com/api.php/provide/vod` |
| 速播资源站 | 已撤回 | 58 | OK(651ms) | 2/3 | play_RemoteDisconnected | 3 | `https://www.suboziyuan.net/api.php/provide/vod` |
| 建安资源站 | 已撤回 | 40 | OK(407ms) | 0/3 | fake_unfiltered_search | 3 | `http://154.219.117.232:9981/jacloudapi.php/provide/vod` |
| sdzyapi.com | 已撤回 | 40 | OK(250ms) | 0/3 | search_non_json | 3 | `http://sdzyapi.com/api.php/provide/vod` |
| 天涯资源 | 已撤回 | 40 | OK(263ms) | 0/3 | search_non_json | 4 | `http://tyyszy.com/api.php/provide/vod` |
| 牛牛资源 | 已撤回 | 40 | OK(310ms) | 0/3 | search_non_json | 3 | `https://api.niuniuzy.me/api.php/provide/vod` |
| OK资源 | 已撤回 | 40 | OK(334ms) | 0/3 | search_non_json | 3 | `https://api.okzyw.net/api.php/provide/vod` |
| 无水印资源网采集接口 | 已撤回 | 40 | OK(325ms) | 0/3 | search_non_json | 3 | `https://api.wsyzy.net/api.php/provide/vod` |
| 快车资源 | 已撤回 | 40 | OK(316ms) | 0/3 | search_non_json | 3 | `https://caiji.kuaichezy.org/api.php/provide/vod` |
| 鸭鸭资源 | 已撤回 | 40 | OK(374ms) | 0/3 | search_non_json | 3 | `https://cj.yayazy.net/api.php/provide/vod` |
| 樱花动漫 | 已撤回 | 40 | OK(385ms) | 0/3 | search_HTTP403 | 3 | `https://m3u8.apiyhzy.com/api.php/provide/vod` |
| 闪电资源 | 已撤回 | 40 | OK(347ms) | 0/3 | search_non_json | 3 | `https://sdzyapi.com/api.php/provide/vod` |
| 索尼采集 | 已撤回 | 40 | OK(135ms) | 0/3 | search_non_json | 4 | `https://suoniapi.com/api.php/provide/vod` |
| 索尼资源 | 已撤回 | 40 | OK(101ms) | 0/3 | search_non_json | 4 | `https://suoniapi.com/api.php/provide/vod/from/snm3u8` |
| 索尼采集站 | 已撤回 | 40 | OK(333ms) | 0/3 | search_non_json | 3 | `https://suonizy.net/api.php/provide/vod` |
| 天涯影视 | 已撤回 | 40 | OK(212ms) | 0/3 | search_non_json | 3 | `https://tyyszy.com/api.php/provide/vod` |
| 天涯影视 | 已撤回 | 40 | OK(276ms) | 0/3 | search_non_json | 3 | `https://tyyszyapi.com/api.php/provide/vod` |
| 闪电资源 | 已撤回 | 40 | OK(325ms) | 0/3 | search_non_json | 3 | `https://xsd.sdzyapi.com/api.php/provide/vod` |
| 1080资源库 | 已撤回 | 35 | OK(502ms) | 0/3 | fake_unfiltered_search | 3 | `https://api.1080zyku.com/inc/api_mac10.php` |
| 茅台资源站 | 已撤回 | 35 | OK(1149ms) | 0/3 | code=1002 | 3 | `https://mtzy5.com/api.php/provide/vod` |
| 茅台资源 | 已撤回 | 30 | OK(1402ms) | 0/3 | code=1002 | 3 | `https://caiji.maotaizy.cc/api.php/provide/vod` |
| 0hzy.cn | 已撤回 | 0 | FAIL | 0/3 | not_run | 3 | `http://0hzy.cn:9990/api.php/provide/vod` |
| 119.29.1.173 | 已撤回 | 0 | FAIL | 0/3 | not_run | 3 | `http://119.29.1.173/api.php/provide/vod` |
| 125.62.68.228 | 已撤回 | 0 | FAIL | 0/3 | not_run | 3 | `http://125.62.68.228/inc/api.php` |
| 175.178.7.35 | 已撤回 | 0 | FAIL | 0/3 | not_run | 3 | `http://175.178.7.35:2020/api.php/provide/vod` |
| 204240.top | 已撤回 | 0 | FAIL | 0/3 | not_run | 3 | `http://204240.top:8899/api.php/provide/vod` |
| 2345.tgzy.cc | 已撤回 | 0 | FAIL | 0/3 | not_run | 3 | `http://2345.tgzy.cc/api.php/provide/vod` |
| 360.tgzy.cc | 已撤回 | 0 | FAIL | 0/3 | not_run | 3 | `http://360.tgzy.cc/api.php/provide/vod` |
| 小蜻蜓 | 已撤回 | 0 | FAIL | 0/3 | not_run | 3 | `http://3ketv.com/api.php/provide/vod` |
| 43.135.75.180 | 已撤回 | 0 | FAIL | 0/3 | not_run | 3 | `http://43.135.75.180:9999/api.php/provide/vod` |
| 45.125.46.41 | 已撤回 | 0 | FAIL | 0/3 | not_run | 3 | `http://45.125.46.41:4433/api.php/provide/vod` |
| 47.102.85.40 | 已撤回 | 0 | FAIL | 0/3 | not_run | 3 | `http://47.102.85.40/api.php/provide/vod` |
| 49.235.107.145 | 已撤回 | 0 | FAIL | 0/3 | not_run | 3 | `http://49.235.107.145:81/api.php/provide/vod` |
| 4kdog.tk | 已撤回 | 0 | FAIL | 0/3 | not_run | 3 | `http://4kdog.tk/api.php/provide/vod` |
| 82.156.186.35 | 已撤回 | 0 | FAIL | 0/3 | not_run | 3 | `http://82.156.186.35:5678/api.php/provide/vod` |
| 99zy.pw | 已撤回 | 0 | FAIL | 0/3 | not_run | 3 | `http://99zy.pw/api.php/provide/vod` |
| aliys.cn | 已撤回 | 0 | FAIL | 0/3 | not_run | 3 | `http://aliys.cn:90/api.php/provide/vod` |
| anltv.cn | 已撤回 | 0 | FAIL | 0/3 | not_run | 3 | `http://anltv.cn/api.php/provide/vod` |
| api.11bat.com | 已撤回 | 0 | FAIL | 0/3 | not_run | 3 | `http://api.11bat.com/api.php/provide/vod` |
| 独播库 | 已撤回 | 0 | FAIL | 0/3 | not_run | 3 | `http://api.dbyunzy.com/api.php/provide/vod` |
| api.iixxzyapi.com | 已撤回 | 0 | FAIL | 0/3 | not_run | 3 | `http://api.iixxzyapi.com/inc/api.php` |
| 酷播资源 | 已撤回 | 0 | FAIL | 0/3 | not_run | 3 | `http://api.kbzyapi.com/inc/api.php` |
| 乐多资源网 | 已撤回 | 0 | FAIL | 0/3 | not_run | 3 | `http://api.leduozy.com/inc/api.php` |
| 麻雀资源 | 已撤回 | 0 | FAIL | 0/3 | not_run | 3 | `http://api.maquezy.com/inc/api.php` |
| api.nguonphim.tv | 已撤回 | 0 | FAIL | 0/3 | not_run | 3 | `http://api.nguonphim.tv/api.php/provide/vod` |
| 最新资源 | 已撤回 | 0 | FAIL | 0/3 | not_run | 3 | `http://api.zuixinapi.com/inc/api.php` |
| app.7en7.com | 已撤回 | 0 | FAIL | 0/3 | not_run | 3 | `http://app.7en7.com/api.php/provide/vod` |
| 畅视影视 | 已撤回 | 0 | FAIL | 0/3 | not_run | 3 | `http://app.reboju.net/api.php/provide/vod` |
| appimg.ssxmall.cn | 已撤回 | 0 | FAIL | 0/3 | not_run | 3 | `http://appimg.ssxmall.cn/api.php/provide/vod` |
| 小胡资源 | 已撤回 | 0 | FAIL | 0/3 | not_run | 4 | `http://c.xiaohu.icu/api.php/provide/vod` |
| 小胡资源 | 已撤回 | 0 | FAIL | 0/3 | not_run | 4 | `http://c.小胡.icu/api.php/provide/vod` |
| caiji.kuyun98.com | 已撤回 | 0 | FAIL | 0/3 | not_run | 3 | `http://caiji.kuyun98.com/inc/apidown.php` |
| 秒播资源 | 已撤回 | 0 | FAIL | 0/3 | not_run | 3 | `http://caiji.mb77.vip/inc/api.php` |
| caiji.nxflv.com | 已撤回 | 0 | FAIL | 0/3 | not_run | 3 | `http://caiji.nxflv.com/api.php/provide/vod` |
| 209 资源 | 已撤回 | 0 | FAIL | 0/3 | not_run | 3 | `http://cj.1156zy.com/inc/api.php` |
| 33uu资源 | 已撤回 | 0 | FAIL | 0/3 | not_run | 3 | `http://cj.1156zy.net/inc/api.php` |
| 123 资源 | 已撤回 | 0 | FAIL | 0/3 | not_run | 3 | `http://cj.123ku2.com:12315/inc/api.php` |
| 1186资源 | 已撤回 | 0 | FAIL | 0/3 | not_run | 3 | `http://cj.1886zy.co/inc/api.php` |
| 八戒资源 | 已撤回 | 0 | FAIL | 0/3 | not_run | 3 | `http://cj.bajiecaiji.com/inc/api.php` |
| cj.bajiecaiji.com | 已撤回 | 0 | FAIL | 0/3 | not_run | 3 | `http://cj.bajiecaiji.com/inc/apijson_vod.php` |
| cj.baozi66.top | 已撤回 | 0 | FAIL | 0/3 | not_run | 3 | `http://cj.baozi66.top:66/api.php/provide/vod` |
