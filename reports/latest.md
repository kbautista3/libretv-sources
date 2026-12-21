# LibreTV 点播源猎手（仿 lx-hunter v2.1）检测报告

- **生成时间 (UTC)**：`2026-12-21T01:28:44.699375+00:00`
- **候选池总数**：`382`（L1 目录通过 `98` / L2 真实搜索通过 `76` / L3 播放流通过 `32`）
- **本次输出有效订阅源**：`57` 个（按质量分降序，上限 100）
- **搜索测试词**：`我的有罪之人、向往的冒险、凡人`
- **上游发现统计**：Feeds 成功 `32/32`（提取 `1213` 条，哈希去重跳过 `0`）；GitHub 仓库扫描 `12` 个（状态 `ok`，抓取文件 `65` 个，提取 `427` 条）

## 1. 状态变动摘要（连续 3 轮失败宽限机制）

- **新增入库**：`7` 个（无尽影视、无尽资源me、最大资源、最大点播、最大资源站、wujinapi无尽、无尽资源3）
- **宽限保留（单次抖动未满 3 轮）**：`5` 个（爱坤影视(streak=1)、U酷影视(streak=1)、iKun资源(streak=1)、U酷资源(streak=1)、IK(streak=1)）
- **连续失败满 3 轮自动撤回**：`3` 个（猫眼资源top、猫眼资源com、艾旦影视）

## 2. 当前订阅有效源列表（按质量分排序）

