# LibreTV 点播源猎手（仿 lx-hunter v2.1）检测报告

- **生成时间 (UTC)**：`2026-12-26T02:31:31.372980+00:00`
- **候选池总数**：`378`（L1 目录通过 `99` / L2 真实搜索通过 `73` / L3 播放流通过 `36`）
- **本次输出有效订阅源**：`54` 个（按质量分降序，上限 100）
- **搜索测试词**：`我的有罪之人、向往的冒险、凡人`
- **上游发现统计**：Feeds 成功 `32/32`（提取 `1213` 条，哈希去重跳过 `0`）；GitHub 仓库扫描 `12` 个（状态 `ok`，抓取文件 `65` 个，提取 `427` 条）

## 1. 状态变动摘要（连续 3 轮失败宽限机制）

- **新增入库**：`3` 个（爱坤影视、iKun资源、IK）
- **宽限保留（单次抖动未满 3 轮）**：`2` 个（非凡采集(streak=1)、非凡资源(streak=1)）
- **连续失败满 3 轮自动撤回**：`0` 个（无）

## 2. 当前订阅有效源列表（按质量分排序）

| 排名 | 名称 | 质量分 | L1延迟 | L2搜索命中 | L3流校验 | 连续失败 | 接口地址 |
|---:|---|---:|---:|---:|---|---:|---|
| 1 | IK | 100 | 138ms | 3/3 | m3u8+ts_0x47 | 0 | `https://ikunzyapi.com/api.php/provide/vod/from/ikm3u8` |
| 2 | iKun资源 | 100 | 226ms | 3/3 | m3u8+ts_0x47 | 0 | `https://ikunzyapi.com/api.php/provide/vod` |
| 3 | 爱坤影视 | 100 | 232ms | 3/3 | m3u8+ts_0x47 | 0 | `https://ikunzyapi.com/api.php/provide/vod/from/ikm3u8/at/json` |
| 4 | 360资源站 | 100 | 267ms | 3/3 | m3u8+aes_seg(16384B) | 0 | `https://360zyzz.com/api.php/provide/vod` |
| 5 | 魔都动漫 | 100 | 324ms | 3/3 | m3u8+ts_0x47 | 0 | `https://caiji.moduapi.cc/api.php/provide/vod` |
| 6 | 魔都资源 | 95 | 581ms | 3/3 | m3u8+ts_0x47 | 0 | `https://www.mdzyapi.com/api.php/provide/vod` |
| 7 | 艾旦影视 | 95 | 597ms | 3/3 | m3u8+ts_0x47 | 0 | `http://lovedan.net/api.php/provide/vod` |
| 8 | 如意资源 | 95 | 809ms | 3/3 | m3u8+ts_0x47 | 0 | `http://cj.rycjapi.com/api.php/provide/vod` |
| 9 | 艾旦影视 | 95 | 895ms | 3/3 | m3u8+ts_0x47 | 0 | `https://lovedan.net/api.php/provide/vod` |
| 10 | 如意资源 | 90 | 1530ms | 3/3 | m3u8+ts_0x47 | 0 | `https://cj.rycjapi.com/api.php/provide/vod` |
| 11 | 金鹰M3U8 | 88 | 85ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `http://jyzyapi.com/provide/vod/from/jinyingm3u8` |
| 12 | 金鹰资源 | 88 | 102ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://jyzyapi.com/api.php/provide/vod` |
| 13 | 金鹰资源3 | 88 | 106ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://jyzyapi.com/provide/vod/from/jinyingm3u8/at/json` |
| 14 | 金鹰影视 | 88 | 134ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://jyzyapi.com/provide/vod` |
| 15 | ext | 88 | 178ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://www.hongniuzy2.com/api.php/provide/vod/from/hnm3u8` |
| 16 | 红牛采集 | 88 | 233ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://www.hongniuzy2.com/api.php/provide/vod` |
| 17 | 无广非凡线 | 88 | 248ms | 2/3 | m3u8+ts_0x47 | 0 | `https://yonghu.ffzyapi8.com/api.php/provide/vod/from/ffm3u8/at/json` |
| 18 | 红牛资源站 | 88 | 268ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `http://hongniuzy2.com/api.php/provide/vod` |
| 19 | 百度采集 | 88 | 272ms | 2/3 | m3u8+jpg_ts_disguise | 0 | `https://api.apibdzy.com/api.php/provide/vod` |
| 20 | 红牛M3U8 | 88 | 285ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `http://hongniuzy2.com/api.php/provide/vod/from/hnm3u8` |
| 21 | 红牛资源3 | 88 | 286ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://www.hongniuzy3.com/api.php/provide/vod` |
| 22 | 樱花资源 | 88 | 308ms | 2/3 | m3u8+ts_0x47 | 0 | `https://yhzy.cc/api.php/provide/vod` |
| 23 | 非凡影视 | 88 | 401ms | 2/3 | m3u8+ts_0x47 | 0 | `https://cj.ffzyapi.com/api.php/provide/vod` |
| 24 | 金鹰点播 | 88 | 466ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://jinyingzy.com/api.php/provide/vod` |
| 25 | 金鹰HTTP | 83 | 632ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `http://jinyingzy.com/provide/vod` |
| 26 | 非凡二月红 | 83 | 637ms | 2/3 | m3u8+ts_0x47 | 0 | `http://ffzy5.tv/api.php/provide/vod` |
| 27 | 非凡资源HTTPS | 83 | 813ms | 2/3 | m3u8+ts_0x47 | 0 | `https://ffzy5.tv/api.php/provide/vod` |
| 28 | 非凡资源 | 83 | 1049ms | 2/3 | m3u8+ts_0x47 | 0 | `http://cj.ffzyapi.com/api.php/provide/vod` |
| 29 | 非凡API | 83 | 1121ms | 2/3 | m3u8+ts_0x47 | 0 | `https://api.ffzyapi.com/api.php/provide/vod` |
| 30 | 大众资源 | 77 | 172ms | 1/3 | m3u8+aes_seg(16384B) | 0 | `https://cdn.dzzyapi.com/api.php/provide/vod` |
| 31 | 淘片资源mc10 | 77 | 412ms | 1/3 | m3u8+ts_0x47 | 0 | `https://taopianapi.com/cjapi/mc10/vod/json.html` |
| 32 | 天堂资源 | 75 | 365ms | 3/3 | play_HTTP403 | 0 | `https://api.dyttcj.com/api.php/provide/vod` |
| 33 | 电影天堂 | 75 | 417ms | 3/3 | play_HTTP403 | 0 | `http://caiji.dyttzyapi.com/api.php/provide/vod` |
| 34 | 优质资源 | 75 | 468ms | 3/3 | play_HTTP403 | 0 | `https://api.yzzy-api.com/inc/apijson.php` |
| 35 | iqiyi资源 | 73 | 4685ms | 2/3 | m3u8+jpg_ts_disguise | 0 | `https://www.iqiyizyapi.com/api.php/provide/vod` |
| 36 | 魔都影视 | 73 | 6580ms | 2/3 | m3u8+ts_0x47 | 0 | `https://www.moduzy.com/api.php/provide/vod` |
| 37 | 爱奇艺资源 | 73 | 9433ms | 2/3 | m3u8+jpg_ts_disguise | 0 | `https://iqiyizyapi.com/api.php/provide/vod` |
| 38 | 淘片资源mc | 72 | 623ms | 1/3 | m3u8+ts_0x47 | 0 | `https://taopianapi.com/cjapi/mc/vod/json.html` |
| 39 | 量子资源 | 70 | 558ms | 3/3 | play_HTTP404 | 0 | `https://lzizy1.com/api.php/provide/vod` |
| 40 | 高清2K | 70 | 608ms | 3/3 | play_HTTP403 | 0 | `https://api.1080zyku.com/inc/apijson.php` |
| 41 | 量子資源 | 70 | 701ms | 3/3 | play_HTTP404 | 0 | `http://cj.lziapi.com/api.php/provide/vod/from/lzm3u8` |
| 42 | 量子资源 | 70 | 850ms | 3/3 | play_HTTP404 | 0 | `http://cj.lziapi.com/api.php/provide/vod` |
| 43 | 优质资源 | 70 | 1051ms | 3/3 | play_HTTP403 | 0 | `https://api.yyzy-tv.vip/inc/apijson.php` |
| 44 | 量子直连 | 70 | 1099ms | 3/3 | play_HTTP404 | 0 | `https://cj.lziapi.com/api.php/provide/vod` |
| 45 | 巨量资源 | 65 | 1461ms | 3/3 | play_HTTP403 | 0 | `https://api.juliang.live/api/provide/vod` |
| 46 | U酷资源 | 63 | 348ms | 2/3 | play_HTTP403 | 0 | `https://api.ukuapi.com/api.php/provide/vod` |
| 47 | U酷影视 | 63 | 366ms | 2/3 | play_HTTP403 | 0 | `https://api.ukuapi88.com/api.php/provide/vod` |
| 48 | 360采集 | 62 | 5873ms | 1/3 | m3u8+aes_seg(16384B) | 0 | `https://360zy.com/api.php/provide/vod` |
| 49 | 量子资源 | 60 | 7353ms | 3/3 | play_HTTP404 | 0 | `https://cj.lzcaiji.com/api.php/provide/vod` |
| 50 | 暴风采集 | 58 | 610ms | 2/3 | play_HTTP404 | 0 | `https://bfzyapi.com/api.php/provide/vod` |
| 51 | 暴风资源 | 58 | 685ms | 2/3 | play_HTTP404 | 0 | `https://bfzy2.tv/api.php/provide/vod` |
| 52 | 暴风影音 | 58 | 716ms | 2/3 | play_HTTP404 | 0 | `https://app.bfzyapi.com/api.php/provide/vod` |
| 53 | 非凡采集 | 10 | 0ms | 0/3 | not_run | 1 | `http://ffzy.tv/api.php/provide/vod` |
| 54 | 非凡资源 | 10 | 0ms | 0/3 | not_run | 1 | `http://ffzy1.tv/api.php/provide/vod` |

