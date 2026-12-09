# LibreTV 点播源猎手（仿 lx-hunter v2.1）检测报告

- **生成时间 (UTC)**：`2026-12-09T06:58:19.834271+00:00`
- **候选池总数**：`379`（L1 目录通过 `100` / L2 真实搜索通过 `79` / L3 播放流通过 `33`）
- **本次输出有效订阅源**：`62` 个（按质量分降序，上限 100）
- **搜索测试词**：`我的有罪之人、向往的冒险、凡人`
- **上游发现统计**：Feeds 成功 `32/32`（提取 `1213` 条，哈希去重跳过 `0`）；GitHub 仓库扫描 `12` 个（状态 `ok`，抓取文件 `65` 个，提取 `428` 条）

## 1. 状态变动摘要（连续 3 轮失败宽限机制）

- **新增入库**：`1` 个（金鹰云播）
- **宽限保留（单次抖动未满 3 轮）**：`4` 个（爱奇艺资源(streak=1)、高清2K(streak=2)、优质资源(streak=2)、优质资源(streak=2)）
- **连续失败满 3 轮自动撤回**：`0` 个（无）

## 2. 当前订阅有效源列表（按质量分排序）

| 排名 | 名称 | 质量分 | L1延迟 | L2搜索命中 | L3流校验 | 连续失败 | 接口地址 |
|---:|---|---:|---:|---:|---|---:|---|
| 1 | IK | 100 | 149ms | 3/3 | m3u8+ts_0x47 | 0 | `https://ikunzyapi.com/api.php/provide/vod/from/ikm3u8` |
| 2 | iKun资源 | 100 | 219ms | 3/3 | m3u8+ts_0x47 | 0 | `https://ikunzyapi.com/api.php/provide/vod` |
| 3 | 爱坤影视 | 100 | 232ms | 3/3 | m3u8+ts_0x47 | 0 | `https://ikunzyapi.com/api.php/provide/vod/from/ikm3u8/at/json` |
| 4 | 魔都动漫 | 100 | 304ms | 3/3 | m3u8+ts_0x47 | 0 | `https://caiji.moduapi.cc/api.php/provide/vod` |
| 5 | 360资源站 | 100 | 343ms | 3/3 | m3u8+aes_seg(16384B) | 0 | `https://360zyzz.com/api.php/provide/vod` |
| 6 | 魔都资源 | 100 | 453ms | 3/3 | m3u8+ts_0x47 | 0 | `https://www.mdzyapi.com/api.php/provide/vod` |
| 7 | 如意资源 | 95 | 869ms | 3/3 | m3u8+ts_0x47 | 0 | `http://cj.rycjapi.com/api.php/provide/vod` |
| 8 | 360采集 | 90 | 1292ms | 3/3 | m3u8+aes_seg(16384B) | 0 | `https://360zy.com/api.php/provide/vod` |
| 9 | 魔都影视 | 90 | 1295ms | 3/3 | m3u8+ts_0x47 | 0 | `https://www.moduzy.com/api.php/provide/vod` |
| 10 | 如意资源 | 90 | 1548ms | 3/3 | m3u8+ts_0x47 | 0 | `https://cj.rycjapi.com/api.php/provide/vod` |
| 11 | iqiyi资源 | 90 | 1697ms | 3/3 | m3u8+jpg_ts_disguise | 0 | `https://www.iqiyizyapi.com/api.php/provide/vod` |
| 12 | 金鹰资源3 | 88 | 42ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://jyzyapi.com/provide/vod/from/jinyingm3u8/at/json` |
| 13 | 金鹰影视 | 88 | 73ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://jyzyapi.com/provide/vod` |
| 14 | 金鹰资源 | 88 | 115ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://jyzyapi.com/api.php/provide/vod` |
| 15 | 金鹰M3U8 | 88 | 118ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `http://jyzyapi.com/provide/vod/from/jinyingm3u8` |
| 16 | 红牛资源站 | 88 | 179ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `http://hongniuzy2.com/api.php/provide/vod` |
| 17 | 红牛M3U8 | 88 | 185ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `http://hongniuzy2.com/api.php/provide/vod/from/hnm3u8` |
| 18 | 金鹰HTTP | 88 | 213ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `http://jinyingzy.com/provide/vod` |
| 19 | ext | 88 | 239ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://www.hongniuzy2.com/api.php/provide/vod/from/hnm3u8` |
| 20 | 非凡采集 | 88 | 253ms | 2/3 | m3u8+ts_0x47 | 0 | `http://ffzy.tv/api.php/provide/vod` |
| 21 | 非凡二月红 | 88 | 260ms | 2/3 | m3u8+ts_0x47 | 0 | `http://ffzy5.tv/api.php/provide/vod` |
| 22 | 红牛采集 | 88 | 270ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://www.hongniuzy2.com/api.php/provide/vod` |
| 23 | 无广非凡线 | 88 | 314ms | 2/3 | m3u8+ts_0x47 | 0 | `https://yonghu.ffzyapi8.com/api.php/provide/vod/from/ffm3u8/at/json` |
| 24 | 红牛资源3 | 88 | 316ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://www.hongniuzy3.com/api.php/provide/vod` |
| 25 | 樱花资源 | 88 | 324ms | 2/3 | m3u8+ts_0x47 | 0 | `https://yhzy.cc/api.php/provide/vod` |
| 26 | 非凡资源 | 83 | 615ms | 2/3 | m3u8+ts_0x47 | 0 | `http://ffzy1.tv/api.php/provide/vod` |
| 27 | 非凡影视 | 83 | 776ms | 2/3 | m3u8+ts_0x47 | 0 | `https://cj.ffzyapi.com/api.php/provide/vod` |
| 28 | 非凡资源HTTPS | 83 | 903ms | 2/3 | m3u8+ts_0x47 | 0 | `https://ffzy5.tv/api.php/provide/vod` |
| 29 | 非凡资源 | 83 | 1067ms | 2/3 | m3u8+ts_0x47 | 0 | `http://cj.ffzyapi.com/api.php/provide/vod` |
| 30 | 非凡API | 83 | 1156ms | 2/3 | m3u8+ts_0x47 | 0 | `https://api.ffzyapi.com/api.php/provide/vod` |
| 31 | 大众资源 | 77 | 217ms | 1/3 | m3u8+aes_seg(16384B) | 0 | `https://cdn.dzzyapi.com/api.php/provide/vod` |
| 32 | 淘片资源mc10 | 77 | 419ms | 1/3 | m3u8+ts_0x47 | 0 | `https://taopianapi.com/cjapi/mc10/vod/json.html` |
| 33 | 电影天堂 | 75 | 454ms | 3/3 | play_HTTP403 | 0 | `http://caiji.dyttzyapi.com/api.php/provide/vod` |
| 34 | 天堂资源 | 75 | 461ms | 3/3 | play_HTTP403 | 0 | `https://api.dyttcj.com/api.php/provide/vod` |
| 35 | 淘片资源mc | 72 | 636ms | 1/3 | m3u8+ts_0x47 | 0 | `https://taopianapi.com/cjapi/mc/vod/json.html` |
| 36 | 量子资源 | 70 | 598ms | 3/3 | play_HTTP404 | 0 | `https://lzizy1.com/api.php/provide/vod` |
| 37 | 量子資源 | 70 | 755ms | 3/3 | play_HTTP404 | 0 | `http://cj.lziapi.com/api.php/provide/vod/from/lzm3u8` |
| 38 | 艾旦影视 | 70 | 865ms | 3/3 | play_HTTP403 | 0 | `http://lovedan.net/api.php/provide/vod` |
| 39 | 麒麟资源 | 70 | 989ms | 3/3 | play_HTTP403 | 0 | `https://www.qlys.cc/api.php/provide/vod` |
| 40 | 量子资源 | 70 | 1098ms | 3/3 | play_HTTP404 | 0 | `https://cj.lzcaiji.com/api.php/provide/vod` |
| 41 | 量子资源 | 65 | 1230ms | 3/3 | play_HTTP404 | 0 | `http://cj.lziapi.com/api.php/provide/vod` |
| 42 | 量子直连 | 65 | 1450ms | 3/3 | play_HTTP404 | 0 | `https://cj.lziapi.com/api.php/provide/vod` |
| 43 | 艾旦影视 | 65 | 1841ms | 3/3 | play_HTTP403 | 0 | `https://lovedan.net/api.php/provide/vod` |
| 44 | 巨量资源 | 65 | 1961ms | 3/3 | play_HTTP403 | 0 | `https://api.juliang.live/api/provide/vod` |
| 45 | 金鹰云播 | 63 | 125ms | 2/3 | play_URLError | 0 | `https://jyzyapi.com/provide/vod/from/jinyingyun/at/json` |
| 46 | 无尽资源me | 63 | 189ms | 2/3 | play_HTTP403 | 0 | `https://api.wujinapi.me/api.php/provide/vod` |
| 47 | wujinapi无尽 | 63 | 236ms | 2/3 | play_HTTP403 | 0 | `https://api.wujinapi.cc/api.php/provide/vod` |
| 48 | 无尽资源3 | 63 | 238ms | 2/3 | play_HTTP403 | 0 | `https://api.wujinapi.net/api.php/provide/vod` |
| 49 | 百度采集 | 63 | 255ms | 2/3 | play_HTTP403 | 0 | `https://api.apibdzy.com/api.php/provide/vod` |
| 50 | 无尽影视 | 63 | 266ms | 2/3 | play_HTTP403 | 0 | `https://api.wujinapi.com/api.php/provide/vod` |
| 51 | 金鹰点播 | 63 | 274ms | 2/3 | play_URLError | 0 | `https://jinyingzy.com/api.php/provide/vod` |
| 52 | 暴风资源 | 63 | 328ms | 2/3 | play_HTTP404 | 0 | `https://bfzy2.tv/api.php/provide/vod` |
| 53 | U酷影视 | 63 | 358ms | 2/3 | play_HTTP403 | 0 | `https://api.ukuapi88.com/api.php/provide/vod` |
| 54 | U酷资源 | 63 | 361ms | 2/3 | play_HTTP403 | 0 | `https://api.ukuapi.com/api.php/provide/vod` |
| 55 | 猫眼资源top | 58 | 730ms | 2/3 | play_URLError | 0 | `https://api.maoyanapi.top/api.php/provide/vod` |
| 56 | 暴风采集 | 58 | 736ms | 2/3 | play_HTTP404 | 0 | `https://bfzyapi.com/api.php/provide/vod` |
| 57 | 猫眼资源com | 58 | 757ms | 2/3 | play_URLError | 0 | `https://maoyanzy.com/api.php/provide/vod` |
| 58 | 暴风影音 | 58 | 762ms | 2/3 | play_HTTP404 | 0 | `https://app.bfzyapi.com/api.php/provide/vod` |
| 59 | 爱奇艺资源 | 65 | 1275ms | 3/3 | seg_invalid(unknown_magic:1f8b0800) | 1 | `https://iqiyizyapi.com/api.php/provide/vod` |
| 60 | 高清2K | 10 | 0ms | 0/3 | not_run | 2 | `https://api.1080zyku.com/inc/apijson.php` |
| 61 | 优质资源 | 10 | 0ms | 0/3 | not_run | 2 | `https://api.yyzy-tv.vip/inc/apijson.php` |
| 62 | 优质资源 | 10 | 0ms | 0/3 | not_run | 2 | `https://api.yzzy-api.com/inc/apijson.php` |

