# LibreTV 点播源猎手（仿 lx-hunter v2.1）检测报告

- **生成时间 (UTC)**：`2026-12-10T10:39:34.879620+00:00`
- **候选池总数**：`378`（L1 目录通过 `96` / L2 真实搜索通过 `75` / L3 播放流通过 `35`）
- **本次输出有效订阅源**：`62` 个（按质量分降序，上限 100）
- **搜索测试词**：`我的有罪之人、向往的冒险、凡人`
- **上游发现统计**：Feeds 成功 `32/32`（提取 `1221` 条，哈希去重跳过 `0`）；GitHub 仓库扫描 `12` 个（状态 `ok`，抓取文件 `65` 个，提取 `429` 条）

## 1. 状态变动摘要（连续 3 轮失败宽限机制）

- **新增入库**：`0` 个（无）
- **宽限保留（单次抖动未满 3 轮）**：`5` 个（量子直连(streak=1)、金鹰云播(streak=1)、猫眼资源top(streak=1)、猫眼资源com(streak=1)、巨量资源(streak=1)）
- **连续失败满 3 轮自动撤回**：`0` 个（无）

## 2. 当前订阅有效源列表（按质量分排序）

| 排名 | 名称 | 质量分 | L1延迟 | L2搜索命中 | L3流校验 | 连续失败 | 接口地址 |
|---:|---|---:|---:|---:|---|---:|---|
| 1 | IK | 100 | 112ms | 3/3 | m3u8+ts_0x47 | 0 | `https://ikunzyapi.com/api.php/provide/vod/from/ikm3u8` |
| 2 | iKun资源 | 100 | 136ms | 3/3 | m3u8+ts_0x47 | 0 | `https://ikunzyapi.com/api.php/provide/vod` |
| 3 | 魔都资源 | 100 | 201ms | 3/3 | m3u8+ts_0x47 | 0 | `https://www.mdzyapi.com/api.php/provide/vod` |
| 4 | 爱坤影视 | 100 | 210ms | 3/3 | m3u8+ts_0x47 | 0 | `https://ikunzyapi.com/api.php/provide/vod/from/ikm3u8/at/json` |
| 5 | 魔都动漫 | 100 | 241ms | 3/3 | m3u8+ts_0x47 | 0 | `https://caiji.moduapi.cc/api.php/provide/vod` |
| 6 | 360资源站 | 100 | 274ms | 3/3 | m3u8+aes_seg(16384B) | 0 | `https://360zyzz.com/api.php/provide/vod` |
| 7 | 魔都影视 | 100 | 457ms | 3/3 | m3u8+ts_0x47 | 0 | `https://www.moduzy.com/api.php/provide/vod` |
| 8 | 如意资源 | 95 | 779ms | 3/3 | m3u8+ts_0x47 | 0 | `http://cj.rycjapi.com/api.php/provide/vod` |
| 9 | 360采集 | 95 | 1076ms | 3/3 | m3u8+aes_seg(16384B) | 0 | `https://360zy.com/api.php/provide/vod` |
| 10 | 如意资源 | 90 | 1373ms | 3/3 | m3u8+ts_0x47 | 0 | `https://cj.rycjapi.com/api.php/provide/vod` |
| 11 | iqiyi资源 | 90 | 1435ms | 3/3 | m3u8+jpg_ts_disguise | 0 | `https://www.iqiyizyapi.com/api.php/provide/vod` |
| 12 | 爱奇艺资源 | 90 | 1514ms | 3/3 | m3u8+jpg_ts_disguise | 0 | `https://iqiyizyapi.com/api.php/provide/vod` |
| 13 | 金鹰M3U8 | 88 | 25ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `http://jyzyapi.com/provide/vod/from/jinyingm3u8` |
| 14 | 金鹰资源 | 88 | 51ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://jyzyapi.com/api.php/provide/vod` |
| 15 | 金鹰资源3 | 88 | 75ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://jyzyapi.com/provide/vod/from/jinyingm3u8/at/json` |
| 16 | 金鹰影视 | 88 | 87ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://jyzyapi.com/provide/vod` |
| 17 | 非凡二月红 | 88 | 109ms | 2/3 | m3u8+ts_0x47 | 0 | `http://ffzy5.tv/api.php/provide/vod` |
| 18 | 红牛采集 | 88 | 119ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://www.hongniuzy2.com/api.php/provide/vod` |
| 19 | 非凡采集 | 88 | 133ms | 2/3 | m3u8+ts_0x47 | 0 | `http://ffzy.tv/api.php/provide/vod` |
| 20 | 非凡资源HTTPS | 88 | 160ms | 2/3 | m3u8+ts_0x47 | 0 | `https://ffzy5.tv/api.php/provide/vod` |
| 21 | ext | 88 | 163ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://www.hongniuzy2.com/api.php/provide/vod/from/hnm3u8` |
| 22 | 金鹰HTTP | 88 | 177ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `http://jinyingzy.com/provide/vod` |
| 23 | 金鹰点播 | 88 | 205ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://jinyingzy.com/api.php/provide/vod` |
| 24 | 红牛资源3 | 88 | 208ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://www.hongniuzy3.com/api.php/provide/vod` |
| 25 | 红牛资源站 | 88 | 214ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `http://hongniuzy2.com/api.php/provide/vod` |
| 26 | 无广非凡线 | 88 | 217ms | 2/3 | m3u8+ts_0x47 | 0 | `https://yonghu.ffzyapi8.com/api.php/provide/vod/from/ffm3u8/at/json` |
| 27 | 红牛M3U8 | 88 | 225ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `http://hongniuzy2.com/api.php/provide/vod/from/hnm3u8` |
| 28 | 非凡影视 | 88 | 298ms | 2/3 | m3u8+ts_0x47 | 0 | `https://cj.ffzyapi.com/api.php/provide/vod` |
| 29 | 樱花资源 | 88 | 445ms | 2/3 | m3u8+ts_0x47 | 0 | `https://yhzy.cc/api.php/provide/vod` |
| 30 | 非凡资源 | 83 | 543ms | 2/3 | m3u8+ts_0x47 | 0 | `http://ffzy1.tv/api.php/provide/vod` |
| 31 | 非凡API | 83 | 878ms | 2/3 | m3u8+ts_0x47 | 0 | `https://api.ffzyapi.com/api.php/provide/vod` |
| 32 | 非凡资源 | 78 | 1468ms | 2/3 | m3u8+ts_0x47 | 0 | `http://cj.ffzyapi.com/api.php/provide/vod` |
| 33 | 大众资源 | 77 | 116ms | 1/3 | m3u8+aes_seg(16384B) | 0 | `https://cdn.dzzyapi.com/api.php/provide/vod` |
| 34 | 淘片资源mc10 | 77 | 375ms | 1/3 | m3u8+ts_0x47 | 0 | `https://taopianapi.com/cjapi/mc10/vod/json.html` |
| 35 | 淘片资源mc | 77 | 406ms | 1/3 | m3u8+ts_0x47 | 0 | `https://taopianapi.com/cjapi/mc/vod/json.html` |
| 36 | 天堂资源 | 75 | 347ms | 3/3 | play_HTTP403 | 0 | `https://api.dyttcj.com/api.php/provide/vod` |
| 37 | 量子资源 | 75 | 355ms | 3/3 | play_HTTP404 | 0 | `https://lzizy1.com/api.php/provide/vod` |
| 38 | 优质资源 | 75 | 420ms | 3/3 | play_HTTP403 | 0 | `https://api.yzzy-api.com/inc/apijson.php` |
| 39 | 电影天堂 | 75 | 450ms | 3/3 | play_HTTP403 | 0 | `http://caiji.dyttzyapi.com/api.php/provide/vod` |
| 40 | 艾旦影视 | 70 | 518ms | 3/3 | play_HTTP403 | 0 | `http://lovedan.net/api.php/provide/vod` |
| 41 | 优质资源 | 70 | 571ms | 3/3 | play_HTTP403 | 0 | `https://api.yyzy-tv.vip/inc/apijson.php` |
| 42 | 高清2K | 70 | 601ms | 3/3 | play_HTTP403 | 0 | `https://api.1080zyku.com/inc/apijson.php` |
| 43 | 量子資源 | 70 | 695ms | 3/3 | play_HTTP404 | 0 | `http://cj.lziapi.com/api.php/provide/vod/from/lzm3u8` |
| 44 | 量子资源 | 70 | 778ms | 3/3 | play_HTTP404 | 0 | `https://cj.lzcaiji.com/api.php/provide/vod` |
| 45 | 艾旦影视 | 70 | 780ms | 3/3 | play_HTTP403 | 0 | `https://lovedan.net/api.php/provide/vod` |
| 46 | 量子资源 | 70 | 876ms | 3/3 | play_HTTP404 | 0 | `http://cj.lziapi.com/api.php/provide/vod` |
| 47 | 麒麟资源 | 70 | 1074ms | 3/3 | play_HTTP403 | 0 | `https://www.qlys.cc/api.php/provide/vod` |
| 48 | wujinapi无尽 | 63 | 80ms | 2/3 | play_HTTP403 | 0 | `https://api.wujinapi.cc/api.php/provide/vod` |
| 49 | 无尽资源me | 63 | 88ms | 2/3 | play_HTTP403 | 0 | `https://api.wujinapi.me/api.php/provide/vod` |
| 50 | 无尽影视 | 63 | 114ms | 2/3 | play_HTTP403 | 0 | `https://api.wujinapi.com/api.php/provide/vod` |
| 51 | U酷影视 | 63 | 118ms | 2/3 | play_HTTP403 | 0 | `https://api.ukuapi88.com/api.php/provide/vod` |
| 52 | U酷资源 | 63 | 150ms | 2/3 | play_HTTP403 | 0 | `https://api.ukuapi.com/api.php/provide/vod` |
| 53 | 百度采集 | 63 | 216ms | 2/3 | play_HTTP403 | 0 | `https://api.apibdzy.com/api.php/provide/vod` |
| 54 | 无尽资源3 | 63 | 239ms | 2/3 | play_HTTP403 | 0 | `https://api.wujinapi.net/api.php/provide/vod` |
| 55 | 暴风影音 | 63 | 431ms | 2/3 | play_HTTP404 | 0 | `https://app.bfzyapi.com/api.php/provide/vod` |
| 56 | 暴风采集 | 63 | 434ms | 2/3 | play_HTTP404 | 0 | `https://bfzyapi.com/api.php/provide/vod` |
| 57 | 暴风资源 | 63 | 455ms | 2/3 | play_HTTP404 | 0 | `https://bfzy2.tv/api.php/provide/vod` |
| 58 | 量子直连 | 70 | 896ms | 3/3 | play_RemoteDisconnected | 1 | `https://cj.lziapi.com/api.php/provide/vod` |
| 59 | 金鹰云播 | 63 | 49ms | 2/3 | not_m3u8(bad_ct:text/html) | 1 | `https://jyzyapi.com/provide/vod/from/jinyingyun/at/json` |
| 60 | 猫眼资源com | 40 | 291ms | 0/3 | search_TimeoutError | 1 | `https://maoyanzy.com/api.php/provide/vod` |
| 61 | 巨量资源 | 10 | 0ms | 0/3 | not_run | 1 | `https://api.juliang.live/api/provide/vod` |
| 62 | 猫眼资源top | 10 | 0ms | 0/3 | not_run | 1 | `https://api.maoyanapi.top/api.php/provide/vod` |

