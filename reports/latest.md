# LibreTV 点播源猎手（仿 lx-hunter v2.1）检测报告

- **生成时间 (UTC)**：`2026-12-31T02:55:50.657404+00:00`
- **候选池总数**：`381`（L1 目录通过 `95` / L2 真实搜索通过 `70` / L3 播放流通过 `35`）
- **本次输出有效订阅源**：`60` 个（按质量分降序，上限 100）
- **搜索测试词**：`我的有罪之人、向往的冒险、凡人`
- **上游发现统计**：Feeds 成功 `32/32`（提取 `1191` 条，哈希去重跳过 `0`）；GitHub 仓库扫描 `12` 个（状态 `ok`，抓取文件 `65` 个，提取 `425` 条）

## 1. 状态变动摘要（连续 3 轮失败宽限机制）

- **新增入库**：`1` 个（金鹰云播）
- **宽限保留（单次抖动未满 3 轮）**：`10` 个（火狐采集(streak=2)、金鹰M3U8(streak=1)、虎牙资源站(streak=2)、艾旦影视(streak=2)、金鹰资源(streak=1)、金鹰资源3(streak=1)、艾旦影视(streak=2)、虎牙采集(streak=2)、虎牙资源(streak=2)、虎牙资源(streak=2)）
- **连续失败满 3 轮自动撤回**：`4` 个（无尽影视、无尽资源me、wujinapi无尽、无尽资源3）

## 2. 当前订阅有效源列表（按质量分排序）