| 排名 | 名称 | 质量分 | L1延迟 | L2搜索命中 | L3流校验 | 连续失败 | 接口地址 |
|---:|---|---:|---:|---:|---|---:|---|
| 1 | 360资源站 | 100 | 285ms | 3/3 | m3u8+aes_seg(16384B) | 0 | `https://360zyzz.com/api.php/provide/vod` |
| 2 | 魔都动漫 | 95 | 528ms | 3/3 | m3u8+ts_0x47 | 0 | `https://caiji.moduapi.cc/api.php/provide/vod` |
| 3 | 魔都资源 | 95 | 633ms | 3/3 | m3u8+ts_0x47 | 0 | `https://www.mdzyapi.com/api.php/provide/vod` |
| 4 | 360采集 | 95 | 736ms | 3/3 | m3u8+aes_seg(16384B) | 0 | `https://360zy.com/api.php/provide/vod` |
| 5 | 魔都影视 | 95 | 750ms | 3/3 | m3u8+ts_0x47 | 0 | `https://www.moduzy.com/api.php/provide/vod` |
| 6 | iqiyi资源 | 95 | 856ms | 3/3 | m3u8+jpg_ts_disguise | 0 | `https://www.iqiyizyapi.com/api.php/provide/vod` |
| 7 | 爱奇艺资源 | 95 | 876ms | 3/3 | m3u8+jpg_ts_disguise | 0 | `https://iqiyizyapi.com/api.php/provide/vod` |
| 8 | 如意资源 | 95 | 1069ms | 3/3 | m3u8+ts_0x47 | 0 | `http://cj.rycjapi.com/api.php/provide/vod` |
| 9 | 如意资源 | 90 | 1588ms | 3/3 | m3u8+ts_0x47 | 0 | `https://cj.rycjapi.com/api.php/provide/vod` |
| 10 | 金鹰资源 | 88 | 51ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://jyzyapi.com/api.php/provide/vod` |
| 11 | 金鹰资源3 | 88 | 53ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://jyzyapi.com/provide/vod/from/jinyingm3u8/at/json` |
| 12 | 金鹰影视 | 88 | 79ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://jyzyapi.com/provide/vod` |
| 13 | 金鹰M3U8 | 88 | 119ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `http://jyzyapi.com/provide/vod/from/jinyingm3u8` |
| 14 | 非凡二月红 | 88 | 160ms | 2/3 | m3u8+ts_0x47 | 0 | `http://ffzy5.tv/api.php/provide/vod` |
| 15 | 红牛采集 | 88 | 187ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://www.hongniuzy2.com/api.php/provide/vod` |
| 16 | ext | 88 | 199ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://www.hongniuzy2.com/api.php/provide/vod/from/hnm3u8` |
| 17 | 红牛资源站 | 88 | 204ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `http://hongniuzy2.com/api.php/provide/vod` |
| 18 | 非凡资源HTTPS | 88 | 245ms | 2/3 | m3u8+ts_0x47 | 0 | `https://ffzy5.tv/api.php/provide/vod` |
| 19 | 金鹰HTTP | 88 | 260ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `http://jinyingzy.com/provide/vod` |
| 20 | 无广非凡线 | 88 | 260ms | 2/3 | m3u8+ts_0x47 | 0 | `https://yonghu.ffzyapi8.com/api.php/provide/vod/from/ffm3u8/at/json` |
| 21 | 红牛资源3 | 88 | 287ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://www.hongniuzy3.com/api.php/provide/vod` |
| 22 | 红牛M3U8 | 88 | 291ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `http://hongniuzy2.com/api.php/provide/vod/from/hnm3u8` |
| 23 | 樱花资源 | 88 | 301ms | 2/3 | m3u8+ts_0x47 | 0 | `https://yhzy.cc/api.php/provide/vod` |
| 24 | 金鹰点播 | 88 | 340ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://jinyingzy.com/api.php/provide/vod` |
| 25 | 非凡影视 | 88 | 426ms | 2/3 | m3u8+ts_0x47 | 0 | `https://cj.ffzyapi.com/api.php/provide/vod` |
| 26 | 非凡资源 | 83 | 620ms | 2/3 | m3u8+ts_0x47 | 0 | `http://ffzy1.tv/api.php/provide/vod` |
| 27 | 非凡采集 | 83 | 627ms | 2/3 | m3u8+ts_0x47 | 0 | `http://ffzy.tv/api.php/provide/vod` |
| 28 | 非凡资源 | 83 | 758ms | 2/3 | m3u8+ts_0x47 | 0 | `http://cj.ffzyapi.com/api.php/provide/vod` |
| 29 | 非凡API | 78 | 1509ms | 2/3 | m3u8+ts_0x47 | 0 | `https://api.ffzyapi.com/api.php/provide/vod` |
| 30 | 大众资源 | 77 | 234ms | 1/3 | m3u8+aes_seg(16384B) | 0 | `https://cdn.dzzyapi.com/api.php/provide/vod` |
| 31 | 淘片资源mc10 | 77 | 453ms | 1/3 | m3u8+ts_0x47 | 0 | `https://taopianapi.com/cjapi/mc10/vod/json.html` |
| 32 | 电影天堂 | 75 | 337ms | 3/3 | play_HTTP403 | 0 | `http://caiji.dyttzyapi.com/api.php/provide/vod` |
| 33 | 量子资源 | 75 | 372ms | 3/3 | play_HTTP404 | 0 | `https://lzizy1.com/api.php/provide/vod` |
| 34 | 天堂资源 | 75 | 392ms | 3/3 | play_HTTP403 | 0 | `https://api.dyttcj.com/api.php/provide/vod` |
| 35 | 淘片资源mc | 72 | 641ms | 1/3 | m3u8+ts_0x47 | 0 | `https://taopianapi.com/cjapi/mc/vod/json.html` |
| 36 | 量子資源 | 70 | 625ms | 3/3 | play_HTTP404 | 0 | `http://cj.lziapi.com/api.php/provide/vod/from/lzm3u8` |
| 37 | 优质资源 | 70 | 644ms | 3/3 | play_HTTP403 | 0 | `https://api.yyzy-tv.vip/inc/apijson.php` |
| 38 | 高清2K | 70 | 732ms | 3/3 | play_HTTP403 | 0 | `https://api.1080zyku.com/inc/apijson.php` |
| 39 | 优质资源 | 70 | 733ms | 3/3 | play_HTTP403 | 0 | `https://api.yzzy-api.com/inc/apijson.php` |
| 40 | 量子资源 | 70 | 814ms | 3/3 | play_HTTP404 | 0 | `http://cj.lziapi.com/api.php/provide/vod` |
| 41 | 量子直连 | 70 | 1065ms | 3/3 | play_HTTP404 | 0 | `https://cj.lziapi.com/api.php/provide/vod` |
| 42 | 量子资源 | 65 | 1361ms | 3/3 | play_HTTP404 | 0 | `https://cj.lzcaiji.com/api.php/provide/vod` |
| 43 | 巨量资源 | 65 | 1544ms | 3/3 | play_HTTP403 | 0 | `https://api.juliang.live/api/provide/vod` |
| 44 | 百度采集 | 63 | 305ms | 2/3 | play_HTTP403 | 0 | `https://api.apibdzy.com/api.php/provide/vod` |
| 45 | wujinapi无尽 | 52 | 89ms | 1/3 | play_HTTP403 | 0 | `https://api.wujinapi.cc/api.php/provide/vod` |
| 46 | 无尽影视 | 52 | 99ms | 1/3 | play_HTTP403 | 0 | `https://api.wujinapi.com/api.php/provide/vod` |
| 47 | 无尽资源me | 52 | 209ms | 1/3 | play_HTTP403 | 0 | `https://api.wujinapi.me/api.php/provide/vod` |
| 48 | 最大资源站 | 52 | 231ms | 1/3 | play_HTTP403 | 0 | `http://zuidazy.me/api.php/provide/vod` |
| 49 | 无尽资源3 | 52 | 279ms | 1/3 | play_HTTP403 | 0 | `https://api.wujinapi.net/api.php/provide/vod` |
| 50 | 最大资源 | 52 | 292ms | 1/3 | play_HTTP403 | 0 | `https://api.zuidapi.com/api.php/provide/vod` |
| 51 | 最大点播 | 52 | 314ms | 1/3 | play_HTTP403 | 0 | `https://zuidazy.me/api.php/provide/vod` |
| 52 | 艾旦影视 | 37 | 4048ms | 1/3 | play_HTTP403 | 0 | `https://lovedan.net/api.php/provide/vod` |
| 53 | IK | 75 | 147ms | 3/3 | play_RemoteDisconnected | 1 | `https://ikunzyapi.com/api.php/provide/vod/from/ikm3u8` |
| 54 | iKun资源 | 75 | 228ms | 3/3 | play_RemoteDisconnected | 1 | `https://ikunzyapi.com/api.php/provide/vod` |
| 55 | 爱坤影视 | 75 | 442ms | 3/3 | play_RemoteDisconnected | 1 | `https://ikunzyapi.com/api.php/provide/vod/from/ikm3u8/at/json` |
| 56 | U酷资源 | 10 | 0ms | 0/3 | not_run | 1 | `https://api.ukuapi.com/api.php/provide/vod` |
| 57 | U酷影视 | 10 | 0ms | 0/3 | not_run | 1 | `https://api.ukuapi88.com/api.php/provide/vod` |

