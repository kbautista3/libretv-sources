# LibreTV 点播源猎手（仿 lx-hunter v2.1）检测报告

- **生成时间 (UTC)**：`2026-12-08T07:50:02.652740+00:00`
- **候选池总数**：`88`（L1 目录通过 `70` / L2 真实搜索通过 `65` / L3 播放流通过 `41`）
- **本次输出有效订阅源**：`61` 个（按质量分降序，上限 100）
- **搜索测试词**：`我的有罪之人、向往的冒险、凡人`
- **上游发现统计**：Feeds 成功 `32/32`（提取 `1196` 条，哈希去重跳过 `0`）；GitHub 仓库扫描 `12` 个（状态 `ok`，抓取文件 `65` 个，提取 `423` 条）

## 1. 状态变动摘要（连续 3 轮失败宽限机制）

- **新增入库**：`0` 个（无）
- **宽限保留（单次抖动未满 3 轮）**：`5` 个（猫眼资源com(streak=1)、高清2K(streak=1)、优质资源(streak=1)、巨量资源(streak=1)、优质资源(streak=1)）
- **连续失败满 3 轮自动撤回**：`0` 个（无）

## 2. 当前订阅有效源列表（按质量分排序）

| 排名 | 名称 | 质量分 | L1延迟 | L2搜索命中 | L3流校验 | 连续失败 | 接口地址 |
|---:|---|---:|---:|---:|---|---:|---|
| 1 | iKun资源 | 100 | 117ms | 3/3 | m3u8+ts_0x47 | 0 | `https://ikunzyapi.com/api.php/provide/vod` |
| 2 | IK | 100 | 149ms | 3/3 | m3u8+ts_0x47 | 0 | `https://ikunzyapi.com/api.php/provide/vod/from/ikm3u8` |
| 3 | 魔都资源 | 100 | 169ms | 3/3 | m3u8+ts_0x47 | 0 | `https://www.mdzyapi.com/api.php/provide/vod` |
| 4 | 爱坤影视 | 100 | 170ms | 3/3 | m3u8+ts_0x47 | 0 | `https://ikunzyapi.com/api.php/provide/vod/from/ikm3u8/at/json` |
| 5 | 360资源站 | 100 | 197ms | 3/3 | m3u8+aes_seg(16384B) | 0 | `https://360zyzz.com/api.php/provide/vod` |
| 6 | 魔都动漫 | 100 | 436ms | 3/3 | m3u8+ts_0x47 | 0 | `https://caiji.moduapi.cc/api.php/provide/vod` |
| 7 | 量子资源 | 100 | 440ms | 3/3 | m3u8+ts_0x47 | 0 | `https://lzizy1.com/api.php/provide/vod` |
| 8 | 魔都影视 | 100 | 458ms | 3/3 | m3u8+ts_0x47 | 0 | `https://www.moduzy.com/api.php/provide/vod` |
| 9 | 如意资源 | 95 | 532ms | 3/3 | m3u8+ts_0x47 | 0 | `http://cj.rycjapi.com/api.php/provide/vod` |
| 10 | 量子资源 | 95 | 929ms | 3/3 | m3u8+ts_0x47 | 0 | `https://cj.lzcaiji.com/api.php/provide/vod` |
| 11 | 麒麟资源 | 95 | 983ms | 3/3 | m3u8+ts_0x47 | 0 | `https://www.qlys.cc/api.php/provide/vod` |
| 12 | 量子资源 | 95 | 1075ms | 3/3 | m3u8+ts_0x47 | 0 | `http://cj.lziapi.com/api.php/provide/vod` |
| 13 | 量子直连 | 95 | 1151ms | 3/3 | m3u8+ts_0x47 | 0 | `https://cj.lziapi.com/api.php/provide/vod` |
| 14 | 360采集 | 90 | 1224ms | 3/3 | m3u8+aes_seg(16384B) | 0 | `https://360zy.com/api.php/provide/vod` |
| 15 | 如意资源 | 90 | 1740ms | 3/3 | m3u8+ts_0x47 | 0 | `https://cj.rycjapi.com/api.php/provide/vod` |
| 16 | iqiyi资源 | 90 | 1758ms | 3/3 | m3u8+jpg_ts_disguise | 0 | `https://www.iqiyizyapi.com/api.php/provide/vod` |
| 17 | 爱奇艺资源 | 90 | 1790ms | 3/3 | m3u8+jpg_ts_disguise | 0 | `https://iqiyizyapi.com/api.php/provide/vod` |
| 18 | 金鹰资源3 | 88 | 70ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://jyzyapi.com/provide/vod/from/jinyingm3u8/at/json` |
| 19 | 金鹰M3U8 | 88 | 74ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `http://jyzyapi.com/provide/vod/from/jinyingm3u8` |
| 20 | 金鹰资源 | 88 | 82ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://jyzyapi.com/api.php/provide/vod` |
| 21 | 红牛M3U8 | 88 | 95ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `http://hongniuzy2.com/api.php/provide/vod/from/hnm3u8` |
| 22 | 非凡二月红 | 88 | 102ms | 2/3 | m3u8+ts_0x47 | 0 | `http://ffzy5.tv/api.php/provide/vod` |
| 23 | 非凡资源 | 88 | 104ms | 2/3 | m3u8+ts_0x47 | 0 | `http://ffzy1.tv/api.php/provide/vod` |
| 24 | 非凡影视 | 88 | 108ms | 2/3 | m3u8+ts_0x47 | 0 | `https://cj.ffzyapi.com/api.php/provide/vod` |
| 25 | 红牛采集 | 88 | 112ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://www.hongniuzy2.com/api.php/provide/vod` |
| 26 | 非凡资源HTTPS | 88 | 125ms | 2/3 | m3u8+ts_0x47 | 0 | `https://ffzy5.tv/api.php/provide/vod` |
| 27 | 非凡采集 | 88 | 130ms | 2/3 | m3u8+ts_0x47 | 0 | `http://ffzy.tv/api.php/provide/vod` |
| 28 | 金鹰影视 | 88 | 135ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://jyzyapi.com/provide/vod` |
| 29 | ext | 88 | 138ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://www.hongniuzy2.com/api.php/provide/vod/from/hnm3u8` |
| 30 | 金鹰HTTP | 88 | 148ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `http://jinyingzy.com/provide/vod` |
| 31 | 无广非凡线 | 88 | 160ms | 2/3 | m3u8+ts_0x47 | 0 | `https://yonghu.ffzyapi8.com/api.php/provide/vod/from/ffm3u8/at/json` |
| 32 | 红牛资源站 | 88 | 200ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `http://hongniuzy2.com/api.php/provide/vod` |
| 33 | 红牛资源3 | 88 | 208ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://www.hongniuzy3.com/api.php/provide/vod` |
| 34 | 金鹰点播 | 88 | 216ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://jinyingzy.com/api.php/provide/vod` |
| 35 | 量子資源 | 83 | 574ms | 2/3 | m3u8+ts_0x47 | 0 | `http://cj.lziapi.com/api.php/provide/vod/from/lzm3u8` |
| 36 | 樱花资源 | 83 | 663ms | 2/3 | m3u8+ts_0x47 | 0 | `https://yhzy.cc/api.php/provide/vod` |
| 37 | 非凡API | 78 | 1274ms | 2/3 | m3u8+ts_0x47 | 0 | `https://api.ffzyapi.com/api.php/provide/vod` |
| 38 | 非凡资源 | 78 | 1304ms | 2/3 | m3u8+ts_0x47 | 0 | `http://cj.ffzyapi.com/api.php/provide/vod` |
| 39 | 大众资源 | 77 | 149ms | 1/3 | m3u8+aes_seg(16384B) | 0 | `https://cdn.dzzyapi.com/api.php/provide/vod` |
| 40 | 淘片资源mc10 | 77 | 227ms | 1/3 | m3u8+ts_0x47 | 0 | `https://taopianapi.com/cjapi/mc10/vod/json.html` |
| 41 | 淘片资源mc | 77 | 333ms | 1/3 | m3u8+ts_0x47 | 0 | `https://taopianapi.com/cjapi/mc/vod/json.html` |
| 42 | 电影天堂 | 75 | 301ms | 3/3 | play_HTTP403 | 0 | `http://caiji.dyttzyapi.com/api.php/provide/vod` |
| 43 | 天堂资源 | 75 | 391ms | 3/3 | play_HTTP403 | 0 | `https://api.dyttcj.com/api.php/provide/vod` |
| 44 | 艾旦影视 | 70 | 573ms | 3/3 | play_HTTP403 | 0 | `http://lovedan.net/api.php/provide/vod` |
| 45 | 艾旦影视 | 65 | 1552ms | 3/3 | play_HTTP403 | 0 | `https://lovedan.net/api.php/provide/vod` |
| 46 | U酷影视 | 63 | 117ms | 2/3 | play_HTTP403 | 0 | `https://api.ukuapi88.com/api.php/provide/vod` |
| 47 | U酷资源 | 63 | 147ms | 2/3 | play_HTTP403 | 0 | `https://api.ukuapi.com/api.php/provide/vod` |
| 48 | 无尽资源me | 63 | 154ms | 2/3 | play_HTTP403 | 0 | `https://api.wujinapi.me/api.php/provide/vod` |
| 49 | 无尽影视 | 63 | 204ms | 2/3 | play_HTTP403 | 0 | `https://api.wujinapi.com/api.php/provide/vod` |
| 50 | 无尽资源3 | 63 | 208ms | 2/3 | play_HTTP403 | 0 | `https://api.wujinapi.net/api.php/provide/vod` |
| 51 | wujinapi无尽 | 63 | 213ms | 2/3 | play_HTTP403 | 0 | `https://api.wujinapi.cc/api.php/provide/vod` |
| 52 | 百度采集 | 63 | 243ms | 2/3 | play_HTTP403 | 0 | `https://api.apibdzy.com/api.php/provide/vod` |
| 53 | 暴风采集 | 63 | 307ms | 2/3 | play_HTTP404 | 0 | `https://bfzyapi.com/api.php/provide/vod` |
| 54 | 暴风资源 | 63 | 400ms | 2/3 | play_HTTP404 | 0 | `https://bfzy2.tv/api.php/provide/vod` |
| 55 | 暴风影音 | 63 | 451ms | 2/3 | play_HTTP404 | 0 | `https://app.bfzyapi.com/api.php/provide/vod` |
| 56 | 猫眼资源top | 58 | 660ms | 2/3 | play_URLError | 0 | `https://api.maoyanapi.top/api.php/provide/vod` |
| 57 | 高清2K | 10 | 0ms | 0/3 | not_run | 1 | `https://api.1080zyku.com/inc/apijson.php` |
| 58 | 巨量资源 | 10 | 0ms | 0/3 | not_run | 1 | `https://api.juliang.live/api/provide/vod` |
| 59 | 优质资源 | 10 | 0ms | 0/3 | not_run | 1 | `https://api.yyzy-tv.vip/inc/apijson.php` |
| 60 | 优质资源 | 10 | 0ms | 0/3 | not_run | 1 | `https://api.yzzy-api.com/inc/apijson.php` |
| 61 | 猫眼资源com | 10 | 0ms | 0/3 | not_run | 1 | `https://maoyanzy.com/api.php/provide/vod` |

