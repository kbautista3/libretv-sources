# LibreTV 点播源猎手（仿 lx-hunter v2.1）检测报告

- **生成时间 (UTC)**：`2026-12-16T09:55:54.717219+00:00`
- **候选池总数**：`98`（L1 目录通过 `85` / L2 真实搜索通过 `68` / L3 播放流通过 `37`）
- **本次输出有效订阅源**：`67` 个（按质量分降序，上限 100）
- **搜索测试词**：`我的有罪之人、向往的冒险、凡人`
- **上游发现统计**：Feeds 成功 `32/32`（提取 `1214` 条，哈希去重跳过 `0`）；GitHub 仓库扫描 `12` 个（状态 `ok`，抓取文件 `65` 个，提取 `468` 条）

## 1. 状态变动摘要（连续 3 轮失败宽限机制）

- **新增入库**：`0` 个（无）
- **宽限保留（单次抖动未满 3 轮）**：`18` 个（火狐采集(streak=1)、虎牙资源站(streak=1)、豪华资源(streak=1)、豪华采集(streak=1)、速播采集(streak=1)、速播资源站(streak=1)、新浪资源(streak=1)、光速资源(streak=1)、虎牙采集(streak=1)、速播资源(streak=1)、虎牙资源(streak=1)、虎牙资源(streak=1)、光速资源(streak=1)、TV-新浪资源(streak=1)、ext(streak=1)、ext(streak=1)、ext(streak=1)、ext(streak=1)）
- **连续失败满 3 轮自动撤回**：`0` 个（无）

## 2. 当前订阅有效源列表（按质量分排序）

