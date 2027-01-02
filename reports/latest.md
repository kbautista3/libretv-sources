# LibreTV 点播源猎手（仿 lx-hunter v2.1）检测报告

- **生成时间 (UTC)**：`2027-01-02T02:49:25.069873+00:00`
- **候选池总数**：`381`（L1 目录通过 `99` / L2 真实搜索通过 `74` / L3 播放流通过 `38`）
- **本次输出有效订阅源**：`55` 个（按质量分降序，上限 100）
- **搜索测试词**：`我的有罪之人、向往的冒险、凡人`
- **上游发现统计**：Feeds 成功 `32/32`（提取 `1190` 条，哈希去重跳过 `0`）；GitHub 仓库扫描 `12` 个（状态 `ok`，抓取文件 `65` 个，提取 `423` 条）

## 1. 状态变动摘要（连续 3 轮失败宽限机制）

- **新增入库**：`2` 个（猫眼资源top、猫眼资源com）
- **宽限保留（单次抖动未满 3 轮）**：`2` 个（金鹰云播(streak=2)、巨量资源(streak=1)）
- **连续失败满 3 轮自动撤回**：`0` 个（无）

## 2. 当前订阅有效源列表（按质量分排序）

| 排名 | 名称 | 质量分 | L1延迟 | L2搜索命中 | L3流校验 | 连续失败 | 接口地址 |
|---:|---|---:|---:|---:|---|---:|---|
| 1 | iKun资源 | 100 | 148ms | 3/3 | m3u8+ts_0x47 | 0 | `https://ikunzyapi.com/api.php/provide/vod` |
| 2 | IK | 100 | 204ms | 3/3 | m3u8+ts_0x47 | 0 | `https://ikunzyapi.com/api.php/provide/vod/from/ikm3u8` |
| 3 | 爱坤影视 | 100 | 256ms | 3/3 | m3u8+ts_0x47 | 0 | `https://ikunzyapi.com/api.php/provide/vod/from/ikm3u8/at/json` |
| 4 | 魔都动漫 | 100 | 305ms | 3/3 | m3u8+ts_0x47 | 0 | `https://caiji.moduapi.cc/api.php/provide/vod` |
| 5 | 魔都资源 | 100 | 323ms | 3/3 | m3u8+ts_0x47 | 0 | `https://www.mdzyapi.com/api.php/provide/vod` |
| 6 | 如意资源 | 95 | 623ms | 3/3 | m3u8+ts_0x47 | 0 | `http://cj.rycjapi.com/api.php/provide/vod` |
| 7 | 360采集 | 90 | 1319ms | 3/3 | m3u8+aes_seg(16384B) | 0 | `https://360zy.com/api.php/provide/vod` |
| 8 | 魔都影视 | 90 | 1410ms | 3/3 | m3u8+ts_0x47 | 0 | `https://www.moduzy.com/api.php/provide/vod` |
| 9 | 如意资源 | 90 | 1511ms | 3/3 | m3u8+ts_0x47 | 0 | `https://cj.rycjapi.com/api.php/provide/vod` |
| 10 | iqiyi资源 | 90 | 1897ms | 3/3 | m3u8+jpg_ts_disguise | 0 | `https://www.iqiyizyapi.com/api.php/provide/vod` |
| 11 | 金鹰资源3 | 88 | 49ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://jyzyapi.com/provide/vod/from/jinyingm3u8/at/json` |
| 12 | 金鹰资源 | 88 | 57ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://jyzyapi.com/api.php/provide/vod` |
| 13 | 金鹰影视 | 88 | 112ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://jyzyapi.com/provide/vod` |
| 14 | 金鹰M3U8 | 88 | 141ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `http://jyzyapi.com/provide/vod/from/jinyingm3u8` |
| 15 | 红牛采集 | 88 | 179ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://www.hongniuzy2.com/api.php/provide/vod` |
| 16 | 非凡资源HTTPS | 88 | 198ms | 2/3 | m3u8+ts_0x47 | 0 | `https://ffzy5.tv/api.php/provide/vod` |
| 17 | ext | 88 | 224ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://www.hongniuzy2.com/api.php/provide/vod/from/hnm3u8` |
| 18 | 红牛资源3 | 88 | 225ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://www.hongniuzy3.com/api.php/provide/vod` |
| 19 | 无广非凡线 | 88 | 245ms | 2/3 | m3u8+ts_0x47 | 0 | `https://yonghu.ffzyapi8.com/api.php/provide/vod/from/ffm3u8/at/json` |
| 20 | 非凡采集 | 88 | 263ms | 2/3 | m3u8+ts_0x47 | 0 | `http://ffzy.tv/api.php/provide/vod` |
| 21 | 红牛M3U8 | 88 | 323ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `http://hongniuzy2.com/api.php/provide/vod/from/hnm3u8` |
| 22 | 金鹰HTTP | 88 | 323ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `http://jinyingzy.com/provide/vod` |
| 23 | 红牛资源站 | 88 | 329ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `http://hongniuzy2.com/api.php/provide/vod` |
| 24 | 樱花资源 | 88 | 375ms | 2/3 | m3u8+ts_0x47 | 0 | `https://yhzy.cc/api.php/provide/vod` |
| 25 | 非凡影视 | 88 | 401ms | 2/3 | m3u8+ts_0x47 | 0 | `https://cj.ffzyapi.com/api.php/provide/vod` |
| 26 | 金鹰点播 | 88 | 429ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://jinyingzy.com/api.php/provide/vod` |
| 27 | 暴风资源 | 83 | 529ms | 2/3 | m3u8+ts_0x47 | 0 | `https://bfzy2.tv/api.php/provide/vod` |
| 28 | 暴风影音 | 83 | 550ms | 2/3 | m3u8+ts_0x47 | 0 | `https://app.bfzyapi.com/api.php/provide/vod` |
| 29 | 暴风采集 | 83 | 583ms | 2/3 | m3u8+ts_0x47 | 0 | `https://bfzyapi.com/api.php/provide/vod` |
| 30 | 非凡二月红 | 83 | 623ms | 2/3 | m3u8+ts_0x47 | 0 | `http://ffzy5.tv/api.php/provide/vod` |
| 31 | 非凡资源 | 83 | 762ms | 2/3 | m3u8+ts_0x47 | 0 | `http://ffzy1.tv/api.php/provide/vod` |
| 32 | 猫眼资源top | 83 | 770ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://api.maoyanapi.top/api.php/provide/vod` |
| 33 | 猫眼资源com | 83 | 1011ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://maoyanzy.com/api.php/provide/vod` |
| 34 | 非凡资源 | 83 | 1141ms | 2/3 | m3u8+ts_0x47 | 0 | `http://cj.ffzyapi.com/api.php/provide/vod` |
| 35 | 非凡API | 83 | 1194ms | 2/3 | m3u8+ts_0x47 | 0 | `https://api.ffzyapi.com/api.php/provide/vod` |
| 36 | 大众资源 | 77 | 250ms | 1/3 | m3u8+aes_seg(16384B) | 0 | `https://cdn.dzzyapi.com/api.php/provide/vod` |
| 37 | 淘片资源mc | 77 | 484ms | 1/3 | m3u8+ts_0x47 | 0 | `https://taopianapi.com/cjapi/mc/vod/json.html` |
| 38 | 淘片资源mc10 | 77 | 485ms | 1/3 | m3u8+ts_0x47 | 0 | `https://taopianapi.com/cjapi/mc10/vod/json.html` |
| 39 | 天堂资源 | 75 | 255ms | 3/3 | play_HTTP403 | 0 | `https://api.dyttcj.com/api.php/provide/vod` |
| 40 | 电影天堂 | 75 | 262ms | 3/3 | play_HTTP403 | 0 | `http://caiji.dyttzyapi.com/api.php/provide/vod` |
| 41 | 360资源站 | 75 | 322ms | 3/3 | play_timeout | 0 | `https://360zyzz.com/api.php/provide/vod` |
| 42 | 高清2K | 75 | 450ms | 3/3 | play_HTTP403 | 0 | `https://api.1080zyku.com/inc/apijson.php` |
| 43 | 量子資源 | 75 | 462ms | 3/3 | play_HTTP404 | 0 | `http://cj.lziapi.com/api.php/provide/vod/from/lzm3u8` |
| 44 | 优质资源 | 75 | 490ms | 3/3 | play_HTTP403 | 0 | `https://api.yzzy-api.com/inc/apijson.php` |
| 45 | 量子资源 | 70 | 562ms | 3/3 | play_HTTP404 | 0 | `https://lzizy1.com/api.php/provide/vod` |
| 46 | 优质资源 | 70 | 621ms | 3/3 | play_HTTP403 | 0 | `https://api.yyzy-tv.vip/inc/apijson.php` |
| 47 | 量子资源 | 70 | 934ms | 3/3 | play_HTTP404 | 0 | `http://cj.lziapi.com/api.php/provide/vod` |
| 48 | 量子资源 | 70 | 967ms | 3/3 | play_HTTP404 | 0 | `https://cj.lzcaiji.com/api.php/provide/vod` |
| 49 | 量子直连 | 70 | 1184ms | 3/3 | play_HTTP404 | 0 | `https://cj.lziapi.com/api.php/provide/vod` |
| 50 | 爱奇艺资源 | 65 | 1908ms | 3/3 | play_timeout | 0 | `https://iqiyizyapi.com/api.php/provide/vod` |
| 51 | U酷资源 | 63 | 243ms | 2/3 | play_HTTP403 | 0 | `https://api.ukuapi.com/api.php/provide/vod` |
| 52 | 百度采集 | 63 | 281ms | 2/3 | play_HTTP403 | 0 | `https://api.apibdzy.com/api.php/provide/vod` |
| 53 | U酷影视 | 63 | 473ms | 2/3 | play_HTTP403 | 0 | `https://api.ukuapi88.com/api.php/provide/vod` |
| 54 | 金鹰云播 | 63 | 77ms | 2/3 | not_m3u8(bad_ct:text/html) | 2 | `https://jyzyapi.com/provide/vod/from/jinyingyun/at/json` |
| 55 | 巨量资源 | 10 | 0ms | 0/3 | not_run | 1 | `https://api.juliang.live/api/provide/vod` |