## 3. 未入选 / 失效候选源诊断明细（Top 80）

| 名称 | 状态 | 质量分 | L1 | L2搜索 | L3流校验 | 连续失败 | 接口地址 |
|---|---|---:|---|---|---|---|---|
| 光速资源 | 已撤回 | 63 | OK(129ms) | 2/3 | play_RemoteDisconnected | 9 | `https://api.guangsuapi.com/api.php/provide/vod` |
| 新浪资源 | 已撤回 | 63 | OK(270ms) | 2/3 | play_RemoteDisconnected | 9 | `https://api.xinlangapi.com/xinlangapi.php/provide/vod` |
| 火狐采集 | 已撤回 | 63 | OK(249ms) | 2/3 | play_RemoteDisconnected | 10 | `https://hhzyapi.com/api.php/provide/vod` |
| 豪华采集 | 已撤回 | 63 | OK(267ms) | 2/3 | play_RemoteDisconnected | 9 | `https://hhzyapi.com/api.php/provide/vod/from/hhm3u8/at/json` |
| 金鹰云播 | 已撤回 | 63 | OK(43ms) | 2/3 | not_m3u8(bad_ct:text/html) | 4 | `https://jyzyapi.com/provide/vod/from/jinyingyun/at/json` |
| 豪华资源 | 已撤回 | 58 | OK(604ms) | 2/3 | play_RemoteDisconnected | 9 | `https://haohuazy.com/api.php/provide/vod` |
| 虎牙资源站 | 已撤回 | 58 | OK(579ms) | 2/3 | play_RemoteDisconnected | 9 | `https://huyazy.net/api.php/provide/vod` |
| 速播采集 | 已撤回 | 58 | OK(727ms) | 2/3 | play_RemoteDisconnected | 9 | `https://subocj.com/api.php/provide/vod` |
| 速播资源站 | 已撤回 | 58 | OK(580ms) | 2/3 | play_RemoteDisconnected | 9 | `https://www.suboziyuan.net/api.php/provide/vod` |
| 牛牛资源 | 已撤回 | 40 | OK(284ms) | 0/3 | search_non_json | 9 | `https://api.niuniuzy.me/api.php/provide/vod` |
| 快车资源 | 已撤回 | 40 | OK(279ms) | 0/3 | search_non_json | 9 | `https://caiji.kuaichezy.org/api.php/provide/vod` |
| 索尼采集 | 已撤回 | 40 | OK(268ms) | 0/3 | search_non_json | 10 | `https://suoniapi.com/api.php/provide/vod` |
| 闪电资源 | 已撤回 | 40 | OK(268ms) | 0/3 | search_non_json | 9 | `https://xsd.sdzyapi.com/api.php/provide/vod` |
| 樱花动漫 | 已撤回 | 35 | OK(647ms) | 0/3 | search_HTTP403 | 9 | `https://m3u8.apiyhzy.com/api.php/provide/vod` |
| 小胡资源 | 已撤回 | 0 | FAIL | 0/3 | not_run | 10 | `http://c.xiaohu.icu/api.php/provide/vod` |
| www.feifei67.com | 已撤回 | 0 | FAIL | 0/3 | not_run | 7 | `http://www.feifei67.com/api.php/provide/vod` |
| 橘猫影视 | 已撤回 | 0 | FAIL | 0/3 | not_run | 9 | `http://www.zitv.cc/api.php/provide/vod` |
| 四九资源 | 已撤回 | 0 | FAIL | 0/3 | not_run | 10 | `https://49zy1.com/api.php/provide/vod` |
| 极速资源 | 已撤回 | 0 | FAIL | 0/3 | not_run | 10 | `https://api.jszyapi.com/api.php/provide/vod` |
| 天空资源 | 已撤回 | 0 | FAIL | 0/3 | not_run | 10 | `https://api.tiankongapi.com/api.php/provide/vod` |
| 豆瓣资源 | 已撤回 | 0 | FAIL | 0/3 | not_run | 9 | `https://caiji.dbzy5.com/api.php/provide/vod` |
| 奇虎采集 | 已撤回 | 0 | FAIL | 0/3 | not_run | 10 | `https://caiji.qhzyapi.com/api.php/provide/vod` |
| 卧龙cc | 已撤回 | 0 | FAIL | 0/3 | not_run | 9 | `https://collect.wolongzy.cc/api.php/provide/vod` |
| 可可采集 | 已撤回 | 0 | FAIL | 0/3 | not_run | 10 | `https://kekezy1.com/api.php/provide/vod` |
| 卧龙资源 | 已撤回 | 0 | FAIL | 0/3 | not_run | 10 | `https://wolongzyw.com/api.php/provide/vod` |
| 无尽资源com | 已撤回 | 0 | FAIL | 0/3 | not_run | 9 | `https://wujinzy.com/api.php/provide/vod` |
| 飞速采集 | 已撤回 | 0 | FAIL | 0/3 | not_run | 10 | `https://www.feisuzyapi.com/api.php/provide/vod` |