## 3. 未入选 / 失效候选源诊断明细（Top 80）

| 名称 | 状态 | 质量分 | L1 | L2搜索 | L3流校验 | 连续失败 | 接口地址 |
|---|---|---:|---|---|---|---|---|
| 光速资源 | 已撤回 | 63 | OK(130ms) | 2/3 | play_RemoteDisconnected | 4 | `http://api.guangsuapi.com/api.php/provide/vod/from/gsm3u8` |
| TV-新浪资源 | 已撤回 | 63 | OK(166ms) | 2/3 | play_RemoteDisconnected | 4 | `http://api.xinlangapi.com/xinlangapi.php/provide/vod` |
| 光速资源 | 已撤回 | 63 | OK(139ms) | 2/3 | play_RemoteDisconnected | 4 | `https://api.guangsuapi.com/api.php/provide/vod` |
| ext | 已撤回 | 63 | OK(47ms) | 2/3 | play_RemoteDisconnected | 4 | `https://api.guangsuapi.com/api.php/provide/vod/from/gsm3u8` |
| 新浪资源 | 已撤回 | 63 | OK(268ms) | 2/3 | play_RemoteDisconnected | 4 | `https://api.xinlangapi.com/xinlangapi.php/provide/vod` |
| ext | 已撤回 | 63 | OK(267ms) | 2/3 | play_RemoteDisconnected | 4 | `https://hhzyapi.com/api.php/provide/vod/from/hhm3u8` |
| 豪华采集 | 已撤回 | 63 | OK(272ms) | 2/3 | play_RemoteDisconnected | 4 | `https://hhzyapi.com/api.php/provide/vod/from/hhm3u8/at/json` |
| 虎牙资源站 | 已撤回 | 63 | OK(236ms) | 2/3 | play_RemoteDisconnected | 4 | `https://huyazy.net/api.php/provide/vod` |
| 极速采集 | 未达标 | 63 | OK(123ms) | 2/3 | play_RemoteDisconnected | 2 | `https://jszyapi.com/api.php/provide/vod` |
| ext | 未达标 | 63 | OK(301ms) | 2/3 | play_RemoteDisconnected | 2 | `https://jszyapi.com/api.php/provide/vod/from/jsm3u8` |
| 金鹰云播 | 已撤回 | 63 | OK(122ms) | 2/3 | not_m3u8(bad_ct:text/html) | 17 | `https://jyzyapi.com/provide/vod/from/jinyingyun/at/json` |
| 虎牙资源 | 已撤回 | 63 | OK(98ms) | 2/3 | play_RemoteDisconnected | 4 | `https://www.huyaapi.com/api.php/provide/vod` |
| 虎牙资源 | 已撤回 | 63 | OK(383ms) | 2/3 | play_RemoteDisconnected | 4 | `https://www.huyaapi.com/api.php/provide/vod/at/json` |
| 虎牙采集 | 已撤回 | 63 | OK(129ms) | 2/3 | play_RemoteDisconnected | 4 | `https://www.huyaapi.com/api.php/provide/vod/from/hym3u8` |
| ext | 已撤回 | 58 | OK(591ms) | 2/3 | play_RemoteDisconnected | 4 | `https://api.xinlangapi.com/xinlangapi.php/provide/vod/from/xlm3u8` |
| 豪华资源 | 已撤回 | 58 | OK(775ms) | 2/3 | play_RemoteDisconnected | 4 | `https://haohuazy.com/api.php/provide/vod` |
| 火狐采集 | 已撤回 | 58 | OK(744ms) | 2/3 | play_RemoteDisconnected | 4 | `https://hhzyapi.com/api.php/provide/vod` |
| 速播资源 | 已撤回 | 58 | OK(712ms) | 2/3 | play_RemoteDisconnected | 4 | `https://subocaiji.com/api.php/provide/vod` |
| ext | 已撤回 | 58 | OK(706ms) | 2/3 | play_RemoteDisconnected | 4 | `https://subocaiji.com/api.php/provide/vod/from/subm3u8` |
| 速播采集 | 已撤回 | 58 | OK(954ms) | 2/3 | play_RemoteDisconnected | 4 | `https://subocj.com/api.php/provide/vod` |
| 速播资源站 | 已撤回 | 58 | OK(733ms) | 2/3 | play_RemoteDisconnected | 4 | `https://www.suboziyuan.net/api.php/provide/vod` |
| 建安资源站 | 未达标 | 40 | OK(440ms) | 0/3 | fake_unfiltered_search | 2 | `http://154.219.117.232:9981/jacloudapi.php/provide/vod` |
| sdzyapi.com | 未达标 | 40 | OK(193ms) | 0/3 | search_non_json | 2 | `http://sdzyapi.com/api.php/provide/vod` |
| 最大资源站 | 已撤回 | 40 | OK(207ms) | 0/3 | fake_unfiltered_search | 5 | `http://zuidazy.me/api.php/provide/vod` |
| 1080资源库 | 未达标 | 40 | OK(351ms) | 0/3 | fake_unfiltered_search | 2 | `https://api.1080zyku.com/inc/api_mac10.php` |
| 牛牛资源 | 已撤回 | 40 | OK(258ms) | 0/3 | search_non_json | 27 | `https://api.niuniuzy.me/api.php/provide/vod` |
| OK资源 | 未达标 | 40 | OK(215ms) | 0/3 | search_non_json | 2 | `https://api.okzyw.net/api.php/provide/vod` |
| 无水印资源网采集接口 | 未达标 | 40 | OK(248ms) | 0/3 | search_non_json | 2 | `https://api.wsyzy.net/api.php/provide/vod` |
| wujinapi无尽 | 已撤回 | 40 | OK(272ms) | 0/3 | fake_unfiltered_search | 5 | `https://api.wujinapi.cc/api.php/provide/vod` |
| 无尽影视 | 已撤回 | 40 | OK(263ms) | 0/3 | fake_unfiltered_search | 5 | `https://api.wujinapi.com/api.php/provide/vod` |
| 无尽资源me | 已撤回 | 40 | OK(187ms) | 0/3 | fake_unfiltered_search | 5 | `https://api.wujinapi.me/api.php/provide/vod` |
| 无尽资源3 | 已撤回 | 40 | OK(423ms) | 0/3 | fake_unfiltered_search | 5 | `https://api.wujinapi.net/api.php/provide/vod` |
| 最大资源 | 已撤回 | 40 | OK(71ms) | 0/3 | fake_unfiltered_search | 5 | `https://api.zuidapi.com/api.php/provide/vod` |
| 快车资源 | 已撤回 | 40 | OK(265ms) | 0/3 | search_non_json | 27 | `https://caiji.kuaichezy.org/api.php/provide/vod` |
| 鸭鸭资源 | 未达标 | 40 | OK(236ms) | 0/3 | search_non_json | 2 | `https://cj.yayazy.net/api.php/provide/vod` |
| 樱花动漫 | 已撤回 | 40 | OK(340ms) | 0/3 | search_HTTP403 | 27 | `https://m3u8.apiyhzy.com/api.php/provide/vod` |
| 闪电资源 | 未达标 | 40 | OK(202ms) | 0/3 | search_non_json | 2 | `https://sdzyapi.com/api.php/provide/vod` |
| 索尼采集 | 已撤回 | 40 | OK(271ms) | 0/3 | search_non_json | 28 | `https://suoniapi.com/api.php/provide/vod` |
| 索尼资源 | 未达标 | 40 | OK(327ms) | 0/3 | search_non_json | 2 | `https://suoniapi.com/api.php/provide/vod/from/snm3u8` |
| 索尼采集站 | 未达标 | 40 | OK(230ms) | 0/3 | search_non_json | 2 | `https://suonizy.net/api.php/provide/vod` |
| 天涯影视 | 未达标 | 40 | OK(237ms) | 0/3 | search_non_json | 2 | `https://tyyszy.com/api.php/provide/vod` |
| 天涯影视 | 未达标 | 40 | OK(257ms) | 0/3 | search_non_json | 2 | `https://tyyszyapi.com/api.php/provide/vod` |
| 闪电资源 | 已撤回 | 40 | OK(275ms) | 0/3 | search_non_json | 27 | `https://xsd.sdzyapi.com/api.php/provide/vod` |
| 最大点播 | 已撤回 | 40 | OK(211ms) | 0/3 | fake_unfiltered_search | 5 | `https://zuidazy.me/api.php/provide/vod` |
| 茅台资源 | 未达标 | 35 | OK(968ms) | 0/3 | code=1002 | 2 | `https://caiji.maotaizy.cc/api.php/provide/vod` |
| 茅台资源站 | 未达标 | 35 | OK(1142ms) | 0/3 | code=1002 | 2 | `https://mtzy5.com/api.php/provide/vod` |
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
| 小胡资源 | 已撤回 | 0 | FAIL | 0/3 | not_run | 28 | `http://c.xiaohu.icu/api.php/provide/vod` |
| 小胡资源 | 未达标 | 0 | FAIL | 0/3 | not_run | 2 | `http://c.小胡.icu/api.php/provide/vod` |
| caiji.kuyun98.com | 未达标 | 0 | FAIL | 0/3 | not_run | 2 | `http://caiji.kuyun98.com/inc/apidown.php` |
| 秒播资源 | 未达标 | 0 | FAIL | 0/3 | not_run | 2 | `http://caiji.mb77.vip/inc/api.php` |
| caiji.nxflv.com | 未达标 | 0 | FAIL | 0/3 | not_run | 2 | `http://caiji.nxflv.com/api.php/provide/vod` |
| 209 资源 | 未达标 | 0 | FAIL | 0/3 | not_run | 2 | `http://cj.1156zy.com/inc/api.php` |
