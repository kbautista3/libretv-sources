# LibreTV 点播源猎手（仿 lx-hunter v2.1）检测报告

- **生成时间 (UTC)**：`2026-12-30T02:54:17.855227+00:00`
- **候选池总数**：`381`（L1 目录通过 `89` / L2 真实搜索通过 `73` / L3 播放流通过 `38`）
- **本次输出有效订阅源**：`63` 个（按质量分降序，上限 100）
- **搜索测试词**：`我的有罪之人、向往的冒险、凡人`
- **上游发现统计**：Feeds 成功 `32/32`（提取 `1190` 条，哈希去重跳过 `0`）；GitHub 仓库扫描 `12` 个（状态 `ok`，抓取文件 `65` 个，提取 `425` 条）

## 1. 状态变动摘要（连续 3 轮失败宽限机制）

- **新增入库**：`0` 个（无）
- **宽限保留（单次抖动未满 3 轮）**：`11` 个（火狐采集(streak=1)、无尽影视(streak=2)、无尽资源me(streak=2)、虎牙资源站(streak=1)、艾旦影视(streak=1)、艾旦影视(streak=1)、虎牙采集(streak=1)、虎牙资源(streak=1)、虎牙资源(streak=1)、wujinapi无尽(streak=2)、无尽资源3(streak=2)）
- **连续失败满 3 轮自动撤回**：`0` 个（无）

## 2. 当前订阅有效源列表（按质量分排序）

