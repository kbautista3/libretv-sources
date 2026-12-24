# LibreTV 点播源猎手（仿 lx-hunter v2.1）检测报告

- **生成时间 (UTC)**：`2026-12-24T02:52:23.678927+00:00`
- **候选池总数**：`102`（L1 目录通过 `85` / L2 真实搜索通过 `73` / L3 播放流通过 `31`）
- **本次输出有效订阅源**：`69` 个（按质量分降序，上限 100）
- **搜索测试词**：`我的有罪之人、向往的冒险、凡人`
- **上游发现统计**：Feeds 成功 `32/32`（提取 `1213` 条，哈希去重跳过 `0`）；GitHub 仓库扫描 `12` 个（状态 `ok`，抓取文件 `65` 个，提取 `426` 条）

## 1. 状态变动摘要（连续 3 轮失败宽限机制）

- **新增入库**：`0` 个（无）
- **宽限保留（单次抖动未满 3 轮）**：`19` 个（火狐采集(streak=2)、爱奇艺资源(streak=1)、虎牙资源站(streak=2)、豪华资源(streak=2)、豪华采集(streak=2)、速播采集(streak=2)、速播资源站(streak=2)、新浪资源(streak=2)、光速资源(streak=2)、虎牙采集(streak=2)、速播资源(streak=2)、虎牙资源(streak=2)、虎牙资源(streak=2)、光速资源(streak=2)、TV-新浪资源(streak=2)、ext(streak=2)、ext(streak=2)、ext(streak=2)、ext(streak=2)）
- **连续失败满 3 轮自动撤回**：`4` 个（无尽影视、无尽资源me、wujinapi无尽、无尽资源3）

## 2. 当前订阅有效源列表（按质量分排序）

