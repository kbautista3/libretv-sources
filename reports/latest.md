# LibreTV 点播源猎手（仿 lx-hunter v2.1）检测报告

- **生成时间 (UTC)**：`2026-12-06T03:24:04.768244+00:00`
- **候选池总数**：`380`（L1 目录通过 `89` / L2 真实搜索通过 `70` / L3 播放流通过 `37`）
- **本次输出有效订阅源**：`62` 个（按质量分降序，上限 100）
- **搜索测试词**：`我的有罪之人、向往的冒险、凡人`
- **上游发现统计**：Feeds 成功 `32/32`（提取 `1217` 条，哈希去重跳过 `0`）；GitHub 仓库扫描 `12` 个（状态 `ok`，抓取文件 `65` 个，提取 `429` 条）

## 1. 状态变动摘要（连续 3 轮失败宽限机制）

- **新增入库**：`0` 个（无）
- **宽限保留（单次抖动未满 3 轮）**：`13` 个（暴风采集(streak=1)、暴风影音(streak=1)、金鹰云播(streak=2)、无尽影视(streak=1)、无尽资源me(streak=1)、高清2K(streak=1)、优质资源(streak=1)、wujinapi无尽(streak=1)、无尽资源3(streak=1)、艾旦影视(streak=1)、艾旦影视(streak=1)、暴风资源(streak=1)、优质资源(streak=1)）
- **连续失败满 3 轮自动撤回**：`0` 个（无）

## 2. 当前订阅有效源列表（按质量分排序）

