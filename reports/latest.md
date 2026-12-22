# LibreTV 点播源猎手（仿 lx-hunter v2.1）检测报告

- **生成时间 (UTC)**：`2026-12-22T03:26:51.757444+00:00`
- **候选池总数**：`379`（L1 目录通过 `99` / L2 真实搜索通过 `72` / L3 播放流通过 `56`）
- **本次输出有效订阅源**：`73` 个（按质量分降序，上限 100）
- **搜索测试词**：`我的有罪之人、向往的冒险、凡人`
- **上游发现统计**：Feeds 成功 `32/32`（提取 `1210` 条，哈希去重跳过 `0`）；GitHub 仓库扫描 `12` 个（状态 `ok`，抓取文件 `65` 个，提取 `464` 条）

## 1. 状态变动摘要（连续 3 轮失败宽限机制）

- **新增入库**：`19` 个（火狐采集、虎牙资源站、豪华资源、豪华采集、速播采集、速播资源站、新浪资源、光速资源、艾旦影视、虎牙采集、速播资源、虎牙资源、虎牙资源、光速资源、TV-新浪资源、ext、ext、ext、ext）
- **宽限保留（单次抖动未满 3 轮）**：`7` 个（爱坤影视(streak=2)、无尽影视(streak=1)、无尽资源me(streak=1)、iKun资源(streak=2)、IK(streak=2)、wujinapi无尽(streak=1)、无尽资源3(streak=1)）
- **连续失败满 3 轮自动撤回**：`0` 个（无）

## 2. 当前订阅有效源列表（按质量分排序）