| 排名 | 名称 | 质量分 | L1延迟 | L2搜索命中 | L3流校验 | 连续失败 | 接口地址 |
|---:|---|---:|---:|---:|---|---:|---|
| 1 | 360资源站 | 100 | 335ms | 3/3 | m3u8+aes_seg(16384B) | 0 | `https://360zyzz.com/api.php/provide/vod` |
| 2 | 魔都动漫 | 95 | 597ms | 3/3 | m3u8+ts_0x47 | 0 | `https://caiji.moduapi.cc/api.php/provide/vod` |
| 3 | 魔都资源 | 95 | 733ms | 3/3 | m3u8+ts_0x47 | 0 | `https://www.mdzyapi.com/api.php/provide/vod` |
| 4 | 如意资源 | 95 | 778ms | 3/3 | m3u8+ts_0x47 | 0 | `http://cj.rycjapi.com/api.php/provide/vod` |
| 5 | 360采集 | 95 | 903ms | 3/3 | m3u8+aes_seg(16384B) | 0 | `https://360zy.com/api.php/provide/vod` |
| 6 | 魔都影视 | 90 | 1242ms | 3/3 | m3u8+ts_0x47 | 0 | `https://www.moduzy.com/api.php/provide/vod` |
| 7 | iqiyi资源 | 90 | 1254ms | 3/3 | m3u8+jpg_ts_disguise | 0 | `https://www.iqiyizyapi.com/api.php/provide/vod` |
| 8 | 如意资源 | 90 | 1487ms | 3/3 | m3u8+ts_0x47 | 0 | `https://cj.rycjapi.com/api.php/provide/vod` |
| 9 | 金鹰资源3 | 88 | 126ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://jyzyapi.com/provide/vod/from/jinyingm3u8/at/json` |
| 10 | 金鹰M3U8 | 88 | 137ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `http://jyzyapi.com/provide/vod/from/jinyingm3u8` |
| 11 | 金鹰资源 | 88 | 137ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://jyzyapi.com/api.php/provide/vod` |
| 12 | 金鹰影视 | 88 | 179ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://jyzyapi.com/provide/vod` |
| 13 | 非凡二月红 | 88 | 192ms | 2/3 | m3u8+ts_0x47 | 0 | `http://ffzy5.tv/api.php/provide/vod` |
| 14 | 红牛采集 | 88 | 203ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://www.hongniuzy2.com/api.php/provide/vod` |
| 15 | 红牛资源站 | 88 | 209ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `http://hongniuzy2.com/api.php/provide/vod` |
| 16 | ext | 88 | 212ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://www.hongniuzy2.com/api.php/provide/vod/from/hnm3u8` |
| 17 | 红牛M3U8 | 88 | 215ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `http://hongniuzy2.com/api.php/provide/vod/from/hnm3u8` |
| 18 | 无广非凡线 | 88 | 228ms | 2/3 | m3u8+ts_0x47 | 0 | `https://yonghu.ffzyapi8.com/api.php/provide/vod/from/ffm3u8/at/json` |
| 19 | 金鹰HTTP | 88 | 238ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `http://jinyingzy.com/provide/vod` |
| 20 | 红牛资源3 | 88 | 274ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://www.hongniuzy3.com/api.php/provide/vod` |
| 21 | 非凡资源 | 88 | 315ms | 2/3 | m3u8+ts_0x47 | 0 | `http://ffzy1.tv/api.php/provide/vod` |
| 22 | 樱花资源 | 88 | 396ms | 2/3 | m3u8+ts_0x47 | 0 | `https://yhzy.cc/api.php/provide/vod` |
| 23 | 金鹰点播 | 88 | 400ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://jinyingzy.com/api.php/provide/vod` |
| 24 | 非凡采集 | 83 | 588ms | 2/3 | m3u8+ts_0x47 | 0 | `http://ffzy.tv/api.php/provide/vod` |
| 25 | 非凡影视 | 83 | 645ms | 2/3 | m3u8+ts_0x47 | 0 | `https://cj.ffzyapi.com/api.php/provide/vod` |
| 26 | 非凡资源HTTPS | 83 | 787ms | 2/3 | m3u8+ts_0x47 | 0 | `https://ffzy5.tv/api.php/provide/vod` |
| 27 | 非凡资源 | 83 | 883ms | 2/3 | m3u8+ts_0x47 | 0 | `http://cj.ffzyapi.com/api.php/provide/vod` |
| 28 | 非凡API | 83 | 931ms | 2/3 | m3u8+ts_0x47 | 0 | `https://api.ffzyapi.com/api.php/provide/vod` |
| 29 | 大众资源 | 77 | 199ms | 1/3 | m3u8+aes_seg(16384B) | 0 | `https://cdn.dzzyapi.com/api.php/provide/vod` |
| 30 | 电影天堂 | 75 | 279ms | 3/3 | play_HTTP403 | 0 | `http://caiji.dyttzyapi.com/api.php/provide/vod` |
| 31 | 天堂资源 | 75 | 327ms | 3/3 | play_HTTP403 | 0 | `https://api.dyttcj.com/api.php/provide/vod` |
| 32 | 优质资源 | 75 | 372ms | 3/3 | play_HTTP403 | 0 | `https://api.yyzy-tv.vip/inc/apijson.php` |
| 33 | 优质资源 | 75 | 461ms | 3/3 | play_HTTP403 | 0 | `https://api.yzzy-api.com/inc/apijson.php` |
| 34 | 量子資源 | 75 | 490ms | 3/3 | play_HTTP404 | 0 | `http://cj.lziapi.com/api.php/provide/vod/from/lzm3u8` |
| 35 | 淘片资源mc10 | 72 | 591ms | 1/3 | m3u8+ts_0x47 | 0 | `https://taopianapi.com/cjapi/mc10/vod/json.html` |
| 36 | 淘片资源mc | 72 | 752ms | 1/3 | m3u8+ts_0x47 | 0 | `https://taopianapi.com/cjapi/mc/vod/json.html` |
| 37 | 高清2K | 70 | 512ms | 3/3 | play_HTTP403 | 0 | `https://api.1080zyku.com/inc/apijson.php` |
| 38 | 量子资源 | 70 | 572ms | 3/3 | play_HTTP404 | 0 | `https://lzizy1.com/api.php/provide/vod` |
| 39 | 艾旦影视 | 70 | 653ms | 3/3 | play_HTTP403 | 0 | `http://lovedan.net/api.php/provide/vod` |
| 40 | 量子资源 | 70 | 818ms | 3/3 | play_HTTP404 | 0 | `http://cj.lziapi.com/api.php/provide/vod` |
| 41 | 艾旦影视 | 70 | 914ms | 3/3 | play_HTTP403 | 0 | `https://lovedan.net/api.php/provide/vod` |
| 42 | 量子资源 | 70 | 975ms | 3/3 | play_HTTP404 | 0 | `https://cj.lzcaiji.com/api.php/provide/vod` |
| 43 | 量子直连 | 70 | 1093ms | 3/3 | play_HTTP404 | 0 | `https://cj.lziapi.com/api.php/provide/vod` |
| 44 | 巨量资源 | 65 | 1520ms | 3/3 | play_HTTP403 | 0 | `https://api.juliang.live/api/provide/vod` |
| 45 | U酷资源 | 63 | 208ms | 2/3 | play_HTTP403 | 0 | `https://api.ukuapi.com/api.php/provide/vod` |
| 46 | 百度采集 | 63 | 299ms | 2/3 | play_HTTP403 | 0 | `https://api.apibdzy.com/api.php/provide/vod` |
| 47 | U酷影视 | 63 | 381ms | 2/3 | play_HTTP403 | 0 | `https://api.ukuapi88.com/api.php/provide/vod` |
| 48 | 暴风资源 | 58 | 502ms | 2/3 | play_HTTP404 | 0 | `https://bfzy2.tv/api.php/provide/vod` |
| 49 | 暴风采集 | 58 | 588ms | 2/3 | play_HTTP404 | 0 | `https://bfzyapi.com/api.php/provide/vod` |
| 50 | 暴风影音 | 58 | 619ms | 2/3 | play_HTTP404 | 0 | `https://app.bfzyapi.com/api.php/provide/vod` |
| 51 | 爱奇艺资源 | 65 | 1256ms | 3/3 | seg_invalid(unknown_magic:1f8b0800) | 1 | `https://iqiyizyapi.com/api.php/provide/vod` |
| 52 | ext | 63 | 86ms | 2/3 | play_RemoteDisconnected | 2 | `https://api.guangsuapi.com/api.php/provide/vod/from/gsm3u8` |
| 53 | TV-新浪资源 | 63 | 132ms | 2/3 | play_RemoteDisconnected | 2 | `http://api.xinlangapi.com/xinlangapi.php/provide/vod` |
| 54 | 新浪资源 | 63 | 132ms | 2/3 | play_RemoteDisconnected | 2 | `https://api.xinlangapi.com/xinlangapi.php/provide/vod` |
| 55 | 光速资源 | 63 | 158ms | 2/3 | play_RemoteDisconnected | 2 | `https://api.guangsuapi.com/api.php/provide/vod` |
| 56 | 虎牙采集 | 63 | 176ms | 2/3 | play_RemoteDisconnected | 2 | `https://www.huyaapi.com/api.php/provide/vod/from/hym3u8` |
| 57 | 虎牙资源 | 63 | 229ms | 2/3 | play_RemoteDisconnected | 2 | `https://www.huyaapi.com/api.php/provide/vod` |
| 58 | 光速资源 | 63 | 271ms | 2/3 | play_RemoteDisconnected | 2 | `http://api.guangsuapi.com/api.php/provide/vod/from/gsm3u8` |
| 59 | 豪华采集 | 63 | 280ms | 2/3 | play_RemoteDisconnected | 2 | `https://hhzyapi.com/api.php/provide/vod/from/hhm3u8/at/json` |
| 60 | ext | 63 | 290ms | 2/3 | play_RemoteDisconnected | 2 | `https://hhzyapi.com/api.php/provide/vod/from/hhm3u8` |
| 61 | 火狐采集 | 63 | 302ms | 2/3 | play_RemoteDisconnected | 2 | `https://hhzyapi.com/api.php/provide/vod` |
| 62 | 虎牙资源站 | 63 | 373ms | 2/3 | play_RemoteDisconnected | 2 | `https://huyazy.net/api.php/provide/vod` |
| 63 | ext | 58 | 573ms | 2/3 | play_RemoteDisconnected | 2 | `https://api.xinlangapi.com/xinlangapi.php/provide/vod/from/xlm3u8` |
| 64 | 虎牙资源 | 58 | 591ms | 2/3 | play_RemoteDisconnected | 2 | `https://www.huyaapi.com/api.php/provide/vod/at/json` |
| 65 | ext | 58 | 671ms | 2/3 | play_RemoteDisconnected | 2 | `https://subocaiji.com/api.php/provide/vod/from/subm3u8` |
| 66 | 速播资源 | 58 | 708ms | 2/3 | play_RemoteDisconnected | 2 | `https://subocaiji.com/api.php/provide/vod` |
| 67 | 速播资源站 | 58 | 742ms | 2/3 | play_RemoteDisconnected | 2 | `https://www.suboziyuan.net/api.php/provide/vod` |
| 68 | 速播采集 | 58 | 880ms | 2/3 | play_RemoteDisconnected | 2 | `https://subocj.com/api.php/provide/vod` |
| 69 | 豪华资源 | 58 | 1183ms | 2/3 | play_RemoteDisconnected | 2 | `https://haohuazy.com/api.php/provide/vod` |