| 排名 | 名称 | 质量分 | L1延迟 | L2搜索命中 | L3流校验 | 连续失败 | 接口地址 |
|---:|---|---:|---:|---:|---|---:|---|
| 1 | IK | 100 | 102ms | 3/3 | m3u8+ts_0x47 | 0 | `https://ikunzyapi.com/api.php/provide/vod/from/ikm3u8` |
| 2 | iKun资源 | 100 | 144ms | 3/3 | m3u8+ts_0x47 | 0 | `https://ikunzyapi.com/api.php/provide/vod` |
| 3 | 爱坤影视 | 100 | 218ms | 3/3 | m3u8+ts_0x47 | 0 | `https://ikunzyapi.com/api.php/provide/vod/from/ikm3u8/at/json` |
| 4 | 360资源站 | 100 | 299ms | 3/3 | m3u8+aes_seg(16384B) | 0 | `https://360zyzz.com/api.php/provide/vod` |
| 5 | 魔都动漫 | 100 | 378ms | 3/3 | m3u8+ts_0x47 | 0 | `https://caiji.moduapi.cc/api.php/provide/vod` |
| 6 | 魔都资源 | 100 | 401ms | 3/3 | m3u8+ts_0x47 | 0 | `https://www.mdzyapi.com/api.php/provide/vod` |
| 7 | 360采集 | 95 | 680ms | 3/3 | m3u8+aes_seg(16384B) | 0 | `https://360zy.com/api.php/provide/vod` |
| 8 | 如意资源 | 95 | 694ms | 3/3 | m3u8+ts_0x47 | 0 | `http://cj.rycjapi.com/api.php/provide/vod` |
| 9 | 爱奇艺资源 | 95 | 984ms | 3/3 | m3u8+jpg_ts_disguise | 0 | `https://iqiyizyapi.com/api.php/provide/vod` |
| 10 | 魔都影视 | 95 | 1004ms | 3/3 | m3u8+ts_0x47 | 0 | `https://www.moduzy.com/api.php/provide/vod` |
| 11 | iqiyi资源 | 95 | 1018ms | 3/3 | m3u8+jpg_ts_disguise | 0 | `https://www.iqiyizyapi.com/api.php/provide/vod` |
| 12 | 如意资源 | 90 | 1326ms | 3/3 | m3u8+ts_0x47 | 0 | `https://cj.rycjapi.com/api.php/provide/vod` |
| 13 | 金鹰资源 | 88 | 36ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://jyzyapi.com/api.php/provide/vod` |
| 14 | 金鹰M3U8 | 88 | 41ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `http://jyzyapi.com/provide/vod/from/jinyingm3u8` |
| 15 | 金鹰资源3 | 88 | 42ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://jyzyapi.com/provide/vod/from/jinyingm3u8/at/json` |
| 16 | 金鹰影视 | 88 | 112ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://jyzyapi.com/provide/vod` |
| 17 | 红牛采集 | 88 | 135ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://www.hongniuzy2.com/api.php/provide/vod` |
| 18 | 非凡采集 | 88 | 140ms | 2/3 | m3u8+ts_0x47 | 0 | `http://ffzy.tv/api.php/provide/vod` |
| 19 | ext | 88 | 157ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://www.hongniuzy2.com/api.php/provide/vod/from/hnm3u8` |
| 20 | 非凡二月红 | 88 | 176ms | 2/3 | m3u8+ts_0x47 | 0 | `http://ffzy5.tv/api.php/provide/vod` |
| 21 | 非凡资源HTTPS | 88 | 176ms | 2/3 | m3u8+ts_0x47 | 0 | `https://ffzy5.tv/api.php/provide/vod` |
| 22 | 非凡资源 | 88 | 193ms | 2/3 | m3u8+ts_0x47 | 0 | `http://ffzy1.tv/api.php/provide/vod` |
| 23 | 金鹰点播 | 88 | 202ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://jinyingzy.com/api.php/provide/vod` |
| 24 | 无广非凡线 | 88 | 211ms | 2/3 | m3u8+ts_0x47 | 0 | `https://yonghu.ffzyapi8.com/api.php/provide/vod/from/ffm3u8/at/json` |
| 25 | 金鹰HTTP | 88 | 215ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `http://jinyingzy.com/provide/vod` |
| 26 | 暴风资源 | 88 | 249ms | 2/3 | m3u8+ts_0x47 | 0 | `https://bfzy2.tv/api.php/provide/vod` |
| 27 | 红牛资源3 | 88 | 262ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://www.hongniuzy3.com/api.php/provide/vod` |
| 28 | 红牛资源站 | 88 | 293ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `http://hongniuzy2.com/api.php/provide/vod` |
| 29 | 红牛M3U8 | 88 | 308ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `http://hongniuzy2.com/api.php/provide/vod/from/hnm3u8` |
| 30 | 暴风影音 | 88 | 400ms | 2/3 | m3u8+ts_0x47 | 0 | `https://app.bfzyapi.com/api.php/provide/vod` |
| 31 | 樱花资源 | 88 | 441ms | 2/3 | m3u8+ts_0x47 | 0 | `https://yhzy.cc/api.php/provide/vod` |
| 32 | 暴风采集 | 88 | 449ms | 2/3 | m3u8+ts_0x47 | 0 | `https://bfzyapi.com/api.php/provide/vod` |
| 33 | 非凡影视 | 88 | 469ms | 2/3 | m3u8+ts_0x47 | 0 | `https://cj.ffzyapi.com/api.php/provide/vod` |
| 34 | 非凡资源 | 83 | 823ms | 2/3 | m3u8+ts_0x47 | 0 | `http://cj.ffzyapi.com/api.php/provide/vod` |
| 35 | 非凡API | 83 | 831ms | 2/3 | m3u8+ts_0x47 | 0 | `https://api.ffzyapi.com/api.php/provide/vod` |
| 36 | 大众资源 | 77 | 175ms | 1/3 | m3u8+aes_seg(16384B) | 0 | `https://cdn.dzzyapi.com/api.php/provide/vod` |
| 37 | 淘片资源mc10 | 77 | 332ms | 1/3 | m3u8+ts_0x47 | 0 | `https://taopianapi.com/cjapi/mc10/vod/json.html` |
| 38 | 淘片资源mc | 77 | 488ms | 1/3 | m3u8+ts_0x47 | 0 | `https://taopianapi.com/cjapi/mc/vod/json.html` |
| 39 | 优质资源 | 75 | 364ms | 3/3 | play_HTTP403 | 0 | `https://api.yyzy-tv.vip/inc/apijson.php` |
| 40 | 天堂资源 | 75 | 385ms | 3/3 | play_HTTP403 | 0 | `https://api.dyttcj.com/api.php/provide/vod` |
| 41 | 量子資源 | 75 | 391ms | 3/3 | play_HTTP404 | 0 | `http://cj.lziapi.com/api.php/provide/vod/from/lzm3u8` |
| 42 | 高清2K | 75 | 424ms | 3/3 | play_HTTP403 | 0 | `https://api.1080zyku.com/inc/apijson.php` |
| 43 | 量子资源 | 75 | 426ms | 3/3 | play_HTTP404 | 0 | `https://lzizy1.com/api.php/provide/vod` |
| 44 | 电影天堂 | 70 | 551ms | 3/3 | play_HTTP403 | 0 | `http://caiji.dyttzyapi.com/api.php/provide/vod` |
| 45 | 优质资源 | 70 | 593ms | 3/3 | play_HTTP403 | 0 | `https://api.yzzy-api.com/inc/apijson.php` |
| 46 | 量子资源 | 70 | 794ms | 3/3 | play_HTTP404 | 0 | `https://cj.lzcaiji.com/api.php/provide/vod` |
| 47 | 量子资源 | 70 | 805ms | 3/3 | play_HTTP404 | 0 | `http://cj.lziapi.com/api.php/provide/vod` |
| 48 | 量子直连 | 70 | 1129ms | 3/3 | play_HTTP404 | 0 | `https://cj.lziapi.com/api.php/provide/vod` |
| 49 | 巨量资源 | 65 | 1212ms | 3/3 | play_HTTP403 | 0 | `https://api.juliang.live/api/provide/vod` |
| 50 | U酷资源 | 63 | 156ms | 2/3 | play_HTTP403 | 0 | `https://api.ukuapi.com/api.php/provide/vod` |
| 51 | U酷影视 | 63 | 156ms | 2/3 | play_HTTP403 | 0 | `https://api.ukuapi88.com/api.php/provide/vod` |
| 52 | 百度采集 | 63 | 207ms | 2/3 | play_HTTP403 | 0 | `https://api.apibdzy.com/api.php/provide/vod` |
| 53 | 虎牙资源 | 63 | 68ms | 2/3 | play_RemoteDisconnected | 1 | `https://www.huyaapi.com/api.php/provide/vod/at/json` |
| 54 | 虎牙采集 | 63 | 108ms | 2/3 | play_RemoteDisconnected | 1 | `https://www.huyaapi.com/api.php/provide/vod/from/hym3u8` |
| 55 | 虎牙资源 | 63 | 119ms | 2/3 | play_RemoteDisconnected | 1 | `https://www.huyaapi.com/api.php/provide/vod` |
| 56 | 虎牙资源站 | 63 | 198ms | 2/3 | play_RemoteDisconnected | 1 | `https://huyazy.net/api.php/provide/vod` |
| 57 | 火狐采集 | 63 | 236ms | 2/3 | play_RemoteDisconnected | 1 | `https://hhzyapi.com/api.php/provide/vod` |
| 58 | wujinapi无尽 | 40 | 96ms | 0/3 | fake_unfiltered_search | 2 | `https://api.wujinapi.cc/api.php/provide/vod` |
| 59 | 无尽资源me | 40 | 104ms | 0/3 | fake_unfiltered_search | 2 | `https://api.wujinapi.me/api.php/provide/vod` |
| 60 | 无尽影视 | 40 | 119ms | 0/3 | fake_unfiltered_search | 2 | `https://api.wujinapi.com/api.php/provide/vod` |
| 61 | 无尽资源3 | 40 | 194ms | 0/3 | fake_unfiltered_search | 2 | `https://api.wujinapi.net/api.php/provide/vod` |
| 62 | 艾旦影视 | 10 | 0ms | 0/3 | not_run | 1 | `http://lovedan.net/api.php/provide/vod` |
| 63 | 艾旦影视 | 10 | 0ms | 0/3 | not_run | 1 | `https://lovedan.net/api.php/provide/vod` |