## 3. 未入选 / 失效候选源诊断明细（Top 80）

| 名称 | 状态 | 质量分 | L1 | L2搜索 | L3流校验 | 连续失败 | 接口地址 |
|---|---|---:|---|---|---|---|---|
| 光速资源 | 未达标 | 63 | OK(88ms) | 2/3 | play_RemoteDisconnected | 2 | `http://api.guangsuapi.com/api.php/provide/vod/from/gsm3u8` |
| TV-新浪资源 | 未达标 | 63 | OK(204ms) | 2/3 | play_RemoteDisconnected | 2 | `http://api.xinlangapi.com/xinlangapi.php/provide/vod` |
| 光速资源 | 已撤回 | 63 | OK(83ms) | 2/3 | play_RemoteDisconnected | 11 | `https://api.guangsuapi.com/api.php/provide/vod` |
| ext | 未达标 | 63 | OK(29ms) | 2/3 | play_RemoteDisconnected | 2 | `https://api.guangsuapi.com/api.php/provide/vod/from/gsm3u8` |
| 豪华资源 | 已撤回 | 63 | OK(263ms) | 2/3 | play_RemoteDisconnected | 11 | `https://haohuazy.com/api.php/provide/vod` |
| 火狐采集 | 已撤回 | 63 | OK(116ms) | 2/3 | play_RemoteDisconnected | 12 | `https://hhzyapi.com/api.php/provide/vod` |
| ext | 未达标 | 63 | OK(199ms) | 2/3 | play_RemoteDisconnected | 2 | `https://hhzyapi.com/api.php/provide/vod/from/hhm3u8` |
| 豪华采集 | 已撤回 | 63 | OK(204ms) | 2/3 | play_RemoteDisconnected | 11 | `https://hhzyapi.com/api.php/provide/vod/from/hhm3u8/at/json` |
| 极速采集 | 未达标 | 63 | OK(102ms) | 2/3 | play_RemoteDisconnected | 2 | `https://jszyapi.com/api.php/provide/vod` |
| ext | 未达标 | 63 | OK(86ms) | 2/3 | play_RemoteDisconnected | 2 | `https://jszyapi.com/api.php/provide/vod/from/jsm3u8` |
| 速播资源 | 未达标 | 63 | OK(410ms) | 2/3 | play_RemoteDisconnected | 2 | `https://subocaiji.com/api.php/provide/vod` |
| ext | 未达标 | 63 | OK(412ms) | 2/3 | play_RemoteDisconnected | 2 | `https://subocaiji.com/api.php/provide/vod/from/subm3u8` |
| 速播采集 | 已撤回 | 63 | OK(81ms) | 2/3 | play_RemoteDisconnected | 11 | `https://subocj.com/api.php/provide/vod` |
| 新浪资源 | 已撤回 | 58 | OK(602ms) | 2/3 | play_RemoteDisconnected | 11 | `https://api.xinlangapi.com/xinlangapi.php/provide/vod` |
| ext | 未达标 | 58 | OK(659ms) | 2/3 | play_RemoteDisconnected | 2 | `https://api.xinlangapi.com/xinlangapi.php/provide/vod/from/xlm3u8` |
| 速播资源站 | 已撤回 | 58 | OK(593ms) | 2/3 | play_RemoteDisconnected | 11 | `https://www.suboziyuan.net/api.php/provide/vod` |
| 建安资源站 | 未达标 | 40 | OK(337ms) | 0/3 | fake_unfiltered_search | 2 | `http://154.219.117.232:9981/jacloudapi.php/provide/vod` |
| sdzyapi.com | 未达标 | 40 | OK(156ms) | 0/3 | search_non_json | 2 | `http://sdzyapi.com/api.php/provide/vod` |
| 最大资源站 | 未达标 | 40 | OK(150ms) | 0/3 | fake_unfiltered_search | 2 | `http://zuidazy.me/api.php/provide/vod` |
| 1080资源库 | 未达标 | 40 | OK(404ms) | 0/3 | fake_unfiltered_search | 2 | `https://api.1080zyku.com/inc/api_mac10.php` |
| 牛牛资源 | 已撤回 | 40 | OK(167ms) | 0/3 | search_non_json | 11 | `https://api.niuniuzy.me/api.php/provide/vod` |
| 无水印资源网采集接口 | 未达标 | 40 | OK(269ms) | 0/3 | search_non_json | 2 | `https://api.wsyzy.net/api.php/provide/vod` |
| 最大资源 | 未达标 | 40 | OK(82ms) | 0/3 | fake_unfiltered_search | 2 | `https://api.zuidapi.com/api.php/provide/vod` |
| 快车资源 | 已撤回 | 40 | OK(440ms) | 0/3 | search_non_json | 11 | `https://caiji.kuaichezy.org/api.php/provide/vod` |
| 鸭鸭资源 | 未达标 | 40 | OK(205ms) | 0/3 | search_non_json | 2 | `https://cj.yayazy.net/api.php/provide/vod` |
| 闪电资源 | 未达标 | 40 | OK(266ms) | 0/3 | search_non_json | 2 | `https://sdzyapi.com/api.php/provide/vod` |
| 索尼采集 | 已撤回 | 40 | OK(84ms) | 0/3 | search_non_json | 12 | `https://suoniapi.com/api.php/provide/vod` |
| 索尼资源 | 未达标 | 40 | OK(70ms) | 0/3 | search_non_json | 2 | `https://suoniapi.com/api.php/provide/vod/from/snm3u8` |
| 索尼采集站 | 未达标 | 40 | OK(251ms) | 0/3 | search_non_json | 2 | `https://suonizy.net/api.php/provide/vod` |
| 天涯影视 | 未达标 | 40 | OK(180ms) | 0/3 | search_non_json | 2 | `https://tyyszy.com/api.php/provide/vod` |
| 天涯影视 | 未达标 | 40 | OK(221ms) | 0/3 | search_non_json | 2 | `https://tyyszyapi.com/api.php/provide/vod` |
| 闪电资源 | 已撤回 | 40 | OK(270ms) | 0/3 | search_non_json | 11 | `https://xsd.sdzyapi.com/api.php/provide/vod` |
| 最大点播 | 未达标 | 40 | OK(194ms) | 0/3 | fake_unfiltered_search | 2 | `https://zuidazy.me/api.php/provide/vod` |
| 樱花动漫 | 已撤回 | 35 | OK(705ms) | 0/3 | search_HTTP403 | 11 | `https://m3u8.apiyhzy.com/api.php/provide/vod` |
| 茅台资源 | 未达标 | 30 | OK(1254ms) | 0/3 | code=1002 | 2 | `https://caiji.maotaizy.cc/api.php/provide/vod` |
| 茅台资源站 | 未达标 | 30 | OK(1284ms) | 0/3 | code=1002 | 2 | `https://mtzy5.com/api.php/provide/vod` |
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
| 小胡资源 | 已撤回 | 0 | FAIL | 0/3 | not_run | 12 | `http://c.xiaohu.icu/api.php/provide/vod` |
| 小胡资源 | 未达标 | 0 | FAIL | 0/3 | not_run | 2 | `http://c.小胡.icu/api.php/provide/vod` |
| caiji.kuyun98.com | 未达标 | 0 | FAIL | 0/3 | not_run | 2 | `http://caiji.kuyun98.com/inc/apidown.php` |
| 秒播资源 | 未达标 | 0 | FAIL | 0/3 | not_run | 2 | `http://caiji.mb77.vip/inc/api.php` |
| caiji.nxflv.com | 未达标 | 0 | FAIL | 0/3 | not_run | 2 | `http://caiji.nxflv.com/api.php/provide/vod` |
| 209 资源 | 未达标 | 0 | FAIL | 0/3 | not_run | 2 | `http://cj.1156zy.com/inc/api.php` |
| 33uu资源 | 未达标 | 0 | FAIL | 0/3 | not_run | 2 | `http://cj.1156zy.net/inc/api.php` |
| 123 资源 | 未达标 | 0 | FAIL | 0/3 | not_run | 2 | `http://cj.123ku2.com:12315/inc/api.php` |
| 1186资源 | 未达标 | 0 | FAIL | 0/3 | not_run | 2 | `http://cj.1886zy.co/inc/api.php` |
| 八戒资源 | 未达标 | 0 | FAIL | 0/3 | not_run | 2 | `http://cj.bajiecaiji.com/inc/api.php` |
| cj.bajiecaiji.com | 未达标 | 0 | FAIL | 0/3 | not_run | 2 | `http://cj.bajiecaiji.com/inc/apijson_vod.php` |
| cj.baozi66.top | 未达标 | 0 | FAIL | 0/3 | not_run | 2 | `http://cj.baozi66.top:66/api.php/provide/vod` |
| cj.leduocaiji.com | 未达标 | 0 | FAIL | 0/3 | not_run | 2 | `http://cj.leduocaiji.com/inc/api.php` |
| OK 资源 | 未达标 | 0 | FAIL | 0/3 | not_run | 2 | `http://cj.okzy.tv/inc/api.php` |
| cj.okzy.tv | 未达标 | 0 | FAIL | 0/3 | not_run | 2 | `http://cj.okzy.tv/inc/apidown.php` |
| 新浪资源 | 未达标 | 0 | FAIL | 0/3 | not_run | 2 | `http://cj.xinlangzy.com/api.php/provide/vod` |
