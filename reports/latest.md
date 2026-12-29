# LibreTV 点播源猎手（仿 lx-hunter v2.1）检测报告

- **生成时间 (UTC)**：`2026-12-29T04:20:13.217876+00:00`
- **候选池总数**：`374`（L1 目录通过 `78` / L2 真实搜索通过 `64` / L3 播放流通过 `34`）
- **本次输出有效订阅源**：`63` 个（按质量分降序，上限 100）
- **搜索测试词**：`我的有罪之人、向往的冒险、凡人`
- **上游发现统计**：Feeds 成功 `32/32`（提取 `1195` 条，哈希去重跳过 `0`）；GitHub 仓库扫描 `12` 个（状态 `ok`，抓取文件 `65` 个，提取 `425` 条）

## 1. 状态变动摘要（连续 3 轮失败宽限机制）

- **新增入库**：`5` 个（火狐采集、虎牙资源站、虎牙采集、虎牙资源、虎牙资源）
- **宽限保留（单次抖动未满 3 轮）**：`11` 个（爱坤影视(streak=1)、金鹰影视(streak=2)、金鹰M3U8(streak=2)、无尽影视(streak=1)、无尽资源me(streak=1)、iKun资源(streak=1)、金鹰资源(streak=2)、IK(streak=1)、金鹰资源3(streak=2)、wujinapi无尽(streak=1)、无尽资源3(streak=1)）
- **连续失败满 3 轮自动撤回**：`0` 个（无）

## 2. 当前订阅有效源列表（按质量分排序）