## 3. 未入选 / 失效候选源诊断明细（Top 80）

| 名称 | 状态 | 质量分 | L1 | L2搜索 | L3流校验 | 连续失败 | 接口地址 |
|---|---|---:|---|---|---|---|---|
| 光速资源 | 未达标 | 63 | OK(91ms) | 2/3 | play_RemoteDisconnected | 1 | `http://api.guangsuapi.com/api.php/provide/vod/from/gsm3u8` |
| TV-新浪资源 | 未达标 | 63 | OK(166ms) | 2/3 | play_RemoteDisconnected | 1 | `http://api.xinlangapi.com/xinlangapi.php/provide/vod` |
| 光速资源 | 已撤回 | 63 | OK(84ms) | 2/3 | play_RemoteDisconnected | 8 | `https://api.guangsuapi.com/api.php/provide/vod` |
| ext | 未达标 | 63 | OK(35ms) | 2/3 | play_RemoteDisconnected | 1 | `https://api.guangsuapi.com/api.php/provide/vod/from/gsm3u8` |
| 新浪资源 | 已撤回 | 63 | OK(292ms) | 2/3 | play_RemoteDisconnected | 8 | `https://api.xinlangapi.com/xinlangapi.php/provide/vod` |
| ext | 未达标 | 63 | OK(207ms) | 2/3 | play_RemoteDisconnected | 1 | `https://hhzyapi.com/api.php/provide/vod/from/hhm3u8` |
| 极速采集 | 已撤回 | 63 | OK(159ms) | 2/3 | play_RemoteDisconnected | 6 | `https://jszyapi.com/api.php/provide/vod` |
| ext | 已撤回 | 63 | OK(417ms) | 2/3 | play_RemoteDisconnected | 6 | `https://jszyapi.com/api.php/provide/vod/from/jsm3u8` |
| 金鹰云播 | 已撤回 | 63 | OK(81ms) | 2/3 | not_m3u8(bad_ct:text/html) | 21 | `https://jyzyapi.com/provide/vod/from/jinyingyun/at/json` |
| 速播资源 | 未达标 | 63 | OK(421ms) | 2/3 | play_RemoteDisconnected | 1 | `https://subocaiji.com/api.php/provide/vod` |
| 速播采集 | 已撤回 | 63 | OK(103ms) | 2/3 | play_RemoteDisconnected | 8 | `https://subocj.com/api.php/provide/vod` |
| ext | 未达标 | 58 | OK(587ms) | 2/3 | play_RemoteDisconnected | 1 | `https://api.xinlangapi.com/xinlangapi.php/provide/vod/from/xlm3u8` |
| 豪华资源 | 已撤回 | 58 | OK(605ms) | 2/3 | play_RemoteDisconnected | 8 | `https://haohuazy.com/api.php/provide/vod` |
| 豪华采集 | 已撤回 | 58 | OK(550ms) | 2/3 | play_RemoteDisconnected | 8 | `https://hhzyapi.com/api.php/provide/vod/from/hhm3u8/at/json` |
| ext | 未达标 | 58 | OK(567ms) | 2/3 | play_RemoteDisconnected | 1 | `https://subocaiji.com/api.php/provide/vod/from/subm3u8` |
| 速播资源站 | 已撤回 | 58 | OK(602ms) | 2/3 | play_RemoteDisconnected | 8 | `https://www.suboziyuan.net/api.php/provide/vod` |
| 建安资源站 | 已撤回 | 40 | OK(295ms) | 0/3 | fake_unfiltered_search | 6 | `http://154.219.117.232:9981/jacloudapi.php/provide/vod` |
| 1080资源库 | 已撤回 | 40 | OK(255ms) | 0/3 | fake_unfiltered_search | 6 | `https://api.1080zyku.com/inc/api_mac10.php` |
| 无水印资源网采集接口 | 已撤回 | 40 | OK(214ms) | 0/3 | search_non_json | 6 | `https://api.wsyzy.net/api.php/provide/vod` |
| 樱花动漫 | 已撤回 | 40 | OK(296ms) | 0/3 | search_HTTP403 | 31 | `https://m3u8.apiyhzy.com/api.php/provide/vod` |
| 索尼采集 | 已撤回 | 40 | OK(274ms) | 0/3 | search_non_json | 32 | `https://suoniapi.com/api.php/provide/vod` |
| 索尼资源 | 已撤回 | 40 | OK(394ms) | 0/3 | search_non_json | 6 | `https://suoniapi.com/api.php/provide/vod/from/snm3u8` |
| 索尼采集站 | 已撤回 | 40 | OK(317ms) | 0/3 | search_non_json | 6 | `https://suonizy.net/api.php/provide/vod` |
| 天涯影视 | 已撤回 | 40 | OK(146ms) | 0/3 | search_non_json | 6 | `https://tyyszy.com/api.php/provide/vod` |
| 天涯影视 | 已撤回 | 40 | OK(274ms) | 0/3 | search_non_json | 6 | `https://tyyszyapi.com/api.php/provide/vod` |
| 茅台资源 | 已撤回 | 35 | OK(1091ms) | 0/3 | code=1002 | 6 | `https://caiji.maotaizy.cc/api.php/provide/vod` |
| 茅台资源站 | 已撤回 | 35 | OK(1138ms) | 0/3 | code=1002 | 6 | `https://mtzy5.com/api.php/provide/vod` |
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
| 小胡资源 | 已撤回 | 0 | FAIL | 0/3 | not_run | 32 | `http://c.xiaohu.icu/api.php/provide/vod` |
| 小胡资源 | 已撤回 | 0 | FAIL | 0/3 | not_run | 6 | `http://c.小胡.icu/api.php/provide/vod` |
| caiji.kuyun98.com | 已撤回 | 0 | FAIL | 0/3 | not_run | 6 | `http://caiji.kuyun98.com/inc/apidown.php` |
| 秒播资源 | 已撤回 | 0 | FAIL | 0/3 | not_run | 6 | `http://caiji.mb77.vip/inc/api.php` |
| caiji.nxflv.com | 已撤回 | 0 | FAIL | 0/3 | not_run | 6 | `http://caiji.nxflv.com/api.php/provide/vod` |
| 209 资源 | 已撤回 | 0 | FAIL | 0/3 | not_run | 6 | `http://cj.1156zy.com/inc/api.php` |
| 33uu资源 | 已撤回 | 0 | FAIL | 0/3 | not_run | 6 | `http://cj.1156zy.net/inc/api.php` |
| 123 资源 | 已撤回 | 0 | FAIL | 0/3 | not_run | 6 | `http://cj.123ku2.com:12315/inc/api.php` |
| 1186资源 | 已撤回 | 0 | FAIL | 0/3 | not_run | 6 | `http://cj.1886zy.co/inc/api.php` |
| 八戒资源 | 已撤回 | 0 | FAIL | 0/3 | not_run | 6 | `http://cj.bajiecaiji.com/inc/api.php` |
| cj.bajiecaiji.com | 已撤回 | 0 | FAIL | 0/3 | not_run | 6 | `http://cj.bajiecaiji.com/inc/apijson_vod.php` |
| cj.baozi66.top | 已撤回 | 0 | FAIL | 0/3 | not_run | 6 | `http://cj.baozi66.top:66/api.php/provide/vod` |
| cj.leduocaiji.com | 已撤回 | 0 | FAIL | 0/3 | not_run | 6 | `http://cj.leduocaiji.com/inc/api.php` |
| OK 资源 | 已撤回 | 0 | FAIL | 0/3 | not_run | 6 | `http://cj.okzy.tv/inc/api.php` |
| cj.okzy.tv | 已撤回 | 0 | FAIL | 0/3 | not_run | 6 | `http://cj.okzy.tv/inc/apidown.php` |
| 新浪资源 | 已撤回 | 0 | FAIL | 0/3 | not_run | 6 | `http://cj.xinlangzy.com/api.php/provide/vod` |
| 永久资源 | 已撤回 | 0 | FAIL | 0/3 | not_run | 6 | `http://cj.yongjiuzyw.com/inc/api.php` |
| 狼少年 | 已撤回 | 0 | FAIL | 0/3 | not_run | 6 | `http://cjmygzy.com/inc/api.php` |
| eh.tvzy.cc | 已撤回 | 0 | FAIL | 0/3 | not_run | 6 | `http://eh.tvzy.cc/api.php/provide/vod` |
| 极速官采 | 已撤回 | 0 | FAIL | 0/3 | not_run | 6 | `http://gc.zhuijuba.vip/api.php/provide/vod` |
| hszy.vip | 已撤回 | 0 | FAIL | 0/3 | not_run | 6 | `http://hszy.vip/api.php/provide/vod` |
| i.ledu8.cn | 已撤回 | 0 | FAIL | 0/3 | not_run | 6 | `http://i.ledu8.cn/api.php/provide/vod` |
| id190.tpddns.cn | 已撤回 | 0 | FAIL | 0/3 | not_run | 6 | `http://id190.tpddns.cn:81/mogai_api.php/provide/vod` |
| jx4.xyui.top | 已撤回 | 0 | FAIL | 0/3 | not_run | 6 | `http://jx4.xyui.top:7001/api.php/provide/vod` |
| lb.gbxy.net.cn | 已撤回 | 0 | FAIL | 0/3 | not_run | 6 | `http://lb.gbxy.net.cn/api.php/provide/vod` |