| 排名 | 名称 | 质量分 | L1延迟 | L2搜索命中 | L3流校验 | 连续失败 | 接口地址 |
|---:|---|---:|---:|---:|---|---:|---|
| 1 | 360资源站 | 100 | 319ms | 3/3 | m3u8+aes_seg(16384B) | 0 | `https://360zyzz.com/api.php/provide/vod` |
| 2 | 魔都资源 | 100 | 375ms | 3/3 | m3u8+ts_0x47 | 0 | `https://www.mdzyapi.com/api.php/provide/vod` |
| 3 | 魔都动漫 | 100 | 396ms | 3/3 | m3u8+ts_0x47 | 0 | `https://caiji.moduapi.cc/api.php/provide/vod` |
| 4 | 量子資源 | 95 | 569ms | 3/3 | m3u8+ts_0x47 | 0 | `http://cj.lziapi.com/api.php/provide/vod/from/lzm3u8` |
| 5 | 量子资源 | 95 | 584ms | 3/3 | m3u8+ts_0x47 | 0 | `https://lzizy1.com/api.php/provide/vod` |
| 6 | 魔都影视 | 95 | 715ms | 3/3 | m3u8+ts_0x47 | 0 | `https://www.moduzy.com/api.php/provide/vod` |
| 7 | 360采集 | 95 | 764ms | 3/3 | m3u8+aes_seg(16384B) | 0 | `https://360zy.com/api.php/provide/vod` |
| 8 | 如意资源 | 95 | 863ms | 3/3 | m3u8+ts_0x47 | 0 | `http://cj.rycjapi.com/api.php/provide/vod` |
| 9 | 量子资源 | 95 | 961ms | 3/3 | m3u8+ts_0x47 | 0 | `http://cj.lziapi.com/api.php/provide/vod` |
| 10 | 爱奇艺资源 | 95 | 1180ms | 3/3 | m3u8+jpg_ts_disguise | 0 | `https://iqiyizyapi.com/api.php/provide/vod` |
| 11 | 量子直连 | 95 | 1183ms | 3/3 | m3u8+ts_0x47 | 0 | `https://cj.lziapi.com/api.php/provide/vod` |
| 12 | 量子资源 | 90 | 1225ms | 3/3 | m3u8+ts_0x47 | 0 | `https://cj.lzcaiji.com/api.php/provide/vod` |
| 13 | 如意资源 | 90 | 1561ms | 3/3 | m3u8+ts_0x47 | 0 | `https://cj.rycjapi.com/api.php/provide/vod` |
| 14 | iqiyi资源 | 90 | 1638ms | 3/3 | m3u8+jpg_ts_disguise | 0 | `https://www.iqiyizyapi.com/api.php/provide/vod` |
| 15 | 金鹰资源 | 88 | 33ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://jyzyapi.com/api.php/provide/vod` |
| 16 | 金鹰资源3 | 88 | 42ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://jyzyapi.com/provide/vod/from/jinyingm3u8/at/json` |
| 17 | ext | 88 | 48ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://api.guangsuapi.com/api.php/provide/vod/from/gsm3u8` |
| 18 | 金鹰影视 | 88 | 78ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://jyzyapi.com/provide/vod` |
| 19 | 金鹰M3U8 | 88 | 111ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `http://jyzyapi.com/provide/vod/from/jinyingm3u8` |
| 20 | 虎牙资源 | 88 | 116ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://www.huyaapi.com/api.php/provide/vod` |
| 21 | TV-新浪资源 | 88 | 139ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `http://api.xinlangapi.com/xinlangapi.php/provide/vod` |
| 22 | 光速资源 | 88 | 158ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `http://api.guangsuapi.com/api.php/provide/vod/from/gsm3u8` |
| 23 | 非凡资源 | 88 | 162ms | 2/3 | m3u8+ts_0x47 | 0 | `http://ffzy1.tv/api.php/provide/vod` |
| 24 | 虎牙采集 | 88 | 168ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://www.huyaapi.com/api.php/provide/vod/from/hym3u8` |
| 25 | 光速资源 | 88 | 181ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://api.guangsuapi.com/api.php/provide/vod` |
| 26 | 红牛采集 | 88 | 198ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://www.hongniuzy2.com/api.php/provide/vod` |
| 27 | ext | 88 | 231ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://www.hongniuzy2.com/api.php/provide/vod/from/hnm3u8` |
| 28 | 新浪资源 | 88 | 252ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://api.xinlangapi.com/xinlangapi.php/provide/vod` |
| 29 | 金鹰HTTP | 88 | 253ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `http://jinyingzy.com/provide/vod` |
| 30 | 豪华采集 | 88 | 279ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://hhzyapi.com/api.php/provide/vod/from/hhm3u8/at/json` |
| 31 | 非凡资源HTTPS | 88 | 281ms | 2/3 | m3u8+ts_0x47 | 0 | `https://ffzy5.tv/api.php/provide/vod` |
| 32 | 无广非凡线 | 88 | 284ms | 2/3 | m3u8+ts_0x47 | 0 | `https://yonghu.ffzyapi8.com/api.php/provide/vod/from/ffm3u8/at/json` |
| 33 | 百度采集 | 88 | 307ms | 2/3 | m3u8+jpg_ts_disguise | 0 | `https://api.apibdzy.com/api.php/provide/vod` |
| 34 | 红牛资源3 | 88 | 309ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://www.hongniuzy3.com/api.php/provide/vod` |
| 35 | 火狐采集 | 88 | 313ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://hhzyapi.com/api.php/provide/vod` |
| 36 | 红牛资源站 | 88 | 332ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `http://hongniuzy2.com/api.php/provide/vod` |
| 37 | 红牛M3U8 | 88 | 334ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `http://hongniuzy2.com/api.php/provide/vod/from/hnm3u8` |
| 38 | 樱花资源 | 88 | 345ms | 2/3 | m3u8+ts_0x47 | 0 | `https://yhzy.cc/api.php/provide/vod` |
| 39 | ext | 88 | 357ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://hhzyapi.com/api.php/provide/vod/from/hhm3u8` |
| 40 | 金鹰点播 | 88 | 400ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://jinyingzy.com/api.php/provide/vod` |
| 41 | 非凡采集 | 88 | 414ms | 2/3 | m3u8+ts_0x47 | 0 | `http://ffzy.tv/api.php/provide/vod` |
| 42 | 速播资源站 | 83 | 512ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://www.suboziyuan.net/api.php/provide/vod` |
| 43 | 虎牙资源 | 83 | 517ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://www.huyaapi.com/api.php/provide/vod/at/json` |
| 44 | 非凡二月红 | 83 | 620ms | 2/3 | m3u8+ts_0x47 | 0 | `http://ffzy5.tv/api.php/provide/vod` |
| 45 | 速播资源 | 83 | 659ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://subocaiji.com/api.php/provide/vod` |
| 46 | 虎牙资源站 | 83 | 672ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://huyazy.net/api.php/provide/vod` |
| 47 | ext | 83 | 698ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://subocaiji.com/api.php/provide/vod/from/subm3u8` |
| 48 | ext | 83 | 706ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://api.xinlangapi.com/xinlangapi.php/provide/vod/from/xlm3u8` |
| 49 | 豪华资源 | 83 | 730ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://haohuazy.com/api.php/provide/vod` |
| 50 | 非凡影视 | 83 | 787ms | 2/3 | m3u8+ts_0x47 | 0 | `https://cj.ffzyapi.com/api.php/provide/vod` |
| 51 | 速播采集 | 83 | 855ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://subocj.com/api.php/provide/vod` |
| 52 | 非凡资源 | 83 | 1040ms | 2/3 | m3u8+ts_0x47 | 0 | `http://cj.ffzyapi.com/api.php/provide/vod` |
| 53 | 非凡API | 83 | 1158ms | 2/3 | m3u8+ts_0x47 | 0 | `https://api.ffzyapi.com/api.php/provide/vod` |
| 54 | 大众资源 | 77 | 229ms | 1/3 | m3u8+aes_seg(16384B) | 0 | `https://cdn.dzzyapi.com/api.php/provide/vod` |
| 55 | 淘片资源mc10 | 77 | 379ms | 1/3 | m3u8+ts_0x47 | 0 | `https://taopianapi.com/cjapi/mc10/vod/json.html` |
| 56 | 天堂资源 | 75 | 378ms | 3/3 | play_HTTP403 | 0 | `https://api.dyttcj.com/api.php/provide/vod` |
| 57 | 优质资源 | 75 | 466ms | 3/3 | play_HTTP403 | 0 | `https://api.yzzy-api.com/inc/apijson.php` |
| 58 | 优质资源 | 75 | 485ms | 3/3 | play_HTTP403 | 0 | `https://api.yyzy-tv.vip/inc/apijson.php` |
| 59 | 淘片资源mc | 72 | 615ms | 1/3 | m3u8+ts_0x47 | 0 | `https://taopianapi.com/cjapi/mc/vod/json.html` |
| 60 | 电影天堂 | 70 | 638ms | 3/3 | play_HTTP403 | 0 | `http://caiji.dyttzyapi.com/api.php/provide/vod` |
| 61 | 艾旦影视 | 70 | 885ms | 3/3 | play_HTTP403 | 0 | `https://lovedan.net/api.php/provide/vod` |
| 62 | 高清2K | 70 | 904ms | 3/3 | play_HTTP403 | 0 | `https://api.1080zyku.com/inc/apijson.php` |
| 63 | 艾旦影视 | 70 | 969ms | 3/3 | play_HTTP403 | 0 | `http://lovedan.net/api.php/provide/vod` |
| 64 | 巨量资源 | 65 | 1557ms | 3/3 | play_HTTP403 | 0 | `https://api.juliang.live/api/provide/vod` |
| 65 | U酷影视 | 63 | 176ms | 2/3 | play_HTTP403 | 0 | `https://api.ukuapi88.com/api.php/provide/vod` |
| 66 | U酷资源 | 63 | 397ms | 2/3 | play_HTTP403 | 0 | `https://api.ukuapi.com/api.php/provide/vod` |
| 67 | IK | 75 | 161ms | 3/3 | play_RemoteDisconnected | 2 | `https://ikunzyapi.com/api.php/provide/vod/from/ikm3u8` |
| 68 | 爱坤影视 | 75 | 252ms | 3/3 | play_RemoteDisconnected | 2 | `https://ikunzyapi.com/api.php/provide/vod/from/ikm3u8/at/json` |
| 69 | iKun资源 | 75 | 325ms | 3/3 | play_RemoteDisconnected | 2 | `https://ikunzyapi.com/api.php/provide/vod` |
| 70 | 无尽影视 | 40 | 235ms | 0/3 | fake_unfiltered_search | 1 | `https://api.wujinapi.com/api.php/provide/vod` |
| 71 | 无尽资源3 | 40 | 260ms | 0/3 | fake_unfiltered_search | 1 | `https://api.wujinapi.net/api.php/provide/vod` |
| 72 | wujinapi无尽 | 40 | 261ms | 0/3 | fake_unfiltered_search | 1 | `https://api.wujinapi.cc/api.php/provide/vod` |
| 73 | 无尽资源me | 40 | 336ms | 0/3 | fake_unfiltered_search | 1 | `https://api.wujinapi.me/api.php/provide/vod` |