| 排名 | 名称 | 质量分 | L1延迟 | L2搜索命中 | L3流校验 | 连续失败 | 接口地址 |
|---:|---|---:|---:|---:|---|---:|---|
| 1 | IK | 100 | 85ms | 3/3 | m3u8+ts_0x47 | 0 | `https://ikunzyapi.com/api.php/provide/vod/from/ikm3u8` |
| 2 | iKun资源 | 100 | 109ms | 3/3 | m3u8+ts_0x47 | 0 | `https://ikunzyapi.com/api.php/provide/vod` |
| 3 | 爱坤影视 | 100 | 147ms | 3/3 | m3u8+ts_0x47 | 0 | `https://ikunzyapi.com/api.php/provide/vod/from/ikm3u8/at/json` |
| 4 | 360资源站 | 100 | 252ms | 3/3 | m3u8+aes_seg(16384B) | 0 | `https://360zyzz.com/api.php/provide/vod` |
| 5 | 魔都资源 | 100 | 346ms | 3/3 | m3u8+ts_0x47 | 0 | `https://www.mdzyapi.com/api.php/provide/vod` |
| 6 | 魔都动漫 | 100 | 493ms | 3/3 | m3u8+ts_0x47 | 0 | `https://caiji.moduapi.cc/api.php/provide/vod` |
| 7 | 魔都影视 | 95 | 646ms | 3/3 | m3u8+ts_0x47 | 0 | `https://www.moduzy.com/api.php/provide/vod` |
| 8 | 如意资源 | 95 | 671ms | 3/3 | m3u8+ts_0x47 | 0 | `http://cj.rycjapi.com/api.php/provide/vod` |
| 9 | 爱奇艺资源 | 95 | 683ms | 3/3 | m3u8+jpg_ts_disguise | 0 | `https://iqiyizyapi.com/api.php/provide/vod` |
| 10 | 360采集 | 95 | 684ms | 3/3 | m3u8+aes_seg(16384B) | 0 | `https://360zy.com/api.php/provide/vod` |
| 11 | iqiyi资源 | 95 | 890ms | 3/3 | m3u8+jpg_ts_disguise | 0 | `https://www.iqiyizyapi.com/api.php/provide/vod` |
| 12 | 如意资源 | 90 | 1264ms | 3/3 | m3u8+ts_0x47 | 0 | `https://cj.rycjapi.com/api.php/provide/vod` |
| 13 | 金鹰资源 | 88 | 28ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://jyzyapi.com/api.php/provide/vod` |
| 14 | 金鹰M3U8 | 88 | 31ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `http://jyzyapi.com/provide/vod/from/jinyingm3u8` |
| 15 | 金鹰资源3 | 88 | 37ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://jyzyapi.com/provide/vod/from/jinyingm3u8/at/json` |
| 16 | 非凡二月红 | 88 | 69ms | 2/3 | m3u8+ts_0x47 | 0 | `http://ffzy5.tv/api.php/provide/vod` |
| 17 | 非凡资源 | 88 | 81ms | 2/3 | m3u8+ts_0x47 | 0 | `http://ffzy1.tv/api.php/provide/vod` |
| 18 | 金鹰影视 | 88 | 87ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://jyzyapi.com/provide/vod` |
| 19 | 非凡资源HTTPS | 88 | 95ms | 2/3 | m3u8+ts_0x47 | 0 | `https://ffzy5.tv/api.php/provide/vod` |
| 20 | ext | 88 | 112ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://www.hongniuzy2.com/api.php/provide/vod/from/hnm3u8` |
| 21 | 红牛采集 | 88 | 123ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://www.hongniuzy2.com/api.php/provide/vod` |
| 22 | 无广非凡线 | 88 | 124ms | 2/3 | m3u8+ts_0x47 | 0 | `https://yonghu.ffzyapi8.com/api.php/provide/vod/from/ffm3u8/at/json` |
| 23 | 金鹰HTTP | 88 | 137ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `http://jinyingzy.com/provide/vod` |
| 24 | 红牛资源3 | 88 | 152ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://www.hongniuzy3.com/api.php/provide/vod` |
| 25 | 金鹰点播 | 88 | 181ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://jinyingzy.com/api.php/provide/vod` |
| 26 | 红牛M3U8 | 88 | 202ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `http://hongniuzy2.com/api.php/provide/vod/from/hnm3u8` |
| 27 | 红牛资源站 | 88 | 206ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `http://hongniuzy2.com/api.php/provide/vod` |
| 28 | 非凡影视 | 88 | 218ms | 2/3 | m3u8+ts_0x47 | 0 | `https://cj.ffzyapi.com/api.php/provide/vod` |
| 29 | 猫眼资源com | 88 | 316ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://maoyanzy.com/api.php/provide/vod` |
| 30 | 非凡资源 | 88 | 449ms | 2/3 | m3u8+ts_0x47 | 0 | `http://cj.ffzyapi.com/api.php/provide/vod` |
| 31 | 非凡API | 88 | 457ms | 2/3 | m3u8+ts_0x47 | 0 | `https://api.ffzyapi.com/api.php/provide/vod` |
| 32 | 樱花资源 | 83 | 512ms | 2/3 | m3u8+ts_0x47 | 0 | `https://yhzy.cc/api.php/provide/vod` |
| 33 | 非凡采集 | 83 | 515ms | 2/3 | m3u8+ts_0x47 | 0 | `http://ffzy.tv/api.php/provide/vod` |
| 34 | 猫眼资源top | 83 | 538ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://api.maoyanapi.top/api.php/provide/vod` |
| 35 | 大众资源 | 77 | 124ms | 1/3 | m3u8+aes_seg(16384B) | 0 | `https://cdn.dzzyapi.com/api.php/provide/vod` |
| 36 | 淘片资源mc10 | 77 | 240ms | 1/3 | m3u8+ts_0x47 | 0 | `https://taopianapi.com/cjapi/mc10/vod/json.html` |
| 37 | 淘片资源mc | 77 | 349ms | 1/3 | m3u8+ts_0x47 | 0 | `https://taopianapi.com/cjapi/mc/vod/json.html` |
| 38 | 天堂资源 | 75 | 308ms | 3/3 | play_HTTP403 | 0 | `https://api.dyttcj.com/api.php/provide/vod` |
| 39 | 电影天堂 | 75 | 345ms | 3/3 | play_HTTP403 | 0 | `http://caiji.dyttzyapi.com/api.php/provide/vod` |
| 40 | 优质资源 | 75 | 466ms | 3/3 | play_HTTP403 | 0 | `https://api.yzzy-api.com/inc/apijson.php` |
| 41 | 高清2K | 75 | 490ms | 3/3 | play_HTTP403 | 0 | `https://api.1080zyku.com/inc/apijson.php` |
| 42 | 艾旦影视 | 70 | 856ms | 3/3 | play_HTTP403 | 0 | `http://lovedan.net/api.php/provide/vod` |
| 43 | 优质资源 | 70 | 962ms | 3/3 | play_HTTP403 | 0 | `https://api.yyzy-tv.vip/inc/apijson.php` |
| 44 | 麒麟资源 | 70 | 1187ms | 3/3 | play_HTTP403 | 0 | `https://www.qlys.cc/api.php/provide/vod` |
| 45 | 艾旦影视 | 65 | 1272ms | 3/3 | play_HTTP403 | 0 | `https://lovedan.net/api.php/provide/vod` |
| 46 | 巨量资源 | 65 | 1291ms | 3/3 | play_HTTP403 | 0 | `https://api.juliang.live/api/provide/vod` |
| 47 | U酷资源 | 63 | 111ms | 2/3 | play_HTTP403 | 0 | `https://api.ukuapi.com/api.php/provide/vod` |
| 48 | U酷影视 | 63 | 120ms | 2/3 | play_HTTP403 | 0 | `https://api.ukuapi88.com/api.php/provide/vod` |
| 49 | 百度采集 | 63 | 177ms | 2/3 | play_HTTP403 | 0 | `https://api.apibdzy.com/api.php/provide/vod` |
| 50 | ext | 63 | 35ms | 2/3 | play_RemoteDisconnected | 1 | `https://api.guangsuapi.com/api.php/provide/vod/from/gsm3u8` |
| 51 | 虎牙资源 | 63 | 63ms | 2/3 | play_RemoteDisconnected | 1 | `https://www.huyaapi.com/api.php/provide/vod` |
| 52 | 光速资源 | 63 | 68ms | 2/3 | play_RemoteDisconnected | 1 | `https://api.guangsuapi.com/api.php/provide/vod` |
| 53 | 光速资源 | 63 | 79ms | 2/3 | play_RemoteDisconnected | 1 | `http://api.guangsuapi.com/api.php/provide/vod/from/gsm3u8` |
| 54 | 虎牙采集 | 63 | 117ms | 2/3 | play_RemoteDisconnected | 1 | `https://www.huyaapi.com/api.php/provide/vod/from/hym3u8` |
| 55 | 虎牙资源站 | 63 | 145ms | 2/3 | play_RemoteDisconnected | 1 | `https://huyazy.net/api.php/provide/vod` |
| 56 | TV-新浪资源 | 63 | 179ms | 2/3 | play_RemoteDisconnected | 1 | `http://api.xinlangapi.com/xinlangapi.php/provide/vod` |
| 57 | 豪华采集 | 63 | 229ms | 2/3 | play_RemoteDisconnected | 1 | `https://hhzyapi.com/api.php/provide/vod/from/hhm3u8/at/json` |
| 58 | ext | 63 | 232ms | 2/3 | play_RemoteDisconnected | 1 | `https://hhzyapi.com/api.php/provide/vod/from/hhm3u8` |
| 59 | 火狐采集 | 63 | 289ms | 2/3 | play_RemoteDisconnected | 1 | `https://hhzyapi.com/api.php/provide/vod` |
| 60 | ext | 63 | 403ms | 2/3 | play_RemoteDisconnected | 1 | `https://subocaiji.com/api.php/provide/vod/from/subm3u8` |
| 61 | 速播资源 | 63 | 419ms | 2/3 | play_RemoteDisconnected | 1 | `https://subocaiji.com/api.php/provide/vod` |
| 62 | 新浪资源 | 58 | 550ms | 2/3 | play_RemoteDisconnected | 1 | `https://api.xinlangapi.com/xinlangapi.php/provide/vod` |
| 63 | 虎牙资源 | 58 | 627ms | 2/3 | play_RemoteDisconnected | 1 | `https://www.huyaapi.com/api.php/provide/vod/at/json` |
| 64 | 豪华资源 | 58 | 629ms | 2/3 | play_RemoteDisconnected | 1 | `https://haohuazy.com/api.php/provide/vod` |
| 65 | 速播资源站 | 58 | 642ms | 2/3 | play_RemoteDisconnected | 1 | `https://www.suboziyuan.net/api.php/provide/vod` |
| 66 | ext | 58 | 658ms | 2/3 | play_RemoteDisconnected | 1 | `https://api.xinlangapi.com/xinlangapi.php/provide/vod/from/xlm3u8` |
| 67 | 速播采集 | 58 | 760ms | 2/3 | play_RemoteDisconnected | 1 | `https://subocj.com/api.php/provide/vod` |