| 排名 | 名称 | 质量分 | L1延迟 | L2搜索命中 | L3流校验 | 连续失败 | 接口地址 |
|---:|---|---:|---:|---:|---|---:|---|
| 1 | iKun资源 | 100 | 147ms | 3/3 | m3u8+ts_0x47 | 0 | `https://ikunzyapi.com/api.php/provide/vod` |
| 2 | IK | 100 | 157ms | 3/3 | m3u8+ts_0x47 | 0 | `https://ikunzyapi.com/api.php/provide/vod/from/ikm3u8` |
| 3 | 爱坤影视 | 100 | 215ms | 3/3 | m3u8+ts_0x47 | 0 | `https://ikunzyapi.com/api.php/provide/vod/from/ikm3u8/at/json` |
| 4 | 360资源站 | 100 | 239ms | 3/3 | m3u8+aes_seg(16384B) | 0 | `https://360zyzz.com/api.php/provide/vod` |
| 5 | 魔都资源 | 100 | 477ms | 3/3 | m3u8+ts_0x47 | 0 | `https://www.mdzyapi.com/api.php/provide/vod` |
| 6 | 魔都动漫 | 95 | 552ms | 3/3 | m3u8+ts_0x47 | 0 | `https://caiji.moduapi.cc/api.php/provide/vod` |
| 7 | 360采集 | 95 | 590ms | 3/3 | m3u8+aes_seg(16384B) | 0 | `https://360zy.com/api.php/provide/vod` |
| 8 | 如意资源 | 95 | 696ms | 3/3 | m3u8+ts_0x47 | 0 | `http://cj.rycjapi.com/api.php/provide/vod` |
| 9 | 魔都影视 | 95 | 878ms | 3/3 | m3u8+ts_0x47 | 0 | `https://www.moduzy.com/api.php/provide/vod` |
| 10 | iqiyi资源 | 95 | 1122ms | 3/3 | m3u8+jpg_ts_disguise | 0 | `https://www.iqiyizyapi.com/api.php/provide/vod` |
| 11 | 爱奇艺资源 | 90 | 1221ms | 3/3 | m3u8+jpg_ts_disguise | 0 | `https://iqiyizyapi.com/api.php/provide/vod` |
| 12 | 如意资源 | 90 | 1296ms | 3/3 | m3u8+ts_0x47 | 0 | `https://cj.rycjapi.com/api.php/provide/vod` |
| 13 | 金鹰M3U8 | 88 | 37ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `http://jyzyapi.com/provide/vod/from/jinyingm3u8` |
| 14 | 金鹰资源 | 88 | 50ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://jyzyapi.com/api.php/provide/vod` |
| 15 | 金鹰资源3 | 88 | 70ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://jyzyapi.com/provide/vod/from/jinyingm3u8/at/json` |
| 16 | 金鹰影视 | 88 | 72ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://jyzyapi.com/provide/vod` |
| 17 | 非凡资源 | 88 | 115ms | 2/3 | m3u8+ts_0x47 | 0 | `http://ffzy1.tv/api.php/provide/vod` |
| 18 | 红牛采集 | 88 | 126ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://www.hongniuzy2.com/api.php/provide/vod` |
| 19 | 金鹰HTTP | 88 | 127ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `http://jinyingzy.com/provide/vod` |
| 20 | 非凡二月红 | 88 | 151ms | 2/3 | m3u8+ts_0x47 | 0 | `http://ffzy5.tv/api.php/provide/vod` |
| 21 | 非凡采集 | 88 | 155ms | 2/3 | m3u8+ts_0x47 | 0 | `http://ffzy.tv/api.php/provide/vod` |
| 22 | ext | 88 | 167ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://www.hongniuzy2.com/api.php/provide/vod/from/hnm3u8` |
| 23 | 金鹰点播 | 88 | 168ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://jinyingzy.com/api.php/provide/vod` |
| 24 | 无广非凡线 | 88 | 207ms | 2/3 | m3u8+ts_0x47 | 0 | `https://yonghu.ffzyapi8.com/api.php/provide/vod/from/ffm3u8/at/json` |
| 25 | 红牛资源3 | 88 | 210ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://www.hongniuzy3.com/api.php/provide/vod` |
| 26 | 红牛资源站 | 88 | 215ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `http://hongniuzy2.com/api.php/provide/vod` |
| 27 | 红牛M3U8 | 88 | 228ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `http://hongniuzy2.com/api.php/provide/vod/from/hnm3u8` |
| 28 | 猫眼资源com | 88 | 285ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://maoyanzy.com/api.php/provide/vod` |
| 29 | 樱花资源 | 88 | 285ms | 2/3 | m3u8+ts_0x47 | 0 | `https://yhzy.cc/api.php/provide/vod` |
| 30 | 非凡影视 | 88 | 299ms | 2/3 | m3u8+ts_0x47 | 0 | `https://cj.ffzyapi.com/api.php/provide/vod` |
| 31 | 猫眼资源top | 83 | 650ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://api.maoyanapi.top/api.php/provide/vod` |
| 32 | 非凡资源HTTPS | 83 | 721ms | 2/3 | m3u8+ts_0x47 | 0 | `https://ffzy5.tv/api.php/provide/vod` |
| 33 | 非凡资源 | 83 | 1032ms | 2/3 | m3u8+ts_0x47 | 0 | `http://cj.ffzyapi.com/api.php/provide/vod` |
| 34 | 非凡API | 83 | 1053ms | 2/3 | m3u8+ts_0x47 | 0 | `https://api.ffzyapi.com/api.php/provide/vod` |
| 35 | 大众资源 | 77 | 150ms | 1/3 | m3u8+aes_seg(16384B) | 0 | `https://cdn.dzzyapi.com/api.php/provide/vod` |
| 36 | 淘片资源mc | 77 | 327ms | 1/3 | m3u8+ts_0x47 | 0 | `https://taopianapi.com/cjapi/mc/vod/json.html` |
| 37 | 淘片资源mc10 | 77 | 397ms | 1/3 | m3u8+ts_0x47 | 0 | `https://taopianapi.com/cjapi/mc10/vod/json.html` |
| 38 | 量子资源 | 75 | 321ms | 3/3 | play_HTTP404 | 0 | `https://lzizy1.com/api.php/provide/vod` |
| 39 | 电影天堂 | 75 | 325ms | 3/3 | play_HTTP403 | 0 | `http://caiji.dyttzyapi.com/api.php/provide/vod` |
| 40 | 天堂资源 | 75 | 384ms | 3/3 | play_HTTP403 | 0 | `https://api.dyttcj.com/api.php/provide/vod` |
| 41 | 量子資源 | 75 | 498ms | 3/3 | play_HTTP404 | 0 | `http://cj.lziapi.com/api.php/provide/vod/from/lzm3u8` |
| 42 | 量子资源 | 70 | 718ms | 3/3 | play_HTTP404 | 0 | `https://cj.lzcaiji.com/api.php/provide/vod` |
| 43 | 麒麟资源 | 70 | 753ms | 3/3 | play_HTTP403 | 0 | `https://www.qlys.cc/api.php/provide/vod` |
| 44 | 量子资源 | 70 | 838ms | 3/3 | play_HTTP404 | 0 | `http://cj.lziapi.com/api.php/provide/vod` |
| 45 | 量子直连 | 70 | 921ms | 3/3 | play_HTTP404 | 0 | `https://cj.lziapi.com/api.php/provide/vod` |
| 46 | 巨量资源 | 65 | 1328ms | 3/3 | play_HTTP403 | 0 | `https://api.juliang.live/api/provide/vod` |
| 47 | U酷影视 | 63 | 128ms | 2/3 | play_HTTP403 | 0 | `https://api.ukuapi88.com/api.php/provide/vod` |
| 48 | U酷资源 | 63 | 160ms | 2/3 | play_HTTP403 | 0 | `https://api.ukuapi.com/api.php/provide/vod` |
| 49 | 百度采集 | 63 | 230ms | 2/3 | play_HTTP403 | 0 | `https://api.apibdzy.com/api.php/provide/vod` |
| 50 | 金鹰云播 | 63 | 67ms | 2/3 | not_m3u8(bad_ct:text/html) | 2 | `https://jyzyapi.com/provide/vod/from/jinyingyun/at/json` |
| 51 | 艾旦影视 | 10 | 0ms | 0/3 | not_run | 1 | `http://lovedan.net/api.php/provide/vod` |
| 52 | 高清2K | 10 | 0ms | 0/3 | not_run | 1 | `https://api.1080zyku.com/inc/apijson.php` |
| 53 | wujinapi无尽 | 10 | 0ms | 0/3 | not_run | 1 | `https://api.wujinapi.cc/api.php/provide/vod` |
| 54 | 无尽影视 | 10 | 0ms | 0/3 | not_run | 1 | `https://api.wujinapi.com/api.php/provide/vod` |
| 55 | 无尽资源me | 10 | 0ms | 0/3 | not_run | 1 | `https://api.wujinapi.me/api.php/provide/vod` |
| 56 | 无尽资源3 | 10 | 0ms | 0/3 | not_run | 1 | `https://api.wujinapi.net/api.php/provide/vod` |
| 57 | 优质资源 | 10 | 0ms | 0/3 | not_run | 1 | `https://api.yyzy-tv.vip/inc/apijson.php` |
| 58 | 优质资源 | 10 | 0ms | 0/3 | not_run | 1 | `https://api.yzzy-api.com/inc/apijson.php` |
| 59 | 暴风影音 | 10 | 0ms | 0/3 | not_run | 1 | `https://app.bfzyapi.com/api.php/provide/vod` |
| 60 | 暴风资源 | 10 | 0ms | 0/3 | not_run | 1 | `https://bfzy2.tv/api.php/provide/vod` |
| 61 | 暴风采集 | 10 | 0ms | 0/3 | not_run | 1 | `https://bfzyapi.com/api.php/provide/vod` |
| 62 | 艾旦影视 | 10 | 0ms | 0/3 | not_run | 1 | `https://lovedan.net/api.php/provide/vod` |

