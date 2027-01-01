# LibreTV 点播源猎手（仿 lx-hunter v2.1）检测报告

- **生成时间 (UTC)**：`2027-01-01T03:01:24.536432+00:00`
- **候选池总数**：`102`（L1 目录通过 `83` / L2 真实搜索通过 `71` / L3 播放流通过 `38`）
- **本次输出有效订阅源**：`53` 个（按质量分降序，上限 100）
- **搜索测试词**：`我的有罪之人、向往的冒险、凡人`
- **上游发现统计**：Feeds 成功 `32/32`（提取 `1192` 条，哈希去重跳过 `0`）；GitHub 仓库扫描 `12` 个（状态 `ok`，抓取文件 `65` 个，提取 `424` 条）

## 1. 状态变动摘要（连续 3 轮失败宽限机制）

- **新增入库**：`0` 个（无）
- **宽限保留（单次抖动未满 3 轮）**：`1` 个（金鹰云播(streak=1)）
- **连续失败满 3 轮自动撤回**：`7` 个（火狐采集、虎牙资源站、艾旦影视、艾旦影视、虎牙采集、虎牙资源、虎牙资源）

## 2. 当前订阅有效源列表（按质量分排序）

| 排名 | 名称 | 质量分 | L1延迟 | L2搜索命中 | L3流校验 | 连续失败 | 接口地址 |
|---:|---|---:|---:|---:|---|---:|---|
| 1 | IK | 100 | 158ms | 3/3 | m3u8+ts_0x47 | 0 | `https://ikunzyapi.com/api.php/provide/vod/from/ikm3u8` |
| 2 | iKun资源 | 100 | 166ms | 3/3 | m3u8+ts_0x47 | 0 | `https://ikunzyapi.com/api.php/provide/vod` |
| 3 | 爱坤影视 | 100 | 287ms | 3/3 | m3u8+ts_0x47 | 0 | `https://ikunzyapi.com/api.php/provide/vod/from/ikm3u8/at/json` |
| 4 | 360资源站 | 100 | 317ms | 3/3 | m3u8+aes_seg(16384B) | 0 | `https://360zyzz.com/api.php/provide/vod` |
| 5 | 魔都资源 | 95 | 578ms | 3/3 | m3u8+ts_0x47 | 0 | `https://www.mdzyapi.com/api.php/provide/vod` |
| 6 | 魔都动漫 | 95 | 785ms | 3/3 | m3u8+ts_0x47 | 0 | `https://caiji.moduapi.cc/api.php/provide/vod` |
| 7 | 如意资源 | 95 | 881ms | 3/3 | m3u8+ts_0x47 | 0 | `http://cj.rycjapi.com/api.php/provide/vod` |
| 8 | 360采集 | 90 | 1558ms | 3/3 | m3u8+aes_seg(16384B) | 0 | `https://360zy.com/api.php/provide/vod` |
| 9 | 如意资源 | 90 | 1567ms | 3/3 | m3u8+ts_0x47 | 0 | `https://cj.rycjapi.com/api.php/provide/vod` |
| 10 | 魔都影视 | 90 | 1715ms | 3/3 | m3u8+ts_0x47 | 0 | `https://www.moduzy.com/api.php/provide/vod` |
| 11 | 爱奇艺资源 | 90 | 1926ms | 3/3 | m3u8+jpg_ts_disguise | 0 | `https://iqiyizyapi.com/api.php/provide/vod` |
| 12 | iqiyi资源 | 90 | 2181ms | 3/3 | m3u8+jpg_ts_disguise | 0 | `https://www.iqiyizyapi.com/api.php/provide/vod` |
| 13 | 金鹰资源 | 88 | 45ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://jyzyapi.com/api.php/provide/vod` |
| 14 | 金鹰资源3 | 88 | 46ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://jyzyapi.com/provide/vod/from/jinyingm3u8/at/json` |
| 15 | 金鹰影视 | 88 | 88ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://jyzyapi.com/provide/vod` |
| 16 | 金鹰M3U8 | 88 | 118ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `http://jyzyapi.com/provide/vod/from/jinyingm3u8` |
| 17 | 红牛资源站 | 88 | 135ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `http://hongniuzy2.com/api.php/provide/vod` |
| 18 | 非凡二月红 | 88 | 203ms | 2/3 | m3u8+ts_0x47 | 0 | `http://ffzy5.tv/api.php/provide/vod` |
| 19 | 红牛采集 | 88 | 204ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://www.hongniuzy2.com/api.php/provide/vod` |
| 20 | 非凡资源 | 88 | 216ms | 2/3 | m3u8+ts_0x47 | 0 | `http://ffzy1.tv/api.php/provide/vod` |
| 21 | ext | 88 | 219ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://www.hongniuzy2.com/api.php/provide/vod/from/hnm3u8` |
| 22 | 金鹰HTTP | 88 | 235ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `http://jinyingzy.com/provide/vod` |
| 23 | 无广非凡线 | 88 | 253ms | 2/3 | m3u8+ts_0x47 | 0 | `https://yonghu.ffzyapi8.com/api.php/provide/vod/from/ffm3u8/at/json` |
| 24 | 非凡资源HTTPS | 88 | 266ms | 2/3 | m3u8+ts_0x47 | 0 | `https://ffzy5.tv/api.php/provide/vod` |
| 25 | 非凡采集 | 88 | 277ms | 2/3 | m3u8+ts_0x47 | 0 | `http://ffzy.tv/api.php/provide/vod` |
| 26 | 红牛资源3 | 88 | 312ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://www.hongniuzy3.com/api.php/provide/vod` |
| 27 | 樱花资源 | 88 | 319ms | 2/3 | m3u8+ts_0x47 | 0 | `https://yhzy.cc/api.php/provide/vod` |
| 28 | 金鹰点播 | 88 | 338ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://jinyingzy.com/api.php/provide/vod` |
| 29 | 红牛M3U8 | 88 | 379ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `http://hongniuzy2.com/api.php/provide/vod/from/hnm3u8` |
| 30 | 暴风采集 | 88 | 383ms | 2/3 | m3u8+ts_0x47 | 0 | `https://bfzyapi.com/api.php/provide/vod` |
| 31 | 暴风资源 | 83 | 539ms | 2/3 | m3u8+ts_0x47 | 0 | `https://bfzy2.tv/api.php/provide/vod` |
| 32 | 暴风影音 | 83 | 596ms | 2/3 | m3u8+ts_0x47 | 0 | `https://app.bfzyapi.com/api.php/provide/vod` |
| 33 | 非凡影视 | 83 | 718ms | 2/3 | m3u8+ts_0x47 | 0 | `https://cj.ffzyapi.com/api.php/provide/vod` |
| 34 | 非凡API | 83 | 1186ms | 2/3 | m3u8+ts_0x47 | 0 | `https://api.ffzyapi.com/api.php/provide/vod` |
| 35 | 非凡资源 | 83 | 1188ms | 2/3 | m3u8+ts_0x47 | 0 | `http://cj.ffzyapi.com/api.php/provide/vod` |
| 36 | 大众资源 | 77 | 212ms | 1/3 | m3u8+aes_seg(16384B) | 0 | `https://cdn.dzzyapi.com/api.php/provide/vod` |
| 37 | 淘片资源mc10 | 77 | 440ms | 1/3 | m3u8+ts_0x47 | 0 | `https://taopianapi.com/cjapi/mc10/vod/json.html` |
| 38 | 优质资源 | 75 | 440ms | 3/3 | play_HTTP403 | 0 | `https://api.yzzy-api.com/inc/apijson.php` |
| 39 | 电影天堂 | 75 | 443ms | 3/3 | play_HTTP403 | 0 | `http://caiji.dyttzyapi.com/api.php/provide/vod` |
| 40 | 天堂资源 | 75 | 450ms | 3/3 | play_HTTP403 | 0 | `https://api.dyttcj.com/api.php/provide/vod` |
| 41 | 淘片资源mc | 72 | 630ms | 1/3 | m3u8+ts_0x47 | 0 | `https://taopianapi.com/cjapi/mc/vod/json.html` |
| 42 | 量子資源 | 70 | 531ms | 3/3 | play_HTTP404 | 0 | `http://cj.lziapi.com/api.php/provide/vod/from/lzm3u8` |
| 43 | 量子资源 | 70 | 557ms | 3/3 | play_HTTP404 | 0 | `https://lzizy1.com/api.php/provide/vod` |
| 44 | 优质资源 | 70 | 672ms | 3/3 | play_HTTP403 | 0 | `https://api.yyzy-tv.vip/inc/apijson.php` |
| 45 | 高清2K | 70 | 760ms | 3/3 | play_HTTP403 | 0 | `https://api.1080zyku.com/inc/apijson.php` |
| 46 | 量子资源 | 70 | 1070ms | 3/3 | play_HTTP404 | 0 | `http://cj.lziapi.com/api.php/provide/vod` |
| 47 | 量子资源 | 70 | 1143ms | 3/3 | play_HTTP404 | 0 | `https://cj.lzcaiji.com/api.php/provide/vod` |
| 48 | 量子直连 | 65 | 1356ms | 3/3 | play_HTTP404 | 0 | `https://cj.lziapi.com/api.php/provide/vod` |
| 49 | 巨量资源 | 65 | 1628ms | 3/3 | play_HTTP403 | 0 | `https://api.juliang.live/api/provide/vod` |
| 50 | 百度采集 | 63 | 251ms | 2/3 | play_HTTP403 | 0 | `https://api.apibdzy.com/api.php/provide/vod` |
| 51 | U酷影视 | 63 | 378ms | 2/3 | play_HTTP403 | 0 | `https://api.ukuapi88.com/api.php/provide/vod` |
| 52 | U酷资源 | 63 | 381ms | 2/3 | play_HTTP403 | 0 | `https://api.ukuapi.com/api.php/provide/vod` |
| 53 | 金鹰云播 | 63 | 73ms | 2/3 | not_m3u8(bad_ct:text/html) | 1 | `https://jyzyapi.com/provide/vod/from/jinyingyun/at/json` |