## 3. 未入选 / 失效候选源诊断明细（Top 80）

| 名称 | 状态 | 质量分 | L1 | L2搜索 | L3流校验 | 连续失败 | 接口地址 |
|---|---|---:|---|---|---|---|---|
| 光速资源 | 未达标 | 63 | OK(217ms) | 2/3 | play_RemoteDisconnected | 1 | `http://api.guangsuapi.com/api.php/provide/vod/from/gsm3u8` |
| TV-新浪资源 | 未达标 | 63 | OK(149ms) | 2/3 | play_RemoteDisconnected | 1 | `http://api.xinlangapi.com/xinlangapi.php/provide/vod` |
| 光速资源 | 已撤回 | 63 | OK(154ms) | 2/3 | play_RemoteDisconnected | 10 | `https://api.guangsuapi.com/api.php/provide/vod` |
| ext | 未达标 | 63 | OK(23ms) | 2/3 | play_RemoteDisconnected | 1 | `https://api.guangsuapi.com/api.php/provide/vod/from/gsm3u8` |
| 新浪资源 | 已撤回 | 63 | OK(214ms) | 2/3 | play_RemoteDisconnected | 10 | `https://api.xinlangapi.com/xinlangapi.php/provide/vod` |
| 火狐采集 | 已撤回 | 63 | OK(348ms) | 2/3 | play_RemoteDisconnected | 11 | `https://hhzyapi.com/api.php/provide/vod` |
| ext | 未达标 | 63 | OK(288ms) | 2/3 | play_RemoteDisconnected | 1 | `https://hhzyapi.com/api.php/provide/vod/from/hhm3u8` |
| 极速采集 | 未达标 | 63 | OK(104ms) | 2/3 | play_RemoteDisconnected | 1 | `https://jszyapi.com/api.php/provide/vod` |
| ext | 未达标 | 63 | OK(341ms) | 2/3 | play_RemoteDisconnected | 1 | `https://jszyapi.com/api.php/provide/vod/from/jsm3u8` |
| 速播资源 | 未达标 | 63 | OK(468ms) | 2/3 | play_RemoteDisconnected | 1 | `https://subocaiji.com/api.php/provide/vod` |
| ext | 未达标 | 63 | OK(461ms) | 2/3 | play_RemoteDisconnected | 1 | `https://subocaiji.com/api.php/provide/vod/from/subm3u8` |
| 虎牙资源 | 未达标 | 63 | OK(131ms) | 2/3 | play_RemoteDisconnected | 1 | `https://www.huyaapi.com/api.php/provide/vod` |
| 虎牙采集 | 未达标 | 63 | OK(173ms) | 2/3 | play_RemoteDisconnected | 1 | `https://www.huyaapi.com/api.php/provide/vod/from/hym3u8` |
| ext | 未达标 | 58 | OK(582ms) | 2/3 | play_RemoteDisconnected | 1 | `https://api.xinlangapi.com/xinlangapi.php/provide/vod/from/xlm3u8` |
| 豪华资源 | 已撤回 | 58 | OK(725ms) | 2/3 | play_RemoteDisconnected | 10 | `https://haohuazy.com/api.php/provide/vod` |
| 豪华采集 | 已撤回 | 58 | OK(828ms) | 2/3 | play_RemoteDisconnected | 10 | `https://hhzyapi.com/api.php/provide/vod/from/hhm3u8/at/json` |
| 虎牙资源站 | 已撤回 | 58 | OK(626ms) | 2/3 | play_RemoteDisconnected | 10 | `https://huyazy.net/api.php/provide/vod` |
| 速播采集 | 已撤回 | 58 | OK(886ms) | 2/3 | play_RemoteDisconnected | 10 | `https://subocj.com/api.php/provide/vod` |
| 虎牙资源 | 未达标 | 58 | OK(571ms) | 2/3 | play_RemoteDisconnected | 1 | `https://www.huyaapi.com/api.php/provide/vod/at/json` |
| 速播资源站 | 已撤回 | 58 | OK(676ms) | 2/3 | play_RemoteDisconnected | 10 | `https://www.suboziyuan.net/api.php/provide/vod` |
| 建安资源站 | 未达标 | 40 | OK(445ms) | 0/3 | fake_unfiltered_search | 1 | `http://154.219.117.232:9981/jacloudapi.php/provide/vod` |
| sdzyapi.com | 未达标 | 40 | OK(230ms) | 0/3 | search_non_json | 1 | `http://sdzyapi.com/api.php/provide/vod` |
| 最大资源站 | 未达标 | 40 | OK(165ms) | 0/3 | fake_unfiltered_search | 1 | `http://zuidazy.me/api.php/provide/vod` |
| 牛牛资源 | 已撤回 | 40 | OK(315ms) | 0/3 | search_non_json | 10 | `https://api.niuniuzy.me/api.php/provide/vod` |
| OK资源 | 未达标 | 40 | OK(277ms) | 0/3 | search_non_json | 1 | `https://api.okzyw.net/api.php/provide/vod` |
| 无水印资源网采集接口 | 未达标 | 40 | OK(284ms) | 0/3 | search_non_json | 1 | `https://api.wsyzy.net/api.php/provide/vod` |
| 最大资源 | 未达标 | 40 | OK(88ms) | 0/3 | fake_unfiltered_search | 1 | `https://api.zuidapi.com/api.php/provide/vod` |
| 快车资源 | 已撤回 | 40 | OK(394ms) | 0/3 | search_non_json | 10 | `https://caiji.kuaichezy.org/api.php/provide/vod` |
| 鸭鸭资源 | 未达标 | 40 | OK(254ms) | 0/3 | search_non_json | 1 | `https://cj.yayazy.net/api.php/provide/vod` |
| 樱花动漫 | 已撤回 | 40 | OK(310ms) | 0/3 | search_HTTP403 | 10 | `https://m3u8.apiyhzy.com/api.php/provide/vod` |
| 闪电资源 | 未达标 | 40 | OK(263ms) | 0/3 | search_non_json | 1 | `https://sdzyapi.com/api.php/provide/vod` |
| 索尼采集 | 已撤回 | 40 | OK(107ms) | 0/3 | search_non_json | 11 | `https://suoniapi.com/api.php/provide/vod` |
| 索尼资源 | 未达标 | 40 | OK(79ms) | 0/3 | search_non_json | 1 | `https://suoniapi.com/api.php/provide/vod/from/snm3u8` |
| 索尼采集站 | 未达标 | 40 | OK(279ms) | 0/3 | search_non_json | 1 | `https://suonizy.net/api.php/provide/vod` |
| 天涯影视 | 未达标 | 40 | OK(164ms) | 0/3 | search_non_json | 1 | `https://tyyszy.com/api.php/provide/vod` |
| 天涯影视 | 未达标 | 40 | OK(238ms) | 0/3 | search_non_json | 1 | `https://tyyszyapi.com/api.php/provide/vod` |
| 闪电资源 | 已撤回 | 40 | OK(250ms) | 0/3 | search_non_json | 10 | `https://xsd.sdzyapi.com/api.php/provide/vod` |
| 最大点播 | 未达标 | 40 | OK(229ms) | 0/3 | fake_unfiltered_search | 1 | `https://zuidazy.me/api.php/provide/vod` |
| 茅台资源 | 未达标 | 35 | OK(1013ms) | 0/3 | code=1002 | 1 | `https://caiji.maotaizy.cc/api.php/provide/vod` |
| 茅台资源站 | 未达标 | 30 | OK(1904ms) | 0/3 | code=1002 | 1 | `https://mtzy5.com/api.php/provide/vod` |
| 0hzy.cn | 未达标 | 0 | FAIL | 0/3 | not_run | 1 | `http://0hzy.cn:9990/api.php/provide/vod` |
| 119.29.1.173 | 未达标 | 0 | FAIL | 0/3 | not_run | 1 | `http://119.29.1.173/api.php/provide/vod` |
| 125.62.68.228 | 未达标 | 0 | FAIL | 0/3 | not_run | 1 | `http://125.62.68.228/inc/api.php` |
| 175.178.7.35 | 未达标 | 0 | FAIL | 0/3 | not_run | 1 | `http://175.178.7.35:2020/api.php/provide/vod` |
| 204240.top | 未达标 | 0 | FAIL | 0/3 | not_run | 1 | `http://204240.top:8899/api.php/provide/vod` |
| 2345.tgzy.cc | 未达标 | 0 | FAIL | 0/3 | not_run | 1 | `http://2345.tgzy.cc/api.php/provide/vod` |
| 360.tgzy.cc | 未达标 | 0 | FAIL | 0/3 | not_run | 1 | `http://360.tgzy.cc/api.php/provide/vod` |
| 小蜻蜓 | 未达标 | 0 | FAIL | 0/3 | not_run | 1 | `http://3ketv.com/api.php/provide/vod` |
| 43.135.75.180 | 未达标 | 0 | FAIL | 0/3 | not_run | 1 | `http://43.135.75.180:9999/api.php/provide/vod` |
| 45.125.46.41 | 未达标 | 0 | FAIL | 0/3 | not_run | 1 | `http://45.125.46.41:4433/api.php/provide/vod` |
| 47.102.85.40 | 未达标 | 0 | FAIL | 0/3 | not_run | 1 | `http://47.102.85.40/api.php/provide/vod` |
| 49.235.107.145 | 未达标 | 0 | FAIL | 0/3 | not_run | 1 | `http://49.235.107.145:81/api.php/provide/vod` |
| 4kdog.tk | 未达标 | 0 | FAIL | 0/3 | not_run | 1 | `http://4kdog.tk/api.php/provide/vod` |
| 82.156.186.35 | 未达标 | 0 | FAIL | 0/3 | not_run | 1 | `http://82.156.186.35:5678/api.php/provide/vod` |
| 99zy.pw | 未达标 | 0 | FAIL | 0/3 | not_run | 1 | `http://99zy.pw/api.php/provide/vod` |
| aliys.cn | 未达标 | 0 | FAIL | 0/3 | not_run | 1 | `http://aliys.cn:90/api.php/provide/vod` |
| anltv.cn | 未达标 | 0 | FAIL | 0/3 | not_run | 1 | `http://anltv.cn/api.php/provide/vod` |
| api.11bat.com | 未达标 | 0 | FAIL | 0/3 | not_run | 1 | `http://api.11bat.com/api.php/provide/vod` |
| 独播库 | 未达标 | 0 | FAIL | 0/3 | not_run | 1 | `http://api.dbyunzy.com/api.php/provide/vod` |
| api.iixxzyapi.com | 未达标 | 0 | FAIL | 0/3 | not_run | 1 | `http://api.iixxzyapi.com/inc/api.php` |
| 酷播资源 | 未达标 | 0 | FAIL | 0/3 | not_run | 1 | `http://api.kbzyapi.com/inc/api.php` |
| 乐多资源网 | 未达标 | 0 | FAIL | 0/3 | not_run | 1 | `http://api.leduozy.com/inc/api.php` |
| 麻雀资源 | 未达标 | 0 | FAIL | 0/3 | not_run | 1 | `http://api.maquezy.com/inc/api.php` |
| api.nguonphim.tv | 未达标 | 0 | FAIL | 0/3 | not_run | 1 | `http://api.nguonphim.tv/api.php/provide/vod` |
| 最新资源 | 未达标 | 0 | FAIL | 0/3 | not_run | 1 | `http://api.zuixinapi.com/inc/api.php` |
| app.7en7.com | 未达标 | 0 | FAIL | 0/3 | not_run | 1 | `http://app.7en7.com/api.php/provide/vod` |
| 畅视影视 | 未达标 | 0 | FAIL | 0/3 | not_run | 1 | `http://app.reboju.net/api.php/provide/vod` |
| appimg.ssxmall.cn | 未达标 | 0 | FAIL | 0/3 | not_run | 1 | `http://appimg.ssxmall.cn/api.php/provide/vod` |
| 小胡资源 | 已撤回 | 0 | FAIL | 0/3 | not_run | 11 | `http://c.xiaohu.icu/api.php/provide/vod` |
| 小胡资源 | 未达标 | 0 | FAIL | 0/3 | not_run | 1 | `http://c.小胡.icu/api.php/provide/vod` |
| caiji.kuyun98.com | 未达标 | 0 | FAIL | 0/3 | not_run | 1 | `http://caiji.kuyun98.com/inc/apidown.php` |
| 秒播资源 | 未达标 | 0 | FAIL | 0/3 | not_run | 1 | `http://caiji.mb77.vip/inc/api.php` |
| caiji.nxflv.com | 未达标 | 0 | FAIL | 0/3 | not_run | 1 | `http://caiji.nxflv.com/api.php/provide/vod` |
| 209 资源 | 未达标 | 0 | FAIL | 0/3 | not_run | 1 | `http://cj.1156zy.com/inc/api.php` |
| 33uu资源 | 未达标 | 0 | FAIL | 0/3 | not_run | 1 | `http://cj.1156zy.net/inc/api.php` |
| 123 资源 | 未达标 | 0 | FAIL | 0/3 | not_run | 1 | `http://cj.123ku2.com:12315/inc/api.php` |
| 1186资源 | 未达标 | 0 | FAIL | 0/3 | not_run | 1 | `http://cj.1886zy.co/inc/api.php` |
| 八戒资源 | 未达标 | 0 | FAIL | 0/3 | not_run | 1 | `http://cj.bajiecaiji.com/inc/api.php` |
| cj.bajiecaiji.com | 未达标 | 0 | FAIL | 0/3 | not_run | 1 | `http://cj.bajiecaiji.com/inc/apijson_vod.php` |
| cj.baozi66.top | 未达标 | 0 | FAIL | 0/3 | not_run | 1 | `http://cj.baozi66.top:66/api.php/provide/vod` |