| 排名 | 名称 | 质量分 | L1延迟 | L2搜索命中 | L3流校验 | 连续失败 | 接口地址 |
|---:|---|---:|---:|---:|---|---:|---|
| 1 | 魔都资源 | 100 | 317ms | 3/3 | m3u8+ts_0x47 | 0 | `https://www.mdzyapi.com/api.php/provide/vod` |
| 2 | 魔都动漫 | 95 | 775ms | 3/3 | m3u8+ts_0x47 | 0 | `https://caiji.moduapi.cc/api.php/provide/vod` |
| 3 | 如意资源 | 95 | 796ms | 3/3 | m3u8+ts_0x47 | 0 | `http://cj.rycjapi.com/api.php/provide/vod` |
| 4 | 魔都影视 | 95 | 1116ms | 3/3 | m3u8+ts_0x47 | 0 | `https://www.moduzy.com/api.php/provide/vod` |
| 5 | 如意资源 | 90 | 1492ms | 3/3 | m3u8+ts_0x47 | 0 | `https://cj.rycjapi.com/api.php/provide/vod` |
| 6 | 虎牙资源 | 88 | 107ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://www.huyaapi.com/api.php/provide/vod` |
| 7 | ext | 88 | 128ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://www.hongniuzy2.com/api.php/provide/vod/from/hnm3u8` |
| 8 | 虎牙资源 | 88 | 128ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://www.huyaapi.com/api.php/provide/vod/at/json` |
| 9 | 非凡采集 | 88 | 142ms | 2/3 | m3u8+ts_0x47 | 0 | `http://ffzy.tv/api.php/provide/vod` |
| 10 | 红牛采集 | 88 | 155ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://www.hongniuzy2.com/api.php/provide/vod` |
| 11 | 非凡二月红 | 88 | 175ms | 2/3 | m3u8+ts_0x47 | 0 | `http://ffzy5.tv/api.php/provide/vod` |
| 12 | 红牛M3U8 | 88 | 176ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `http://hongniuzy2.com/api.php/provide/vod/from/hnm3u8` |
| 13 | 虎牙采集 | 88 | 189ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://www.huyaapi.com/api.php/provide/vod/from/hym3u8` |
| 14 | 红牛资源站 | 88 | 199ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `http://hongniuzy2.com/api.php/provide/vod` |
| 15 | 非凡资源HTTPS | 88 | 210ms | 2/3 | m3u8+ts_0x47 | 0 | `https://ffzy5.tv/api.php/provide/vod` |
| 16 | 红牛资源3 | 88 | 223ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://www.hongniuzy3.com/api.php/provide/vod` |
| 17 | 无广非凡线 | 88 | 245ms | 2/3 | m3u8+ts_0x47 | 0 | `https://yonghu.ffzyapi8.com/api.php/provide/vod/from/ffm3u8/at/json` |
| 18 | 金鹰HTTP | 88 | 279ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `http://jinyingzy.com/provide/vod` |
| 19 | 樱花资源 | 88 | 361ms | 2/3 | m3u8+ts_0x47 | 0 | `https://yhzy.cc/api.php/provide/vod` |
| 20 | 金鹰点播 | 88 | 366ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://jinyingzy.com/api.php/provide/vod` |
| 21 | 360采集 | 85 | 3278ms | 3/3 | m3u8+aes_seg(16384B) | 0 | `https://360zy.com/api.php/provide/vod` |
| 22 | 爱奇艺资源 | 85 | 3345ms | 3/3 | m3u8+jpg_ts_disguise | 0 | `https://iqiyizyapi.com/api.php/provide/vod` |
| 23 | 暴风采集 | 83 | 513ms | 2/3 | m3u8+ts_0x47 | 0 | `https://bfzyapi.com/api.php/provide/vod` |
| 24 | 暴风资源 | 83 | 516ms | 2/3 | m3u8+ts_0x47 | 0 | `https://bfzy2.tv/api.php/provide/vod` |
| 25 | 非凡影视 | 83 | 551ms | 2/3 | m3u8+ts_0x47 | 0 | `https://cj.ffzyapi.com/api.php/provide/vod` |
| 26 | 暴风影音 | 83 | 561ms | 2/3 | m3u8+ts_0x47 | 0 | `https://app.bfzyapi.com/api.php/provide/vod` |
| 27 | 虎牙资源站 | 83 | 605ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://huyazy.net/api.php/provide/vod` |
| 28 | 非凡资源 | 83 | 767ms | 2/3 | m3u8+ts_0x47 | 0 | `http://ffzy1.tv/api.php/provide/vod` |
| 29 | 非凡资源 | 83 | 914ms | 2/3 | m3u8+ts_0x47 | 0 | `http://cj.ffzyapi.com/api.php/provide/vod` |
| 30 | 非凡API | 83 | 964ms | 2/3 | m3u8+ts_0x47 | 0 | `https://api.ffzyapi.com/api.php/provide/vod` |
| 31 | 大众资源 | 77 | 249ms | 1/3 | m3u8+aes_seg(16384B) | 0 | `https://cdn.dzzyapi.com/api.php/provide/vod` |
| 32 | 淘片资源mc10 | 77 | 482ms | 1/3 | m3u8+ts_0x47 | 0 | `https://taopianapi.com/cjapi/mc10/vod/json.html` |
| 33 | 淘片资源mc | 77 | 493ms | 1/3 | m3u8+ts_0x47 | 0 | `https://taopianapi.com/cjapi/mc/vod/json.html` |
| 34 | 电影天堂 | 75 | 254ms | 3/3 | play_HTTP403 | 0 | `http://caiji.dyttzyapi.com/api.php/provide/vod` |
| 35 | 360资源站 | 75 | 255ms | 3/3 | play_timeout | 0 | `https://360zyzz.com/api.php/provide/vod` |
| 36 | 量子资源 | 75 | 338ms | 3/3 | play_HTTP404 | 0 | `https://lzizy1.com/api.php/provide/vod` |
| 37 | 天堂资源 | 75 | 361ms | 3/3 | play_HTTP403 | 0 | `https://api.dyttcj.com/api.php/provide/vod` |
| 38 | iqiyi资源 | 73 | 5232ms | 2/3 | m3u8+jpg_ts_disguise | 0 | `https://www.iqiyizyapi.com/api.php/provide/vod` |
| 39 | 高清2K | 70 | 712ms | 3/3 | play_HTTP403 | 0 | `https://api.1080zyku.com/inc/apijson.php` |
| 40 | 优质资源 | 70 | 719ms | 3/3 | play_HTTP403 | 0 | `https://api.yzzy-api.com/inc/apijson.php` |
| 41 | 量子资源 | 70 | 731ms | 3/3 | play_HTTP404 | 0 | `http://cj.lziapi.com/api.php/provide/vod` |
| 42 | 优质资源 | 70 | 868ms | 3/3 | play_HTTP403 | 0 | `https://api.yyzy-tv.vip/inc/apijson.php` |
| 43 | 量子资源 | 70 | 936ms | 3/3 | play_HTTP404 | 0 | `https://cj.lzcaiji.com/api.php/provide/vod` |
| 44 | 量子直连 | 70 | 957ms | 3/3 | play_HTTP404 | 0 | `https://cj.lziapi.com/api.php/provide/vod` |
| 45 | 巨量资源 | 65 | 1433ms | 3/3 | play_HTTP403 | 0 | `https://api.juliang.live/api/provide/vod` |
| 46 | U酷资源 | 63 | 226ms | 2/3 | play_HTTP403 | 0 | `https://api.ukuapi.com/api.php/provide/vod` |
| 47 | U酷影视 | 63 | 330ms | 2/3 | play_HTTP403 | 0 | `https://api.ukuapi88.com/api.php/provide/vod` |
| 48 | 火狐采集 | 63 | 344ms | 2/3 | play_timeout | 0 | `https://hhzyapi.com/api.php/provide/vod` |
| 49 | 百度采集 | 63 | 352ms | 2/3 | play_HTTP403 | 0 | `https://api.apibdzy.com/api.php/provide/vod` |
| 50 | 量子資源 | 60 | 6800ms | 3/3 | play_HTTP404 | 0 | `http://cj.lziapi.com/api.php/provide/vod/from/lzm3u8` |
| 51 | 艾旦影视 | 48 | 2813ms | 2/3 | play_HTTP403 | 0 | `http://lovedan.net/api.php/provide/vod` |
| 52 | 艾旦影视 | 48 | 3162ms | 2/3 | play_HTTP403 | 0 | `https://lovedan.net/api.php/provide/vod` |
| 53 | iKun资源 | 75 | 144ms | 3/3 | play_RemoteDisconnected | 1 | `https://ikunzyapi.com/api.php/provide/vod` |
| 54 | IK | 75 | 196ms | 3/3 | play_RemoteDisconnected | 1 | `https://ikunzyapi.com/api.php/provide/vod/from/ikm3u8` |
| 55 | 爱坤影视 | 75 | 237ms | 3/3 | play_RemoteDisconnected | 1 | `https://ikunzyapi.com/api.php/provide/vod/from/ikm3u8/at/json` |
| 56 | 无尽资源me | 40 | 181ms | 0/3 | fake_unfiltered_search | 1 | `https://api.wujinapi.me/api.php/provide/vod` |
| 57 | wujinapi无尽 | 40 | 254ms | 0/3 | fake_unfiltered_search | 1 | `https://api.wujinapi.cc/api.php/provide/vod` |
| 58 | 无尽影视 | 40 | 269ms | 0/3 | fake_unfiltered_search | 1 | `https://api.wujinapi.com/api.php/provide/vod` |
| 59 | 无尽资源3 | 40 | 321ms | 0/3 | fake_unfiltered_search | 1 | `https://api.wujinapi.net/api.php/provide/vod` |
| 60 | 金鹰M3U8 | 10 | 0ms | 0/3 | not_run | 2 | `http://jyzyapi.com/provide/vod/from/jinyingm3u8` |
| 61 | 金鹰资源 | 10 | 0ms | 0/3 | not_run | 2 | `https://jyzyapi.com/api.php/provide/vod` |
| 62 | 金鹰影视 | 10 | 0ms | 0/3 | not_run | 2 | `https://jyzyapi.com/provide/vod` |
| 63 | 金鹰资源3 | 10 | 0ms | 0/3 | not_run | 2 | `https://jyzyapi.com/provide/vod/from/jinyingm3u8/at/json` |