## 3. 未入选 / 失效候选源诊断明细（Top 80）

| 名称 | 状态 | 质量分 | L1 | L2搜索 | L3流校验 | 连续失败 | 接口地址 |
|---|---|---:|---|---|---|---|---|
| 光速资源 | 已撤回 | 63 | OK(220ms) | 2/3 | play_RemoteDisconnected | 3 | `http://api.guangsuapi.com/api.php/provide/vod/from/gsm3u8` |
| TV-新浪资源 | 已撤回 | 63 | OK(225ms) | 2/3 | play_RemoteDisconnected | 3 | `http://api.xinlangapi.com/xinlangapi.php/provide/vod` |
| 光速资源 | 已撤回 | 63 | OK(321ms) | 2/3 | play_RemoteDisconnected | 10 | `https://api.guangsuapi.com/api.php/provide/vod` |
| ext | 已撤回 | 63 | OK(56ms) | 2/3 | play_RemoteDisconnected | 3 | `https://api.guangsuapi.com/api.php/provide/vod/from/gsm3u8` |
| 新浪资源 | 已撤回 | 63 | OK(219ms) | 2/3 | play_RemoteDisconnected | 10 | `https://api.xinlangapi.com/xinlangapi.php/provide/vod` |
| 豪华资源 | 已撤回 | 63 | OK(343ms) | 2/3 | play_RemoteDisconnected | 10 | `https://haohuazy.com/api.php/provide/vod` |
| 火狐采集 | 已撤回 | 63 | OK(111ms) | 2/3 | play_RemoteDisconnected | 3 | `https://hhzyapi.com/api.php/provide/vod` |
| ext | 已撤回 | 63 | OK(324ms) | 2/3 | play_RemoteDisconnected | 3 | `https://hhzyapi.com/api.php/provide/vod/from/hhm3u8` |
| 豪华采集 | 已撤回 | 63 | OK(306ms) | 2/3 | play_RemoteDisconnected | 10 | `https://hhzyapi.com/api.php/provide/vod/from/hhm3u8/at/json` |
| 虎牙资源站 | 已撤回 | 63 | OK(384ms) | 2/3 | play_RemoteDisconnected | 3 | `https://huyazy.net/api.php/provide/vod` |
| 虎牙资源 | 已撤回 | 63 | OK(86ms) | 2/3 | play_RemoteDisconnected | 3 | `https://www.huyaapi.com/api.php/provide/vod` |
| 虎牙资源 | 已撤回 | 63 | OK(225ms) | 2/3 | play_RemoteDisconnected | 3 | `https://www.huyaapi.com/api.php/provide/vod/at/json` |
| 虎牙采集 | 已撤回 | 63 | OK(163ms) | 2/3 | play_RemoteDisconnected | 3 | `https://www.huyaapi.com/api.php/provide/vod/from/hym3u8` |
| ext | 已撤回 | 58 | OK(626ms) | 2/3 | play_RemoteDisconnected | 3 | `https://api.xinlangapi.com/xinlangapi.php/provide/vod/from/xlm3u8` |
| 速播资源 | 已撤回 | 58 | OK(613ms) | 2/3 | play_RemoteDisconnected | 3 | `https://subocaiji.com/api.php/provide/vod` |
| ext | 已撤回 | 58 | OK(696ms) | 2/3 | play_RemoteDisconnected | 3 | `https://subocaiji.com/api.php/provide/vod/from/subm3u8` |
| 速播采集 | 已撤回 | 58 | OK(887ms) | 2/3 | play_RemoteDisconnected | 10 | `https://subocj.com/api.php/provide/vod` |
| 速播资源站 | 已撤回 | 58 | OK(706ms) | 2/3 | play_RemoteDisconnected | 10 | `https://www.suboziyuan.net/api.php/provide/vod` |
| 最大资源站 | 已撤回 | 40 | OK(149ms) | 0/3 | fake_unfiltered_search | 4 | `http://zuidazy.me/api.php/provide/vod` |
| 牛牛资源 | 已撤回 | 40 | OK(254ms) | 0/3 | search_non_json | 33 | `https://api.niuniuzy.me/api.php/provide/vod` |
| wujinapi无尽 | 已撤回 | 40 | OK(274ms) | 0/3 | fake_unfiltered_search | 4 | `https://api.wujinapi.cc/api.php/provide/vod` |
| 无尽影视 | 已撤回 | 40 | OK(280ms) | 0/3 | fake_unfiltered_search | 4 | `https://api.wujinapi.com/api.php/provide/vod` |
| 无尽资源me | 已撤回 | 40 | OK(147ms) | 0/3 | fake_unfiltered_search | 4 | `https://api.wujinapi.me/api.php/provide/vod` |
| 无尽资源3 | 已撤回 | 40 | OK(306ms) | 0/3 | fake_unfiltered_search | 4 | `https://api.wujinapi.net/api.php/provide/vod` |
| 最大资源 | 已撤回 | 40 | OK(232ms) | 0/3 | fake_unfiltered_search | 4 | `https://api.zuidapi.com/api.php/provide/vod` |
| 快车资源 | 已撤回 | 40 | OK(240ms) | 0/3 | search_non_json | 33 | `https://caiji.kuaichezy.org/api.php/provide/vod` |
| 樱花动漫 | 已撤回 | 40 | OK(355ms) | 0/3 | search_HTTP403 | 33 | `https://m3u8.apiyhzy.com/api.php/provide/vod` |
| 索尼采集 | 已撤回 | 40 | OK(115ms) | 0/3 | search_non_json | 34 | `https://suoniapi.com/api.php/provide/vod` |
| 闪电资源 | 已撤回 | 40 | OK(276ms) | 0/3 | search_non_json | 33 | `https://xsd.sdzyapi.com/api.php/provide/vod` |
| 最大点播 | 已撤回 | 40 | OK(210ms) | 0/3 | fake_unfiltered_search | 4 | `https://zuidazy.me/api.php/provide/vod` |
| 小胡资源 | 已撤回 | 0 | FAIL | 0/3 | not_run | 34 | `http://c.xiaohu.icu/api.php/provide/vod` |
| 艾旦影视 | 已撤回 | 0 | FAIL | 0/3 | not_run | 3 | `http://lovedan.net/api.php/provide/vod` |
| 橘猫影视 | 已撤回 | 0 | FAIL | 0/3 | not_run | 33 | `http://www.zitv.cc/api.php/provide/vod` |
| 四九资源 | 已撤回 | 0 | FAIL | 0/3 | not_run | 34 | `https://49zy1.com/api.php/provide/vod` |
| 优质资源库 | 已撤回 | 0 | FAIL | 0/3 | not_run | 6 | `https://api.1080zyku.com/inc/api.php/provide/vod` |
| 极速资源 | 已撤回 | 0 | FAIL | 0/3 | not_run | 34 | `https://api.jszyapi.com/api.php/provide/vod` |
| 猫眼资源top | 已撤回 | 0 | FAIL | 0/3 | not_run | 14 | `https://api.maoyanapi.top/api.php/provide/vod` |
| 天空资源 | 已撤回 | 0 | FAIL | 0/3 | not_run | 34 | `https://api.tiankongapi.com/api.php/provide/vod` |
| 豆瓣资源 | 已撤回 | 0 | FAIL | 0/3 | not_run | 33 | `https://caiji.dbzy5.com/api.php/provide/vod` |
| 奇虎采集 | 已撤回 | 0 | FAIL | 0/3 | not_run | 34 | `https://caiji.qhzyapi.com/api.php/provide/vod` |
| 卧龙cc | 已撤回 | 0 | FAIL | 0/3 | not_run | 33 | `https://collect.wolongzy.cc/api.php/provide/vod` |
| 华为吧资源 | 已撤回 | 0 | FAIL | 0/3 | not_run | 6 | `https://hw8.live/api.php/provide/vod` |
| 可可采集 | 已撤回 | 0 | FAIL | 0/3 | not_run | 34 | `https://kekezy1.com/api.php/provide/vod` |
| 艾旦影视 | 已撤回 | 0 | FAIL | 0/3 | not_run | 3 | `https://lovedan.net/api.php/provide/vod` |
| 猫眼资源com | 已撤回 | 0 | FAIL | 0/3 | not_run | 14 | `https://maoyanzy.com/api.php/provide/vod` |
| 卧龙资源 | 已撤回 | 0 | FAIL | 0/3 | not_run | 34 | `https://wolongzyw.com/api.php/provide/vod` |
| 无尽资源com | 已撤回 | 0 | FAIL | 0/3 | not_run | 33 | `https://wujinzy.com/api.php/provide/vod` |
| 飞速采集 | 已撤回 | 0 | FAIL | 0/3 | not_run | 34 | `https://www.feisuzyapi.com/api.php/provide/vod` |
| 宝片资源 | 已撤回 | 0 | FAIL | 0/3 | not_run | 6 | `https://zpsps.com/api.php/provide/vod` |