## 3. 未入选 / 失效候选源诊断明细（Top 80）

| 名称 | 状态 | 质量分 | L1 | L2搜索 | L3流校验 | 连续失败 | 接口地址 |
|---|---|---:|---|---|---|---|---|
| 光速资源 | 已撤回 | 63 | OK(167ms) | 2/3 | play_RemoteDisconnected | 7 | `http://api.guangsuapi.com/api.php/provide/vod/from/gsm3u8` |
| TV-新浪资源 | 已撤回 | 63 | OK(166ms) | 2/3 | play_RemoteDisconnected | 7 | `http://api.xinlangapi.com/xinlangapi.php/provide/vod` |
| 光速资源 | 已撤回 | 63 | OK(88ms) | 2/3 | play_RemoteDisconnected | 7 | `https://api.guangsuapi.com/api.php/provide/vod` |
| ext | 已撤回 | 63 | OK(50ms) | 2/3 | play_RemoteDisconnected | 7 | `https://api.guangsuapi.com/api.php/provide/vod/from/gsm3u8` |
| 豪华资源 | 已撤回 | 63 | OK(260ms) | 2/3 | play_RemoteDisconnected | 7 | `https://haohuazy.com/api.php/provide/vod` |
| 火狐采集 | 已撤回 | 63 | OK(259ms) | 2/3 | play_RemoteDisconnected | 8 | `https://hhzyapi.com/api.php/provide/vod` |
| ext | 已撤回 | 63 | OK(48ms) | 2/3 | play_RemoteDisconnected | 7 | `https://hhzyapi.com/api.php/provide/vod/from/hhm3u8` |
| 豪华采集 | 已撤回 | 63 | OK(214ms) | 2/3 | play_RemoteDisconnected | 7 | `https://hhzyapi.com/api.php/provide/vod/from/hhm3u8/at/json` |
| 虎牙资源站 | 已撤回 | 63 | OK(183ms) | 2/3 | play_RemoteDisconnected | 7 | `https://huyazy.net/api.php/provide/vod` |
| 极速采集 | 已撤回 | 63 | OK(130ms) | 2/3 | play_RemoteDisconnected | 8 | `https://jszyapi.com/api.php/provide/vod` |
| ext | 已撤回 | 63 | OK(369ms) | 2/3 | play_RemoteDisconnected | 7 | `https://jszyapi.com/api.php/provide/vod/from/jsm3u8` |
| ext | 已撤回 | 63 | OK(421ms) | 2/3 | play_RemoteDisconnected | 7 | `https://subocaiji.com/api.php/provide/vod/from/subm3u8` |
| 虎牙资源 | 已撤回 | 63 | OK(69ms) | 2/3 | play_RemoteDisconnected | 7 | `https://www.huyaapi.com/api.php/provide/vod` |
| 虎牙资源 | 已撤回 | 63 | OK(67ms) | 2/3 | play_RemoteDisconnected | 7 | `https://www.huyaapi.com/api.php/provide/vod/at/json` |
| 虎牙采集 | 已撤回 | 63 | OK(133ms) | 2/3 | play_RemoteDisconnected | 8 | `https://www.huyaapi.com/api.php/provide/vod/from/hym3u8` |
| 新浪资源 | 已撤回 | 58 | OK(604ms) | 2/3 | play_RemoteDisconnected | 7 | `https://api.xinlangapi.com/xinlangapi.php/provide/vod` |
| ext | 已撤回 | 58 | OK(624ms) | 2/3 | play_RemoteDisconnected | 7 | `https://api.xinlangapi.com/xinlangapi.php/provide/vod/from/xlm3u8` |
| 速播资源 | 已撤回 | 58 | OK(563ms) | 2/3 | play_RemoteDisconnected | 7 | `https://subocaiji.com/api.php/provide/vod` |
| 速播采集 | 已撤回 | 58 | OK(784ms) | 2/3 | play_RemoteDisconnected | 7 | `https://subocj.com/api.php/provide/vod` |
| 速播资源站 | 已撤回 | 58 | OK(598ms) | 2/3 | play_RemoteDisconnected | 7 | `https://www.suboziyuan.net/api.php/provide/vod` |
| 建安资源站 | 已撤回 | 40 | OK(435ms) | 0/3 | fake_unfiltered_search | 7 | `http://154.219.117.232:9981/jacloudapi.php/provide/vod` |
| sdzyapi.com | 已撤回 | 40 | OK(220ms) | 0/3 | search_non_json | 7 | `http://sdzyapi.com/api.php/provide/vod` |
| 天涯资源 | 已撤回 | 40 | OK(242ms) | 0/3 | search_non_json | 8 | `http://tyyszy.com/api.php/provide/vod` |
| 最大资源站 | 已撤回 | 40 | OK(163ms) | 0/3 | fake_unfiltered_search | 7 | `http://zuidazy.me/api.php/provide/vod` |
| 牛牛资源 | 已撤回 | 40 | OK(327ms) | 0/3 | search_non_json | 7 | `https://api.niuniuzy.me/api.php/provide/vod` |
| OK资源 | 已撤回 | 40 | OK(242ms) | 0/3 | search_non_json | 7 | `https://api.okzyw.net/api.php/provide/vod` |
| 无水印资源网采集接口 | 已撤回 | 40 | OK(249ms) | 0/3 | search_non_json | 7 | `https://api.wsyzy.net/api.php/provide/vod` |
| 最大资源 | 已撤回 | 40 | OK(90ms) | 0/3 | fake_unfiltered_search | 7 | `https://api.zuidapi.com/api.php/provide/vod` |
| 快车资源 | 已撤回 | 40 | OK(300ms) | 0/3 | search_non_json | 7 | `https://caiji.kuaichezy.org/api.php/provide/vod` |
| 鸭鸭资源 | 已撤回 | 40 | OK(208ms) | 0/3 | search_non_json | 7 | `https://cj.yayazy.net/api.php/provide/vod` |
| 樱花动漫 | 已撤回 | 40 | OK(426ms) | 0/3 | search_HTTP403 | 7 | `https://m3u8.apiyhzy.com/api.php/provide/vod` |
| 闪电资源 | 已撤回 | 40 | OK(220ms) | 0/3 | search_non_json | 7 | `https://sdzyapi.com/api.php/provide/vod` |
| 索尼资源 | 已撤回 | 40 | OK(112ms) | 0/3 | search_non_json | 8 | `https://suoniapi.com/api.php/provide/vod/from/snm3u8` |
| 天涯影视 | 已撤回 | 40 | OK(165ms) | 0/3 | search_non_json | 7 | `https://tyyszy.com/api.php/provide/vod` |
| 天涯影视 | 已撤回 | 40 | OK(251ms) | 0/3 | search_non_json | 7 | `https://tyyszyapi.com/api.php/provide/vod` |
| 闪电资源 | 已撤回 | 40 | OK(195ms) | 0/3 | search_non_json | 7 | `https://xsd.sdzyapi.com/api.php/provide/vod` |
| 最大点播 | 已撤回 | 40 | OK(279ms) | 0/3 | fake_unfiltered_search | 7 | `https://zuidazy.me/api.php/provide/vod` |
| 茅台资源 | 已撤回 | 35 | OK(1094ms) | 0/3 | code=1002 | 7 | `https://caiji.maotaizy.cc/api.php/provide/vod` |
| 茅台资源站 | 已撤回 | 35 | OK(1157ms) | 0/3 | code=1002 | 7 | `https://mtzy5.com/api.php/provide/vod` |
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
| 小胡资源 | 已撤回 | 0 | FAIL | 0/3 | not_run | 8 | `http://c.xiaohu.icu/api.php/provide/vod` |
| 小胡资源 | 已撤回 | 0 | FAIL | 0/3 | not_run | 8 | `http://c.小胡.icu/api.php/provide/vod` |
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