| 排名 | 名称 | 质量分 | L1延迟 | L2搜索命中 | L3流校验 | 连续失败 | 接口地址 |
|---:|---|---:|---:|---:|---|---:|---|
| 1 | iKun资源 | 100 | 127ms | 3/3 | m3u8+ts_0x47 | 0 | `https://ikunzyapi.com/api.php/provide/vod` |
| 2 | IK | 100 | 150ms | 3/3 | m3u8+ts_0x47 | 0 | `https://ikunzyapi.com/api.php/provide/vod/from/ikm3u8` |
| 3 | 魔都资源 | 100 | 177ms | 3/3 | m3u8+ts_0x47 | 0 | `https://www.mdzyapi.com/api.php/provide/vod` |
| 4 | 爱坤影视 | 100 | 237ms | 3/3 | m3u8+ts_0x47 | 0 | `https://ikunzyapi.com/api.php/provide/vod/from/ikm3u8/at/json` |
| 5 | 360资源站 | 100 | 289ms | 3/3 | m3u8+aes_seg(16384B) | 0 | `https://360zyzz.com/api.php/provide/vod` |
| 6 | 魔都动漫 | 100 | 306ms | 3/3 | m3u8+ts_0x47 | 0 | `https://caiji.moduapi.cc/api.php/provide/vod` |
| 7 | 如意资源 | 95 | 666ms | 3/3 | m3u8+ts_0x47 | 0 | `http://cj.rycjapi.com/api.php/provide/vod` |
| 8 | 魔都影视 | 95 | 826ms | 3/3 | m3u8+ts_0x47 | 0 | `https://www.moduzy.com/api.php/provide/vod` |
| 9 | 360采集 | 95 | 842ms | 3/3 | m3u8+aes_seg(16384B) | 0 | `https://360zy.com/api.php/provide/vod` |
| 10 | 爱奇艺资源 | 95 | 1105ms | 3/3 | m3u8+jpg_ts_disguise | 0 | `https://iqiyizyapi.com/api.php/provide/vod` |
| 11 | iqiyi资源 | 95 | 1112ms | 3/3 | m3u8+jpg_ts_disguise | 0 | `https://www.iqiyizyapi.com/api.php/provide/vod` |
| 12 | 金鹰影视 | 88 | 96ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://jyzyapi.com/provide/vod` |
| 13 | 暴风采集 | 88 | 107ms | 2/3 | m3u8+ts_0x47 | 0 | `https://bfzyapi.com/api.php/provide/vod` |
| 14 | 非凡资源 | 88 | 132ms | 2/3 | m3u8+ts_0x47 | 0 | `http://ffzy1.tv/api.php/provide/vod` |
| 15 | 非凡采集 | 88 | 147ms | 2/3 | m3u8+ts_0x47 | 0 | `http://ffzy.tv/api.php/provide/vod` |
| 16 | ext | 88 | 156ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://www.hongniuzy2.com/api.php/provide/vod/from/hnm3u8` |
| 17 | 红牛采集 | 88 | 166ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://www.hongniuzy2.com/api.php/provide/vod` |
| 18 | 金鹰HTTP | 88 | 167ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `http://jinyingzy.com/provide/vod` |
| 19 | 非凡二月红 | 88 | 173ms | 2/3 | m3u8+ts_0x47 | 0 | `http://ffzy5.tv/api.php/provide/vod` |
| 20 | 红牛M3U8 | 88 | 174ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `http://hongniuzy2.com/api.php/provide/vod/from/hnm3u8` |
| 21 | 无广非凡线 | 88 | 182ms | 2/3 | m3u8+ts_0x47 | 0 | `https://yonghu.ffzyapi8.com/api.php/provide/vod/from/ffm3u8/at/json` |
| 22 | 金鹰点播 | 88 | 189ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://jinyingzy.com/api.php/provide/vod` |
| 23 | 红牛资源3 | 88 | 240ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://www.hongniuzy3.com/api.php/provide/vod` |
| 24 | 暴风资源 | 88 | 242ms | 2/3 | m3u8+ts_0x47 | 0 | `https://bfzy2.tv/api.php/provide/vod` |
| 25 | 红牛资源站 | 88 | 255ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `http://hongniuzy2.com/api.php/provide/vod` |
| 26 | 非凡影视 | 88 | 294ms | 2/3 | m3u8+ts_0x47 | 0 | `https://cj.ffzyapi.com/api.php/provide/vod` |
| 27 | 暴风影音 | 88 | 418ms | 2/3 | m3u8+ts_0x47 | 0 | `https://app.bfzyapi.com/api.php/provide/vod` |
| 28 | 樱花资源 | 88 | 458ms | 2/3 | m3u8+ts_0x47 | 0 | `https://yhzy.cc/api.php/provide/vod` |
| 29 | 如意资源 | 85 | 2613ms | 3/3 | m3u8+ts_0x47 | 0 | `https://cj.rycjapi.com/api.php/provide/vod` |
| 30 | 非凡资源HTTPS | 83 | 777ms | 2/3 | m3u8+ts_0x47 | 0 | `https://ffzy5.tv/api.php/provide/vod` |
| 31 | 非凡资源 | 83 | 863ms | 2/3 | m3u8+ts_0x47 | 0 | `http://cj.ffzyapi.com/api.php/provide/vod` |
| 32 | 非凡API | 83 | 898ms | 2/3 | m3u8+ts_0x47 | 0 | `https://api.ffzyapi.com/api.php/provide/vod` |
| 33 | 大众资源 | 77 | 148ms | 1/3 | m3u8+aes_seg(16384B) | 0 | `https://cdn.dzzyapi.com/api.php/provide/vod` |
| 34 | 淘片资源mc10 | 77 | 396ms | 1/3 | m3u8+ts_0x47 | 0 | `https://taopianapi.com/cjapi/mc10/vod/json.html` |
| 35 | 淘片资源mc | 77 | 443ms | 1/3 | m3u8+ts_0x47 | 0 | `https://taopianapi.com/cjapi/mc/vod/json.html` |
| 36 | 电影天堂 | 75 | 201ms | 3/3 | play_HTTP403 | 0 | `http://caiji.dyttzyapi.com/api.php/provide/vod` |
| 37 | 天堂资源 | 75 | 275ms | 3/3 | play_HTTP403 | 0 | `https://api.dyttcj.com/api.php/provide/vod` |
| 38 | 优质资源 | 75 | 375ms | 3/3 | play_HTTP403 | 0 | `https://api.yyzy-tv.vip/inc/apijson.php` |
| 39 | 量子资源 | 75 | 431ms | 3/3 | play_HTTP404 | 0 | `https://lzizy1.com/api.php/provide/vod` |
| 40 | 量子資源 | 70 | 521ms | 3/3 | play_HTTP404 | 0 | `http://cj.lziapi.com/api.php/provide/vod/from/lzm3u8` |
| 41 | 优质资源 | 70 | 650ms | 3/3 | play_HTTP403 | 0 | `https://api.yzzy-api.com/inc/apijson.php` |
| 42 | 高清2K | 70 | 675ms | 3/3 | play_HTTP403 | 0 | `https://api.1080zyku.com/inc/apijson.php` |
| 43 | 量子资源 | 70 | 696ms | 3/3 | play_HTTP404 | 0 | `https://cj.lzcaiji.com/api.php/provide/vod` |
| 44 | 量子资源 | 70 | 705ms | 3/3 | play_HTTP404 | 0 | `http://cj.lziapi.com/api.php/provide/vod` |
| 45 | 量子直连 | 70 | 922ms | 3/3 | play_HTTP404 | 0 | `https://cj.lziapi.com/api.php/provide/vod` |
| 46 | 巨量资源 | 70 | 1181ms | 3/3 | play_HTTP403 | 0 | `https://api.juliang.live/api/provide/vod` |
| 47 | 金鹰云播 | 63 | 76ms | 2/3 | play_URLError | 0 | `https://jyzyapi.com/provide/vod/from/jinyingyun/at/json` |
| 48 | U酷影视 | 63 | 154ms | 2/3 | play_HTTP403 | 0 | `https://api.ukuapi88.com/api.php/provide/vod` |
| 49 | U酷资源 | 63 | 179ms | 2/3 | play_HTTP403 | 0 | `https://api.ukuapi.com/api.php/provide/vod` |
| 50 | 百度采集 | 63 | 231ms | 2/3 | play_HTTP403 | 0 | `https://api.apibdzy.com/api.php/provide/vod` |
| 51 | 虎牙资源 | 63 | 38ms | 2/3 | play_RemoteDisconnected | 2 | `https://www.huyaapi.com/api.php/provide/vod` |
| 52 | 火狐采集 | 63 | 122ms | 2/3 | play_RemoteDisconnected | 2 | `https://hhzyapi.com/api.php/provide/vod` |
| 53 | 虎牙采集 | 63 | 125ms | 2/3 | play_RemoteDisconnected | 2 | `https://www.huyaapi.com/api.php/provide/vod/from/hym3u8` |
| 54 | 虎牙资源站 | 63 | 226ms | 2/3 | play_RemoteDisconnected | 2 | `https://huyazy.net/api.php/provide/vod` |
| 55 | 虎牙资源 | 63 | 473ms | 2/3 | play_RemoteDisconnected | 2 | `https://www.huyaapi.com/api.php/provide/vod/at/json` |
| 56 | 金鹰M3U8 | 10 | 0ms | 0/3 | not_run | 1 | `http://jyzyapi.com/provide/vod/from/jinyingm3u8` |
| 57 | 艾旦影视 | 10 | 0ms | 0/3 | not_run | 2 | `http://lovedan.net/api.php/provide/vod` |
| 58 | 金鹰资源 | 10 | 0ms | 0/3 | not_run | 1 | `https://jyzyapi.com/api.php/provide/vod` |
| 59 | 金鹰资源3 | 10 | 0ms | 0/3 | not_run | 1 | `https://jyzyapi.com/provide/vod/from/jinyingm3u8/at/json` |
| 60 | 艾旦影视 | 10 | 0ms | 0/3 | not_run | 2 | `https://lovedan.net/api.php/provide/vod` |