## 3. 未入选 / 失效候选源诊断明细（Top 80）

| 名称 | 状态 | 质量分 | L1 | L2搜索 | L3流校验 | 连续失败 | 接口地址 |
|---|---|---:|---|---|---|---|---|
| 光速资源 | 已撤回 | 63 | OK(179ms) | 2/3 | play_RemoteDisconnected | 7 | `https://api.guangsuapi.com/api.php/provide/vod` |
| 新浪资源 | 已撤回 | 63 | OK(141ms) | 2/3 | play_RemoteDisconnected | 7 | `https://api.xinlangapi.com/xinlangapi.php/provide/vod` |
| 豪华采集 | 已撤回 | 63 | OK(259ms) | 2/3 | play_RemoteDisconnected | 7 | `https://hhzyapi.com/api.php/provide/vod/from/hhm3u8/at/json` |
| 极速采集 | 已撤回 | 63 | OK(154ms) | 2/3 | play_RemoteDisconnected | 5 | `https://jszyapi.com/api.php/provide/vod` |
| ext | 已撤回 | 63 | OK(112ms) | 2/3 | play_RemoteDisconnected | 5 | `https://jszyapi.com/api.php/provide/vod/from/jsm3u8` |
| 金鹰云播 | 已撤回 | 63 | OK(157ms) | 2/3 | not_m3u8(bad_ct:text/html) | 20 | `https://jyzyapi.com/provide/vod/from/jinyingyun/at/json` |
| 豪华资源 | 已撤回 | 58 | OK(759ms) | 2/3 | play_RemoteDisconnected | 7 | `https://haohuazy.com/api.php/provide/vod` |
| 速播采集 | 已撤回 | 58 | OK(893ms) | 2/3 | play_RemoteDisconnected | 7 | `https://subocj.com/api.php/provide/vod` |
| 速播资源站 | 已撤回 | 58 | OK(676ms) | 2/3 | play_RemoteDisconnected | 7 | `https://www.suboziyuan.net/api.php/provide/vod` |
| 建安资源站 | 已撤回 | 40 | OK(389ms) | 0/3 | fake_unfiltered_search | 5 | `http://154.219.117.232:9981/jacloudapi.php/provide/vod` |
| 1080资源库 | 已撤回 | 40 | OK(402ms) | 0/3 | fake_unfiltered_search | 5 | `https://api.1080zyku.com/inc/api_mac10.php` |
| 无水印资源网采集接口 | 已撤回 | 40 | OK(322ms) | 0/3 | search_non_json | 5 | `https://api.wsyzy.net/api.php/provide/vod` |
| 鸭鸭资源 | 已撤回 | 40 | OK(304ms) | 0/3 | search_non_json | 5 | `https://cj.yayazy.net/api.php/provide/vod` |
| 樱花动漫 | 已撤回 | 40 | OK(412ms) | 0/3 | search_HTTP403 | 30 | `https://m3u8.apiyhzy.com/api.php/provide/vod` |
| 索尼采集 | 已撤回 | 40 | OK(99ms) | 0/3 | search_non_json | 31 | `https://suoniapi.com/api.php/provide/vod` |
| 索尼资源 | 已撤回 | 40 | OK(123ms) | 0/3 | search_non_json | 5 | `https://suoniapi.com/api.php/provide/vod/from/snm3u8` |
| 索尼采集站 | 已撤回 | 40 | OK(269ms) | 0/3 | search_non_json | 5 | `https://suonizy.net/api.php/provide/vod` |
| 天涯影视 | 已撤回 | 40 | OK(188ms) | 0/3 | search_non_json | 5 | `https://tyyszy.com/api.php/provide/vod` |
| 天涯影视 | 已撤回 | 40 | OK(221ms) | 0/3 | search_non_json | 5 | `https://tyyszyapi.com/api.php/provide/vod` |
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
| api.iixxzyapi.com | 已撤回 | 0 | FAIL | 0/3 | not_run | 5 | `http://api.iixxzyapi.com/inc/api.php` |
| 酷播资源 | 已撤回 | 0 | FAIL | 0/3 | not_run | 5 | `http://api.kbzyapi.com/inc/api.php` |
| 乐多资源网 | 已撤回 | 0 | FAIL | 0/3 | not_run | 5 | `http://api.leduozy.com/inc/api.php` |
| 麻雀资源 | 已撤回 | 0 | FAIL | 0/3 | not_run | 5 | `http://api.maquezy.com/inc/api.php` |
| api.nguonphim.tv | 已撤回 | 0 | FAIL | 0/3 | not_run | 5 | `http://api.nguonphim.tv/api.php/provide/vod` |
| 最新资源 | 已撤回 | 0 | FAIL | 0/3 | not_run | 5 | `http://api.zuixinapi.com/inc/api.php` |
| app.7en7.com | 已撤回 | 0 | FAIL | 0/3 | not_run | 5 | `http://app.7en7.com/api.php/provide/vod` |
| 畅视影视 | 已撤回 | 0 | FAIL | 0/3 | not_run | 5 | `http://app.reboju.net/api.php/provide/vod` |
| appimg.ssxmall.cn | 已撤回 | 0 | FAIL | 0/3 | not_run | 5 | `http://appimg.ssxmall.cn/api.php/provide/vod` |
| 小胡资源 | 已撤回 | 0 | FAIL | 0/3 | not_run | 31 | `http://c.xiaohu.icu/api.php/provide/vod` |
| 小胡资源 | 已撤回 | 0 | FAIL | 0/3 | not_run | 5 | `http://c.小胡.icu/api.php/provide/vod` |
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
| 极速官采 | 已撤回 | 0 | FAIL | 0/3 | not_run | 5 | `http://gc.zhuijuba.vip/api.php/provide/vod` |
| hszy.vip | 已撤回 | 0 | FAIL | 0/3 | not_run | 5 | `http://hszy.vip/api.php/provide/vod` |
| i.ledu8.cn | 已撤回 | 0 | FAIL | 0/3 | not_run | 5 | `http://i.ledu8.cn/api.php/provide/vod` |
| id190.tpddns.cn | 已撤回 | 0 | FAIL | 0/3 | not_run | 5 | `http://id190.tpddns.cn:81/mogai_api.php/provide/vod` |
| jx4.xyui.top | 已撤回 | 0 | FAIL | 0/3 | not_run | 5 | `http://jx4.xyui.top:7001/api.php/provide/vod` |
| lb.gbxy.net.cn | 已撤回 | 0 | FAIL | 0/3 | not_run | 5 | `http://lb.gbxy.net.cn/api.php/provide/vod` |
| luobu.yss6080.com | 已撤回 | 0 | FAIL | 0/3 | not_run | 5 | `http://luobu.yss6080.com/api.php/provide/vod` |
| lz0716.com | 已撤回 | 0 | FAIL | 0/3 | not_run | 5 | `http://lz0716.com/api.php/provide/vod` |
| 色色 | 已撤回 | 0 | FAIL | 0/3 | not_run | 5 | `http://m.7777688.com/inc/api.php` |
| mytvhome.xyz | 已撤回 | 0 | FAIL | 0/3 | not_run | 5 | `http://mytvhome.xyz/api.php/provide/vod` |
| newtv.yanaifei.cn | 已撤回 | 0 | FAIL | 0/3 | not_run | 5 | `http://newtv.yanaifei.cn/api.php/provide/vod` |
| rctv.top | 已撤回 | 0 | FAIL | 0/3 | not_run | 5 | `http://rctv.top/api.php/provide/vod` |
| sdzyapi.com | 已撤回 | 0 | FAIL | 0/3 | not_run | 5 | `http://sdzyapi.com/api.php/provide/vod` |
| 色色 | 已撤回 | 0 | FAIL | 0/3 | not_run | 5 | `http://secj8.com/inc/api.php` |