## 3. 未入选 / 失效候选源诊断明细（Top 80）

| 名称 | 状态 | 质量分 | L1 | L2搜索 | L3流校验 | 连续失败 | 接口地址 |
|---|---|---:|---|---|---|---|---|
| 金鹰云播 | 已撤回 | 63 | OK(34ms) | 2/3 | not_m3u8(bad_ct:text/html) | 7 | `https://jyzyapi.com/provide/vod/from/jinyingyun/at/json` |
| 牛牛资源 | 已撤回 | 40 | OK(177ms) | 0/3 | search_non_json | 17 | `https://api.niuniuzy.me/api.php/provide/vod` |
| wujinapi无尽 | 已撤回 | 40 | OK(153ms) | 0/3 | fake_unfiltered_search | 6 | `https://api.wujinapi.cc/api.php/provide/vod` |
| 无尽影视 | 已撤回 | 40 | OK(92ms) | 0/3 | fake_unfiltered_search | 6 | `https://api.wujinapi.com/api.php/provide/vod` |
| 无尽资源me | 已撤回 | 40 | OK(37ms) | 0/3 | fake_unfiltered_search | 5 | `https://api.wujinapi.me/api.php/provide/vod` |
| 无尽资源3 | 已撤回 | 40 | OK(154ms) | 0/3 | fake_unfiltered_search | 6 | `https://api.wujinapi.net/api.php/provide/vod` |
| 快车资源 | 已撤回 | 40 | OK(180ms) | 0/3 | search_non_json | 17 | `https://caiji.kuaichezy.org/api.php/provide/vod` |
| 索尼采集 | 已撤回 | 40 | OK(139ms) | 0/3 | search_non_json | 18 | `https://suoniapi.com/api.php/provide/vod` |
| 闪电资源 | 已撤回 | 40 | OK(223ms) | 0/3 | search_non_json | 17 | `https://xsd.sdzyapi.com/api.php/provide/vod` |
| 樱花动漫 | 已撤回 | 35 | OK(517ms) | 0/3 | search_HTTP403 | 17 | `https://m3u8.apiyhzy.com/api.php/provide/vod` |
| 小胡资源 | 已撤回 | 0 | FAIL | 0/3 | not_run | 18 | `http://c.xiaohu.icu/api.php/provide/vod` |
| 量子资源 | 未达标 | 0 | OK(641ms) | 3/3 | adult_content_filtered | 2 | `http://cj.lziapi.com/api.php/provide/vod` |
| 量子資源 | 未达标 | 0 | OK(456ms) | 3/3 | adult_content_filtered | 2 | `http://cj.lziapi.com/api.php/provide/vod/from/lzm3u8` |
| www.feifei67.com | 已撤回 | 0 | FAIL | 0/3 | not_run | 3 | `http://www.feifei67.com/api.php/provide/vod` |
| 橘猫影视 | 已撤回 | 0 | FAIL | 0/3 | not_run | 17 | `http://www.zitv.cc/api.php/provide/vod` |
| 四九资源 | 已撤回 | 0 | FAIL | 0/3 | not_run | 18 | `https://49zy1.com/api.php/provide/vod` |
| 极速资源 | 已撤回 | 0 | FAIL | 0/3 | not_run | 18 | `https://api.jszyapi.com/api.php/provide/vod` |
| 天空资源 | 已撤回 | 0 | FAIL | 0/3 | not_run | 18 | `https://api.tiankongapi.com/api.php/provide/vod` |
| 暴风影音 | 未达标 | 0 | OK(487ms) | 2/3 | adult_content_filtered | 2 | `https://app.bfzyapi.com/api.php/provide/vod` |
| 暴风资源 | 未达标 | 0 | OK(417ms) | 2/3 | adult_content_filtered | 2 | `https://bfzy2.tv/api.php/provide/vod` |
| 暴风采集 | 未达标 | 0 | OK(471ms) | 2/3 | adult_content_filtered | 2 | `https://bfzyapi.com/api.php/provide/vod` |
| 豆瓣资源 | 已撤回 | 0 | FAIL | 0/3 | not_run | 17 | `https://caiji.dbzy5.com/api.php/provide/vod` |
| 奇虎采集 | 已撤回 | 0 | FAIL | 0/3 | not_run | 18 | `https://caiji.qhzyapi.com/api.php/provide/vod` |
| 量子资源 | 未达标 | 0 | OK(775ms) | 3/3 | adult_content_filtered | 2 | `https://cj.lzcaiji.com/api.php/provide/vod` |
| 量子直连 | 未达标 | 0 | OK(802ms) | 3/3 | adult_content_filtered | 2 | `https://cj.lziapi.com/api.php/provide/vod` |
| 卧龙cc | 已撤回 | 0 | FAIL | 0/3 | not_run | 17 | `https://collect.wolongzy.cc/api.php/provide/vod` |
| 可可采集 | 已撤回 | 0 | FAIL | 0/3 | not_run | 18 | `https://kekezy1.com/api.php/provide/vod` |
| 量子资源 | 未达标 | 0 | OK(465ms) | 3/3 | adult_content_filtered | 2 | `https://lzizy1.com/api.php/provide/vod` |
| 卧龙资源 | 已撤回 | 0 | FAIL | 0/3 | not_run | 18 | `https://wolongzyw.com/api.php/provide/vod` |
| 无尽资源com | 已撤回 | 0 | FAIL | 0/3 | not_run | 17 | `https://wujinzy.com/api.php/provide/vod` |
| 飞速采集 | 已撤回 | 0 | FAIL | 0/3 | not_run | 18 | `https://www.feisuzyapi.com/api.php/provide/vod` |