## 3. 未入选 / 失效候选源诊断明细（Top 80）

| 名称 | 状态 | 质量分 | L1 | L2搜索 | L3流校验 | 连续失败 | 接口地址 |
|---|---|---:|---|---|---|---|---|
| 光速资源 | 已撤回 | 63 | OK(236ms) | 2/3 | play_RemoteDisconnected | 4 | `http://api.guangsuapi.com/api.php/provide/vod/from/gsm3u8` |
| TV-新浪资源 | 已撤回 | 63 | OK(83ms) | 2/3 | play_RemoteDisconnected | 4 | `http://api.xinlangapi.com/xinlangapi.php/provide/vod` |
| 光速资源 | 已撤回 | 63 | OK(211ms) | 2/3 | play_RemoteDisconnected | 11 | `https://api.guangsuapi.com/api.php/provide/vod` |
| ext | 已撤回 | 63 | OK(53ms) | 2/3 | play_RemoteDisconnected | 4 | `https://api.guangsuapi.com/api.php/provide/vod/from/gsm3u8` |
| 新浪资源 | 已撤回 | 63 | OK(462ms) | 2/3 | play_RemoteDisconnected | 11 | `https://api.xinlangapi.com/xinlangapi.php/provide/vod` |
| 火狐采集 | 已撤回 | 63 | OK(347ms) | 2/3 | play_RemoteDisconnected | 4 | `https://hhzyapi.com/api.php/provide/vod` |
| ext | 已撤回 | 63 | OK(273ms) | 2/3 | play_RemoteDisconnected | 4 | `https://hhzyapi.com/api.php/provide/vod/from/hhm3u8` |
| 豪华采集 | 已撤回 | 63 | OK(318ms) | 2/3 | play_RemoteDisconnected | 11 | `https://hhzyapi.com/api.php/provide/vod/from/hhm3u8/at/json` |
| 虎牙资源站 | 已撤回 | 63 | OK(396ms) | 2/3 | play_RemoteDisconnected | 4 | `https://huyazy.net/api.php/provide/vod` |
| 极速采集 | 未达标 | 63 | OK(102ms) | 2/3 | play_RemoteDisconnected | 1 | `https://jszyapi.com/api.php/provide/vod` |
| ext | 未达标 | 63 | OK(335ms) | 2/3 | play_RemoteDisconnected | 1 | `https://jszyapi.com/api.php/provide/vod/from/jsm3u8` |
| 虎牙资源 | 已撤回 | 63 | OK(163ms) | 2/3 | play_RemoteDisconnected | 4 | `https://www.huyaapi.com/api.php/provide/vod` |
| 虎牙资源 | 已撤回 | 63 | OK(135ms) | 2/3 | play_RemoteDisconnected | 4 | `https://www.huyaapi.com/api.php/provide/vod/at/json` |
| 虎牙采集 | 已撤回 | 63 | OK(176ms) | 2/3 | play_RemoteDisconnected | 4 | `https://www.huyaapi.com/api.php/provide/vod/from/hym3u8` |
| ext | 已撤回 | 58 | OK(539ms) | 2/3 | play_RemoteDisconnected | 4 | `https://api.xinlangapi.com/xinlangapi.php/provide/vod/from/xlm3u8` |
| 豪华资源 | 已撤回 | 58 | OK(931ms) | 2/3 | play_RemoteDisconnected | 11 | `https://haohuazy.com/api.php/provide/vod` |
| 速播资源 | 已撤回 | 58 | OK(688ms) | 2/3 | play_RemoteDisconnected | 4 | `https://subocaiji.com/api.php/provide/vod` |
| ext | 已撤回 | 58 | OK(706ms) | 2/3 | play_RemoteDisconnected | 4 | `https://subocaiji.com/api.php/provide/vod/from/subm3u8` |
| 速播采集 | 已撤回 | 58 | OK(880ms) | 2/3 | play_RemoteDisconnected | 11 | `https://subocj.com/api.php/provide/vod` |
| 速播资源站 | 已撤回 | 58 | OK(657ms) | 2/3 | play_RemoteDisconnected | 11 | `https://www.suboziyuan.net/api.php/provide/vod` |
| 建安资源 | 未达标 | 40 | OK(397ms) | 0/3 | fake_unfiltered_search | 1 | `http://154.219.117.232:9981/jacloudapi.php/provide/vod` |
| sdzyapi.com | 未达标 | 40 | OK(252ms) | 0/3 | search_non_json | 1 | `http://sdzyapi.com/api.php/provide/vod` |
| 最大资源站 | 已撤回 | 40 | OK(494ms) | 0/3 | fake_unfiltered_search | 5 | `http://zuidazy.me/api.php/provide/vod` |
| 1080资源库 | 未达标 | 40 | OK(394ms) | 0/3 | fake_unfiltered_search | 1 | `https://api.1080zyku.com/inc/api_mac10.php` |
| 牛牛资源 | 已撤回 | 40 | OK(289ms) | 0/3 | search_non_json | 34 | `https://api.niuniuzy.me/api.php/provide/vod` |
| OK资源 | 未达标 | 40 | OK(287ms) | 0/3 | search_non_json | 1 | `https://api.okzyw.net/api.php/provide/vod` |
| 无水印资源网采集接口 | 未达标 | 40 | OK(327ms) | 0/3 | search_non_json | 1 | `https://api.wsyzy.net/api.php/provide/vod` |
| wujinapi无尽 | 已撤回 | 40 | OK(288ms) | 0/3 | fake_unfiltered_search | 5 | `https://api.wujinapi.cc/api.php/provide/vod` |
| 无尽影视 | 已撤回 | 40 | OK(243ms) | 0/3 | fake_unfiltered_search | 5 | `https://api.wujinapi.com/api.php/provide/vod` |
| 无尽资源me | 已撤回 | 40 | OK(201ms) | 0/3 | fake_unfiltered_search | 5 | `https://api.wujinapi.me/api.php/provide/vod` |
| 无尽资源3 | 已撤回 | 40 | OK(275ms) | 0/3 | fake_unfiltered_search | 5 | `https://api.wujinapi.net/api.php/provide/vod` |
| 最大资源 | 已撤回 | 40 | OK(305ms) | 0/3 | fake_unfiltered_search | 5 | `https://api.zuidapi.com/api.php/provide/vod` |
| 快车资源 | 已撤回 | 40 | OK(321ms) | 0/3 | search_non_json | 34 | `https://caiji.kuaichezy.org/api.php/provide/vod` |
| 鸭鸭资源 | 未达标 | 40 | OK(323ms) | 0/3 | search_non_json | 1 | `https://cj.yayazy.net/api.php/provide/vod` |
| 樱花动漫 | 已撤回 | 40 | OK(439ms) | 0/3 | search_HTTP403 | 34 | `https://m3u8.apiyhzy.com/api.php/provide/vod` |
| 闪电资源 | 未达标 | 40 | OK(327ms) | 0/3 | search_non_json | 1 | `https://sdzyapi.com/api.php/provide/vod` |
| 索尼采集 | 已撤回 | 40 | OK(125ms) | 0/3 | search_non_json | 35 | `https://suoniapi.com/api.php/provide/vod` |
| 索尼资源 | 未达标 | 40 | OK(64ms) | 0/3 | search_non_json | 1 | `https://suoniapi.com/api.php/provide/vod/from/snm3u8` |
| 索尼采集站 | 未达标 | 40 | OK(319ms) | 0/3 | search_non_json | 1 | `https://suonizy.net/api.php/provide/vod` |
| 天涯影视 | 未达标 | 40 | OK(183ms) | 0/3 | search_non_json | 1 | `https://tyyszy.com/api.php/provide/vod` |
| 天涯影视 | 未达标 | 40 | OK(277ms) | 0/3 | search_non_json | 1 | `https://tyyszyapi.com/api.php/provide/vod` |
| 闪电资源 | 已撤回 | 40 | OK(320ms) | 0/3 | search_non_json | 34 | `https://xsd.sdzyapi.com/api.php/provide/vod` |
| 最大点播 | 已撤回 | 40 | OK(470ms) | 0/3 | fake_unfiltered_search | 5 | `https://zuidazy.me/api.php/provide/vod` |
| 茅台资源 | 未达标 | 35 | OK(1051ms) | 0/3 | code=1002 | 1 | `https://caiji.maotaizy.cc/api.php/provide/vod` |
| 茅台资源站 | 未达标 | 35 | OK(1046ms) | 0/3 | code=1002 | 1 | `https://mtzy5.com/api.php/provide/vod` |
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
| 小胡资源 | 已撤回 | 0 | FAIL | 0/3 | not_run | 35 | `http://c.xiaohu.icu/api.php/provide/vod` |
| 小胡资源 | 未达标 | 0 | FAIL | 0/3 | not_run | 1 | `http://c.小胡.icu/api.php/provide/vod` |
| caiji.kuyun98.com | 未达标 | 0 | FAIL | 0/3 | not_run | 1 | `http://caiji.kuyun98.com/inc/apidown.php` |
| 秒播资源 | 未达标 | 0 | FAIL | 0/3 | not_run | 1 | `http://caiji.mb77.vip/inc/api.php` |
| caiji.nxflv.com | 未达标 | 0 | FAIL | 0/3 | not_run | 1 | `http://caiji.nxflv.com/api.php/provide/vod` |
| 209 资源 | 未达标 | 0 | FAIL | 0/3 | not_run | 1 | `http://cj.1156zy.com/inc/api.php` |
| 33uu资源 | 未达标 | 0 | FAIL | 0/3 | not_run | 1 | `http://cj.1156zy.net/inc/api.php` |