## 3. 未入选 / 失效候选源诊断明细（Top 80）

| 名称 | 状态 | 质量分 | L1 | L2搜索 | L3流校验 | 连续失败 | 接口地址 |
|---|---|---:|---|---|---|---|---|
| iKun资源 | 已撤回 | 75 | OK(155ms) | 3/3 | play_RemoteDisconnected | 4 | `https://ikunzyapi.com/api.php/provide/vod` |
| IK | 已撤回 | 75 | OK(147ms) | 3/3 | play_RemoteDisconnected | 4 | `https://ikunzyapi.com/api.php/provide/vod/from/ikm3u8` |
| 爱坤影视 | 已撤回 | 75 | OK(266ms) | 3/3 | play_RemoteDisconnected | 4 | `https://ikunzyapi.com/api.php/provide/vod/from/ikm3u8/at/json` |
| 金鹰云播 | 已撤回 | 63 | OK(161ms) | 2/3 | not_m3u8(bad_ct:text/html) | 15 | `https://jyzyapi.com/provide/vod/from/jinyingyun/at/json` |
| 最大资源站 | 已撤回 | 40 | OK(179ms) | 0/3 | fake_unfiltered_search | 3 | `http://zuidazy.me/api.php/provide/vod` |
| 牛牛资源 | 已撤回 | 40 | OK(312ms) | 0/3 | search_non_json | 25 | `https://api.niuniuzy.me/api.php/provide/vod` |
| wujinapi无尽 | 已撤回 | 40 | OK(267ms) | 0/3 | fake_unfiltered_search | 3 | `https://api.wujinapi.cc/api.php/provide/vod` |
| 无尽影视 | 已撤回 | 40 | OK(298ms) | 0/3 | fake_unfiltered_search | 3 | `https://api.wujinapi.com/api.php/provide/vod` |
| 无尽资源me | 已撤回 | 40 | OK(455ms) | 0/3 | fake_unfiltered_search | 3 | `https://api.wujinapi.me/api.php/provide/vod` |
| 无尽资源3 | 已撤回 | 40 | OK(295ms) | 0/3 | fake_unfiltered_search | 3 | `https://api.wujinapi.net/api.php/provide/vod` |
| 最大资源 | 已撤回 | 40 | OK(302ms) | 0/3 | fake_unfiltered_search | 3 | `https://api.zuidapi.com/api.php/provide/vod` |
| 快车资源 | 已撤回 | 40 | OK(288ms) | 0/3 | search_non_json | 25 | `https://caiji.kuaichezy.org/api.php/provide/vod` |
| 樱花动漫 | 已撤回 | 40 | OK(395ms) | 0/3 | search_HTTP403 | 25 | `https://m3u8.apiyhzy.com/api.php/provide/vod` |
| 索尼采集 | 已撤回 | 40 | OK(161ms) | 0/3 | search_non_json | 26 | `https://suoniapi.com/api.php/provide/vod` |
| 闪电资源 | 已撤回 | 40 | OK(256ms) | 0/3 | search_non_json | 25 | `https://xsd.sdzyapi.com/api.php/provide/vod` |
| 最大点播 | 已撤回 | 40 | OK(307ms) | 0/3 | fake_unfiltered_search | 3 | `https://zuidazy.me/api.php/provide/vod` |
| 小胡资源 | 已撤回 | 0 | FAIL | 0/3 | not_run | 26 | `http://c.xiaohu.icu/api.php/provide/vod` |
| 橘猫影视 | 已撤回 | 0 | FAIL | 0/3 | not_run | 25 | `http://www.zitv.cc/api.php/provide/vod` |
| 四九资源 | 已撤回 | 0 | FAIL | 0/3 | not_run | 26 | `https://49zy1.com/api.php/provide/vod` |
| 优质资源库 | 已撤回 | 0 | FAIL | 0/3 | not_run | 6 | `https://api.1080zyku.com/inc/api.php/provide/vod` |
| 极速资源 | 已撤回 | 0 | FAIL | 0/3 | not_run | 26 | `https://api.jszyapi.com/api.php/provide/vod` |
| 猫眼资源top | 已撤回 | 0 | FAIL | 0/3 | not_run | 6 | `https://api.maoyanapi.top/api.php/provide/vod` |
| 天空资源 | 已撤回 | 0 | FAIL | 0/3 | not_run | 26 | `https://api.tiankongapi.com/api.php/provide/vod` |
| 豆瓣资源 | 已撤回 | 0 | FAIL | 0/3 | not_run | 25 | `https://caiji.dbzy5.com/api.php/provide/vod` |
| 奇虎采集 | 已撤回 | 0 | FAIL | 0/3 | not_run | 26 | `https://caiji.qhzyapi.com/api.php/provide/vod` |
| 卧龙cc | 已撤回 | 0 | FAIL | 0/3 | not_run | 25 | `https://collect.wolongzy.cc/api.php/provide/vod` |
| 华为吧资源 | 已撤回 | 0 | FAIL | 0/3 | not_run | 6 | `https://hw8.live/api.php/provide/vod` |
| 可可采集 | 已撤回 | 0 | FAIL | 0/3 | not_run | 26 | `https://kekezy1.com/api.php/provide/vod` |
| 猫眼资源com | 已撤回 | 0 | FAIL | 0/3 | not_run | 6 | `https://maoyanzy.com/api.php/provide/vod` |
| 卧龙资源 | 已撤回 | 0 | FAIL | 0/3 | not_run | 26 | `https://wolongzyw.com/api.php/provide/vod` |
| 无尽资源com | 已撤回 | 0 | FAIL | 0/3 | not_run | 25 | `https://wujinzy.com/api.php/provide/vod` |
| 飞速采集 | 已撤回 | 0 | FAIL | 0/3 | not_run | 26 | `https://www.feisuzyapi.com/api.php/provide/vod` |
| 宝片资源 | 已撤回 | 0 | FAIL | 0/3 | not_run | 6 | `https://zpsps.com/api.php/provide/vod` |