## 3. 未入选 / 失效候选源诊断明细（Top 80）

| 名称 | 状态 | 质量分 | L1 | L2搜索 | L3流校验 | 连续失败 | 接口地址 |
|---|---|---:|---|---|---|---|---|
| 光速资源 | 未达标 | 63 | OK(64ms) | 2/3 | play_RemoteDisconnected | 2 | `http://api.guangsuapi.com/api.php/provide/vod/from/gsm3u8` |
| TV-新浪资源 | 未达标 | 63 | OK(208ms) | 2/3 | play_RemoteDisconnected | 2 | `http://api.xinlangapi.com/xinlangapi.php/provide/vod` |
| 光速资源 | 已撤回 | 63 | OK(84ms) | 2/3 | play_RemoteDisconnected | 9 | `https://api.guangsuapi.com/api.php/provide/vod` |
| ext | 未达标 | 63 | OK(32ms) | 2/3 | play_RemoteDisconnected | 2 | `https://api.guangsuapi.com/api.php/provide/vod/from/gsm3u8` |
| 新浪资源 | 已撤回 | 63 | OK(291ms) | 2/3 | play_RemoteDisconnected | 9 | `https://api.xinlangapi.com/xinlangapi.php/provide/vod` |
| 豪华资源 | 已撤回 | 63 | OK(248ms) | 2/3 | play_RemoteDisconnected | 9 | `https://haohuazy.com/api.php/provide/vod` |
| ext | 未达标 | 63 | OK(191ms) | 2/3 | play_RemoteDisconnected | 2 | `https://hhzyapi.com/api.php/provide/vod/from/hhm3u8` |
| 极速采集 | 已撤回 | 63 | OK(154ms) | 2/3 | play_RemoteDisconnected | 7 | `https://jszyapi.com/api.php/provide/vod` |
| ext | 已撤回 | 63 | OK(342ms) | 2/3 | play_RemoteDisconnected | 7 | `https://jszyapi.com/api.php/provide/vod/from/jsm3u8` |
| 速播资源 | 未达标 | 63 | OK(435ms) | 2/3 | play_RemoteDisconnected | 2 | `https://subocaiji.com/api.php/provide/vod` |
| 速播采集 | 已撤回 | 63 | OK(86ms) | 2/3 | play_RemoteDisconnected | 9 | `https://subocj.com/api.php/provide/vod` |
| ext | 未达标 | 58 | OK(711ms) | 2/3 | play_RemoteDisconnected | 2 | `https://api.xinlangapi.com/xinlangapi.php/provide/vod/from/xlm3u8` |
| 豪华采集 | 已撤回 | 58 | OK(501ms) | 2/3 | play_RemoteDisconnected | 9 | `https://hhzyapi.com/api.php/provide/vod/from/hhm3u8/at/json` |
| ext | 未达标 | 58 | OK(642ms) | 2/3 | play_RemoteDisconnected | 2 | `https://subocaiji.com/api.php/provide/vod/from/subm3u8` |
| 速播资源站 | 已撤回 | 58 | OK(575ms) | 2/3 | play_RemoteDisconnected | 9 | `https://www.suboziyuan.net/api.php/provide/vod` |
| 建安资源站 | 已撤回 | 40 | OK(326ms) | 0/3 | fake_unfiltered_search | 7 | `http://154.219.117.232:9981/jacloudapi.php/provide/vod` |
| sdzyapi.com | 已撤回 | 40 | OK(140ms) | 0/3 | search_non_json | 7 | `http://sdzyapi.com/api.php/provide/vod` |
| 最大资源站 | 已撤回 | 40 | OK(113ms) | 0/3 | fake_unfiltered_search | 3 | `http://zuidazy.me/api.php/provide/vod` |
| 牛牛资源 | 已撤回 | 40 | OK(288ms) | 0/3 | search_non_json | 32 | `https://api.niuniuzy.me/api.php/provide/vod` |
| 无水印资源网采集接口 | 已撤回 | 40 | OK(267ms) | 0/3 | search_non_json | 7 | `https://api.wsyzy.net/api.php/provide/vod` |
| wujinapi无尽 | 已撤回 | 40 | OK(96ms) | 0/3 | fake_unfiltered_search | 3 | `https://api.wujinapi.cc/api.php/provide/vod` |
| 无尽影视 | 已撤回 | 40 | OK(91ms) | 0/3 | fake_unfiltered_search | 3 | `https://api.wujinapi.com/api.php/provide/vod` |
| 无尽资源me | 已撤回 | 40 | OK(96ms) | 0/3 | fake_unfiltered_search | 3 | `https://api.wujinapi.me/api.php/provide/vod` |
| 无尽资源3 | 已撤回 | 40 | OK(216ms) | 0/3 | fake_unfiltered_search | 3 | `https://api.wujinapi.net/api.php/provide/vod` |
| 最大资源 | 已撤回 | 40 | OK(168ms) | 0/3 | fake_unfiltered_search | 3 | `https://api.zuidapi.com/api.php/provide/vod` |
| 快车资源 | 已撤回 | 40 | OK(282ms) | 0/3 | search_non_json | 32 | `https://caiji.kuaichezy.org/api.php/provide/vod` |
| 鸭鸭资源 | 已撤回 | 40 | OK(304ms) | 0/3 | search_non_json | 7 | `https://cj.yayazy.net/api.php/provide/vod` |
| 樱花动漫 | 已撤回 | 40 | OK(451ms) | 0/3 | search_HTTP403 | 32 | `https://m3u8.apiyhzy.com/api.php/provide/vod` |
| 闪电资源 | 已撤回 | 40 | OK(175ms) | 0/3 | search_non_json | 7 | `https://sdzyapi.com/api.php/provide/vod` |
| 索尼采集 | 已撤回 | 40 | OK(134ms) | 0/3 | search_non_json | 33 | `https://suoniapi.com/api.php/provide/vod` |
| 索尼资源 | 已撤回 | 40 | OK(342ms) | 0/3 | search_non_json | 7 | `https://suoniapi.com/api.php/provide/vod/from/snm3u8` |
| 索尼采集站 | 已撤回 | 40 | OK(268ms) | 0/3 | search_non_json | 7 | `https://suonizy.net/api.php/provide/vod` |
| 天涯影视 | 已撤回 | 40 | OK(166ms) | 0/3 | search_non_json | 7 | `https://tyyszy.com/api.php/provide/vod` |
| 天涯影视 | 已撤回 | 40 | OK(225ms) | 0/3 | search_non_json | 7 | `https://tyyszyapi.com/api.php/provide/vod` |
| 闪电资源 | 已撤回 | 40 | OK(231ms) | 0/3 | search_non_json | 32 | `https://xsd.sdzyapi.com/api.php/provide/vod` |
| 最大点播 | 已撤回 | 40 | OK(159ms) | 0/3 | fake_unfiltered_search | 3 | `https://zuidazy.me/api.php/provide/vod` |
| 1080资源库 | 已撤回 | 35 | OK(600ms) | 0/3 | fake_unfiltered_search | 7 | `https://api.1080zyku.com/inc/api_mac10.php` |
| 茅台资源 | 已撤回 | 35 | OK(1149ms) | 0/3 | code=1002 | 7 | `https://caiji.maotaizy.cc/api.php/provide/vod` |
| 茅台资源站 | 已撤回 | 35 | OK(1102ms) | 0/3 | code=1002 | 7 | `https://mtzy5.com/api.php/provide/vod` |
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
| 小胡资源 | 已撤回 | 0 | FAIL | 0/3 | not_run | 33 | `http://c.xiaohu.icu/api.php/provide/vod` |
| 小胡资源 | 已撤回 | 0 | FAIL | 0/3 | not_run | 7 | `http://c.小胡.icu/api.php/provide/vod` |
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