## 3. 未入选 / 失效候选源诊断明细（Top 80）

| 名称 | 状态 | 质量分 | L1 | L2搜索 | L3流校验 | 连续失败 | 接口地址 |
|---|---|---:|---|---|---|---|---|
| 极速采集 | 已撤回 | 63 | OK(105ms) | 2/3 | play_RemoteDisconnected | 6 | `https://jszyapi.com/api.php/provide/vod` |
| ext | 已撤回 | 63 | OK(332ms) | 2/3 | play_RemoteDisconnected | 6 | `https://jszyapi.com/api.php/provide/vod/from/jsm3u8` |
| 金鹰云播 | 已撤回 | 63 | OK(43ms) | 2/3 | not_m3u8(bad_ct:text/html) | 13 | `https://jyzyapi.com/provide/vod/from/jinyingyun/at/json` |
| 建安资源站 | 已撤回 | 40 | OK(441ms) | 0/3 | fake_unfiltered_search | 6 | `http://154.219.117.232:9981/jacloudapi.php/provide/vod` |
| sdzyapi.com | 已撤回 | 40 | OK(254ms) | 0/3 | search_non_json | 6 | `http://sdzyapi.com/api.php/provide/vod` |
| 牛牛资源 | 已撤回 | 40 | OK(282ms) | 0/3 | search_non_json | 23 | `https://api.niuniuzy.me/api.php/provide/vod` |
| OK资源 | 已撤回 | 40 | OK(268ms) | 0/3 | search_non_json | 6 | `https://api.okzyw.net/api.php/provide/vod` |
| 无水印资源网采集接口 | 已撤回 | 40 | OK(289ms) | 0/3 | search_non_json | 6 | `https://api.wsyzy.net/api.php/provide/vod` |
| 快车资源 | 已撤回 | 40 | OK(255ms) | 0/3 | search_non_json | 23 | `https://caiji.kuaichezy.org/api.php/provide/vod` |
| 鸭鸭资源 | 已撤回 | 40 | OK(272ms) | 0/3 | search_non_json | 6 | `https://cj.yayazy.net/api.php/provide/vod` |
| 樱花动漫 | 已撤回 | 40 | OK(343ms) | 0/3 | search_HTTP403 | 23 | `https://m3u8.apiyhzy.com/api.php/provide/vod` |
| 闪电资源 | 已撤回 | 40 | OK(260ms) | 0/3 | search_non_json | 6 | `https://sdzyapi.com/api.php/provide/vod` |
| 索尼采集 | 已撤回 | 40 | OK(119ms) | 0/3 | search_non_json | 24 | `https://suoniapi.com/api.php/provide/vod` |
| 索尼资源 | 已撤回 | 40 | OK(79ms) | 0/3 | search_non_json | 6 | `https://suoniapi.com/api.php/provide/vod/from/snm3u8` |
| 索尼采集站 | 已撤回 | 40 | OK(310ms) | 0/3 | search_non_json | 6 | `https://suonizy.net/api.php/provide/vod` |
| 天涯影视 | 已撤回 | 40 | OK(241ms) | 0/3 | search_non_json | 6 | `https://tyyszy.com/api.php/provide/vod` |
| 天涯影视 | 已撤回 | 40 | OK(235ms) | 0/3 | search_non_json | 6 | `https://tyyszyapi.com/api.php/provide/vod` |
| 闪电资源 | 已撤回 | 40 | OK(279ms) | 0/3 | search_non_json | 23 | `https://xsd.sdzyapi.com/api.php/provide/vod` |
| 1080资源库 | 已撤回 | 35 | OK(671ms) | 0/3 | fake_unfiltered_search | 6 | `https://api.1080zyku.com/inc/api_mac10.php` |
| 茅台资源 | 已撤回 | 35 | OK(1180ms) | 0/3 | code=1002 | 6 | `https://caiji.maotaizy.cc/api.php/provide/vod` |
| 茅台资源站 | 已撤回 | 35 | OK(1104ms) | 0/3 | code=1002 | 6 | `https://mtzy5.com/api.php/provide/vod` |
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
| 小胡资源 | 已撤回 | 0 | FAIL | 0/3 | not_run | 24 | `http://c.xiaohu.icu/api.php/provide/vod` |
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
| luobu.yss6080.com | 已撤回 | 0 | FAIL | 0/3 | not_run | 6 | `http://luobu.yss6080.com/api.php/provide/vod` |
| lz0716.com | 已撤回 | 0 | FAIL | 0/3 | not_run | 6 | `http://lz0716.com/api.php/provide/vod` |
| 色色 | 已撤回 | 0 | FAIL | 0/3 | not_run | 6 | `http://m.7777688.com/inc/api.php` |
| mytvhome.xyz | 已撤回 | 0 | FAIL | 0/3 | not_run | 6 | `http://mytvhome.xyz/api.php/provide/vod` |
| newtv.yanaifei.cn | 已撤回 | 0 | FAIL | 0/3 | not_run | 6 | `http://newtv.yanaifei.cn/api.php/provide/vod` |
| rctv.top | 已撤回 | 0 | FAIL | 0/3 | not_run | 6 | `http://rctv.top/api.php/provide/vod` |