## 3. 未入选 / 失效候选源诊断明细（Top 80）

| 名称 | 状态 | 质量分 | L1 | L2搜索 | L3流校验 | 连续失败 | 接口地址 |
|---|---|---:|---|---|---|---|---|
| 光速资源 | 已撤回 | 63 | OK(164ms) | 2/3 | play_RemoteDisconnected | 6 | `http://api.guangsuapi.com/api.php/provide/vod/from/gsm3u8` |
| TV-新浪资源 | 已撤回 | 63 | OK(154ms) | 2/3 | play_RemoteDisconnected | 6 | `http://api.xinlangapi.com/xinlangapi.php/provide/vod` |
| 光速资源 | 已撤回 | 63 | OK(71ms) | 2/3 | play_RemoteDisconnected | 6 | `https://api.guangsuapi.com/api.php/provide/vod` |
| ext | 已撤回 | 63 | OK(48ms) | 2/3 | play_RemoteDisconnected | 6 | `https://api.guangsuapi.com/api.php/provide/vod/from/gsm3u8` |
| 新浪资源 | 已撤回 | 63 | OK(199ms) | 2/3 | play_RemoteDisconnected | 6 | `https://api.xinlangapi.com/xinlangapi.php/provide/vod` |
| 火狐采集 | 已撤回 | 63 | OK(316ms) | 2/3 | play_RemoteDisconnected | 6 | `https://hhzyapi.com/api.php/provide/vod` |
| ext | 已撤回 | 63 | OK(303ms) | 2/3 | play_RemoteDisconnected | 6 | `https://hhzyapi.com/api.php/provide/vod/from/hhm3u8` |
| 虎牙资源站 | 已撤回 | 63 | OK(312ms) | 2/3 | play_RemoteDisconnected | 6 | `https://huyazy.net/api.php/provide/vod` |
| 极速采集 | 已撤回 | 63 | OK(88ms) | 2/3 | play_RemoteDisconnected | 5 | `https://jszyapi.com/api.php/provide/vod` |
| ext | 已撤回 | 63 | OK(348ms) | 2/3 | play_RemoteDisconnected | 5 | `https://jszyapi.com/api.php/provide/vod/from/jsm3u8` |
| 金鹰云播 | 已撤回 | 63 | OK(157ms) | 2/3 | not_m3u8(bad_ct:text/html) | 12 | `https://jyzyapi.com/provide/vod/from/jinyingyun/at/json` |
| 虎牙资源 | 已撤回 | 63 | OK(130ms) | 2/3 | play_RemoteDisconnected | 6 | `https://www.huyaapi.com/api.php/provide/vod` |
| 虎牙采集 | 已撤回 | 63 | OK(217ms) | 2/3 | play_RemoteDisconnected | 6 | `https://www.huyaapi.com/api.php/provide/vod/from/hym3u8` |
| ext | 已撤回 | 58 | OK(620ms) | 2/3 | play_RemoteDisconnected | 6 | `https://api.xinlangapi.com/xinlangapi.php/provide/vod/from/xlm3u8` |
| 豪华资源 | 已撤回 | 58 | OK(766ms) | 2/3 | play_RemoteDisconnected | 6 | `https://haohuazy.com/api.php/provide/vod` |
| 豪华采集 | 已撤回 | 58 | OK(713ms) | 2/3 | play_RemoteDisconnected | 6 | `https://hhzyapi.com/api.php/provide/vod/from/hhm3u8/at/json` |
| 速播资源 | 已撤回 | 58 | OK(730ms) | 2/3 | play_RemoteDisconnected | 6 | `https://subocaiji.com/api.php/provide/vod` |
| ext | 已撤回 | 58 | OK(710ms) | 2/3 | play_RemoteDisconnected | 6 | `https://subocaiji.com/api.php/provide/vod/from/subm3u8` |
| 速播采集 | 已撤回 | 58 | OK(915ms) | 2/3 | play_RemoteDisconnected | 6 | `https://subocj.com/api.php/provide/vod` |
| 虎牙资源 | 已撤回 | 58 | OK(535ms) | 2/3 | play_RemoteDisconnected | 6 | `https://www.huyaapi.com/api.php/provide/vod/at/json` |
| 速播资源站 | 已撤回 | 58 | OK(694ms) | 2/3 | play_RemoteDisconnected | 6 | `https://www.suboziyuan.net/api.php/provide/vod` |
| 建安资源站 | 已撤回 | 40 | OK(445ms) | 0/3 | fake_unfiltered_search | 5 | `http://154.219.117.232:9981/jacloudapi.php/provide/vod` |
| sdzyapi.com | 已撤回 | 40 | OK(186ms) | 0/3 | search_non_json | 5 | `http://sdzyapi.com/api.php/provide/vod` |
| 牛牛资源 | 已撤回 | 40 | OK(301ms) | 0/3 | search_non_json | 22 | `https://api.niuniuzy.me/api.php/provide/vod` |
| OK资源 | 已撤回 | 40 | OK(277ms) | 0/3 | search_non_json | 5 | `https://api.okzyw.net/api.php/provide/vod` |
| 无水印资源网采集接口 | 已撤回 | 40 | OK(257ms) | 0/3 | search_non_json | 5 | `https://api.wsyzy.net/api.php/provide/vod` |
| 快车资源 | 已撤回 | 40 | OK(253ms) | 0/3 | search_non_json | 22 | `https://caiji.kuaichezy.org/api.php/provide/vod` |
| 鸭鸭资源 | 已撤回 | 40 | OK(380ms) | 0/3 | search_non_json | 5 | `https://cj.yayazy.net/api.php/provide/vod` |
| 樱花动漫 | 已撤回 | 40 | OK(325ms) | 0/3 | search_HTTP403 | 22 | `https://m3u8.apiyhzy.com/api.php/provide/vod` |
| 闪电资源 | 已撤回 | 40 | OK(270ms) | 0/3 | search_non_json | 5 | `https://sdzyapi.com/api.php/provide/vod` |
| 索尼采集 | 已撤回 | 40 | OK(84ms) | 0/3 | search_non_json | 23 | `https://suoniapi.com/api.php/provide/vod` |
| 索尼资源 | 已撤回 | 40 | OK(117ms) | 0/3 | search_non_json | 5 | `https://suoniapi.com/api.php/provide/vod/from/snm3u8` |
| 索尼采集站 | 已撤回 | 40 | OK(288ms) | 0/3 | search_non_json | 5 | `https://suonizy.net/api.php/provide/vod` |
| 天涯影视 | 已撤回 | 40 | OK(175ms) | 0/3 | search_non_json | 5 | `https://tyyszy.com/api.php/provide/vod` |
| 天涯影视 | 已撤回 | 40 | OK(237ms) | 0/3 | search_non_json | 5 | `https://tyyszyapi.com/api.php/provide/vod` |
| 闪电资源 | 已撤回 | 40 | OK(273ms) | 0/3 | search_non_json | 22 | `https://xsd.sdzyapi.com/api.php/provide/vod` |
| 1080资源库 | 已撤回 | 35 | OK(570ms) | 0/3 | fake_unfiltered_search | 5 | `https://api.1080zyku.com/inc/api_mac10.php` |
| 茅台资源 | 已撤回 | 35 | OK(965ms) | 0/3 | code=1002 | 5 | `https://caiji.maotaizy.cc/api.php/provide/vod` |
| 茅台资源站 | 已撤回 | 30 | OK(1408ms) | 0/3 | code=1002 | 5 | `https://mtzy5.com/api.php/provide/vod` |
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
| 小胡资源 | 已撤回 | 0 | FAIL | 0/3 | not_run | 23 | `http://c.xiaohu.icu/api.php/provide/vod` |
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
