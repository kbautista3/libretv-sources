# LibreTV 点播源猎手（仿 lx-hunter v2.1）检测报告

- **生成时间 (UTC)**：`2026-12-17T02:40:14.348345+00:00`
- **候选池总数**：`379`（L1 目录通过 `103` / L2 真实搜索通过 `70` / L3 播放流通过 `37`）
- **本次输出有效订阅源**：`67` 个（按质量分降序，上限 100）
- **搜索测试词**：`我的有罪之人、向往的冒险、凡人`
- **上游发现统计**：Feeds 成功 `32/32`（提取 `1214` 条，哈希去重跳过 `0`）；GitHub 仓库扫描 `12` 个（状态 `ok`，抓取文件 `65` 个，提取 `430` 条）

## 1. 状态变动摘要（连续 3 轮失败宽限机制）

- **新增入库**：`0` 个（无）
- **宽限保留（单次抖动未满 3 轮）**：`18` 个（火狐采集(streak=2)、虎牙资源站(streak=2)、豪华资源(streak=2)、豪华采集(streak=2)、速播采集(streak=2)、速播资源站(streak=2)、新浪资源(streak=2)、光速资源(streak=2)、虎牙采集(streak=2)、速播资源(streak=2)、虎牙资源(streak=2)、虎牙资源(streak=2)、光速资源(streak=2)、TV-新浪资源(streak=2)、ext(streak=2)、ext(streak=2)、ext(streak=2)、ext(streak=2)）
- **连续失败满 3 轮自动撤回**：`0` 个（无）

## 2. 当前订阅有效源列表（按质量分排序）

| 排名 | 名称 | 质量分 | L1延迟 | L2搜索命中 | L3流校验 | 连续失败 | 接口地址 |
|---:|---|---:|---:|---:|---|---:|---|
| 1 | iKun资源 | 100 | 198ms | 3/3 | m3u8+ts_0x47 | 0 | `https://ikunzyapi.com/api.php/provide/vod` |
| 2 | 爱坤影视 | 100 | 266ms | 3/3 | m3u8+ts_0x47 | 0 | `https://ikunzyapi.com/api.php/provide/vod/from/ikm3u8/at/json` |
| 3 | IK | 100 | 270ms | 3/3 | m3u8+ts_0x47 | 0 | `https://ikunzyapi.com/api.php/provide/vod/from/ikm3u8` |
| 4 | 360资源站 | 100 | 326ms | 3/3 | m3u8+aes_seg(16384B) | 0 | `https://360zyzz.com/api.php/provide/vod` |
| 5 | 魔都动漫 | 100 | 433ms | 3/3 | m3u8+ts_0x47 | 0 | `https://caiji.moduapi.cc/api.php/provide/vod` |
| 6 | 魔都资源 | 95 | 508ms | 3/3 | m3u8+ts_0x47 | 0 | `https://www.mdzyapi.com/api.php/provide/vod` |
| 7 | 如意资源 | 95 | 646ms | 3/3 | m3u8+ts_0x47 | 0 | `http://cj.rycjapi.com/api.php/provide/vod` |
| 8 | 360采集 | 95 | 677ms | 3/3 | m3u8+aes_seg(16384B) | 0 | `https://360zy.com/api.php/provide/vod` |
| 9 | 爱奇艺资源 | 95 | 995ms | 3/3 | m3u8+jpg_ts_disguise | 0 | `https://iqiyizyapi.com/api.php/provide/vod` |
| 10 | iqiyi资源 | 95 | 1055ms | 3/3 | m3u8+jpg_ts_disguise | 0 | `https://www.iqiyizyapi.com/api.php/provide/vod` |
| 11 | 魔都影视 | 95 | 1149ms | 3/3 | m3u8+ts_0x47 | 0 | `https://www.moduzy.com/api.php/provide/vod` |
| 12 | 如意资源 | 90 | 1495ms | 3/3 | m3u8+ts_0x47 | 0 | `https://cj.rycjapi.com/api.php/provide/vod` |
| 13 | 金鹰M3U8 | 88 | 131ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `http://jyzyapi.com/provide/vod/from/jinyingm3u8` |
| 14 | 金鹰影视 | 88 | 168ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://jyzyapi.com/provide/vod` |
| 15 | 非凡资源 | 88 | 169ms | 2/3 | m3u8+ts_0x47 | 0 | `http://ffzy1.tv/api.php/provide/vod` |
| 16 | 金鹰资源3 | 88 | 179ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://jyzyapi.com/provide/vod/from/jinyingm3u8/at/json` |
| 17 | 金鹰资源 | 88 | 189ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://jyzyapi.com/api.php/provide/vod` |
| 18 | 非凡二月红 | 88 | 198ms | 2/3 | m3u8+ts_0x47 | 0 | `http://ffzy5.tv/api.php/provide/vod` |
| 19 | 红牛采集 | 88 | 214ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://www.hongniuzy2.com/api.php/provide/vod` |
| 20 | 无广非凡线 | 88 | 244ms | 2/3 | m3u8+ts_0x47 | 0 | `https://yonghu.ffzyapi8.com/api.php/provide/vod/from/ffm3u8/at/json` |
| 21 | 金鹰HTTP | 88 | 259ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `http://jinyingzy.com/provide/vod` |
| 22 | ext | 88 | 263ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://www.hongniuzy2.com/api.php/provide/vod/from/hnm3u8` |
| 23 | 金鹰点播 | 88 | 278ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://jinyingzy.com/api.php/provide/vod` |
| 24 | 红牛资源3 | 88 | 279ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://www.hongniuzy3.com/api.php/provide/vod` |
| 25 | 红牛资源站 | 88 | 280ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `http://hongniuzy2.com/api.php/provide/vod` |
| 26 | 红牛M3U8 | 88 | 336ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `http://hongniuzy2.com/api.php/provide/vod/from/hnm3u8` |
| 27 | 樱花资源 | 88 | 393ms | 2/3 | m3u8+ts_0x47 | 0 | `https://yhzy.cc/api.php/provide/vod` |
| 28 | 非凡影视 | 83 | 532ms | 2/3 | m3u8+ts_0x47 | 0 | `https://cj.ffzyapi.com/api.php/provide/vod` |
| 29 | 非凡采集 | 83 | 583ms | 2/3 | m3u8+ts_0x47 | 0 | `http://ffzy.tv/api.php/provide/vod` |
| 30 | 非凡资源HTTPS | 83 | 788ms | 2/3 | m3u8+ts_0x47 | 0 | `https://ffzy5.tv/api.php/provide/vod` |
| 31 | 猫眼资源com | 83 | 865ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://maoyanzy.com/api.php/provide/vod` |
| 32 | 非凡资源 | 83 | 1021ms | 2/3 | m3u8+ts_0x47 | 0 | `http://cj.ffzyapi.com/api.php/provide/vod` |
| 33 | 猫眼资源top | 83 | 1023ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://api.maoyanapi.top/api.php/provide/vod` |
| 34 | 非凡API | 83 | 1074ms | 2/3 | m3u8+ts_0x47 | 0 | `https://api.ffzyapi.com/api.php/provide/vod` |
| 35 | 大众资源 | 77 | 304ms | 1/3 | m3u8+aes_seg(16384B) | 0 | `https://cdn.dzzyapi.com/api.php/provide/vod` |
| 36 | 淘片资源mc10 | 77 | 407ms | 1/3 | m3u8+ts_0x47 | 0 | `https://taopianapi.com/cjapi/mc10/vod/json.html` |
| 37 | 电影天堂 | 75 | 288ms | 3/3 | play_HTTP403 | 0 | `http://caiji.dyttzyapi.com/api.php/provide/vod` |
| 38 | 天堂资源 | 75 | 392ms | 3/3 | play_HTTP403 | 0 | `https://api.dyttcj.com/api.php/provide/vod` |
| 39 | 高清2K | 75 | 487ms | 3/3 | play_HTTP403 | 0 | `https://api.1080zyku.com/inc/apijson.php` |
| 40 | 淘片资源mc | 72 | 583ms | 1/3 | m3u8+ts_0x47 | 0 | `https://taopianapi.com/cjapi/mc/vod/json.html` |
| 41 | 优质资源 | 70 | 601ms | 3/3 | play_HTTP403 | 0 | `https://api.yzzy-api.com/inc/apijson.php` |
| 42 | 艾旦影视 | 70 | 682ms | 3/3 | play_HTTP403 | 0 | `http://lovedan.net/api.php/provide/vod` |
| 43 | 优质资源 | 70 | 949ms | 3/3 | play_HTTP403 | 0 | `https://api.yyzy-tv.vip/inc/apijson.php` |
| 44 | 麒麟资源 | 70 | 995ms | 3/3 | play_HTTP403 | 0 | `https://www.qlys.cc/api.php/provide/vod` |
| 45 | 艾旦影视 | 70 | 1020ms | 3/3 | play_HTTP403 | 0 | `https://lovedan.net/api.php/provide/vod` |
| 46 | 巨量资源 | 65 | 1473ms | 3/3 | play_HTTP403 | 0 | `https://api.juliang.live/api/provide/vod` |
| 47 | U酷影视 | 63 | 246ms | 2/3 | play_HTTP403 | 0 | `https://api.ukuapi88.com/api.php/provide/vod` |
| 48 | 百度采集 | 63 | 374ms | 2/3 | play_HTTP403 | 0 | `https://api.apibdzy.com/api.php/provide/vod` |
| 49 | U酷资源 | 58 | 607ms | 2/3 | play_HTTP403 | 0 | `https://api.ukuapi.com/api.php/provide/vod` |
| 50 | TV-新浪资源 | 63 | 140ms | 2/3 | play_RemoteDisconnected | 2 | `http://api.xinlangapi.com/xinlangapi.php/provide/vod` |
| 51 | 虎牙资源 | 63 | 146ms | 2/3 | play_RemoteDisconnected | 2 | `https://www.huyaapi.com/api.php/provide/vod` |
| 52 | ext | 63 | 173ms | 2/3 | play_RemoteDisconnected | 2 | `https://api.guangsuapi.com/api.php/provide/vod/from/gsm3u8` |
| 53 | 新浪资源 | 63 | 199ms | 2/3 | play_RemoteDisconnected | 2 | `https://api.xinlangapi.com/xinlangapi.php/provide/vod` |
| 54 | 光速资源 | 63 | 222ms | 2/3 | play_RemoteDisconnected | 2 | `https://api.guangsuapi.com/api.php/provide/vod` |
| 55 | 虎牙采集 | 63 | 228ms | 2/3 | play_RemoteDisconnected | 2 | `https://www.huyaapi.com/api.php/provide/vod/from/hym3u8` |
| 56 | 光速资源 | 63 | 298ms | 2/3 | play_RemoteDisconnected | 2 | `http://api.guangsuapi.com/api.php/provide/vod/from/gsm3u8` |
| 57 | ext | 63 | 318ms | 2/3 | play_RemoteDisconnected | 2 | `https://hhzyapi.com/api.php/provide/vod/from/hhm3u8` |
| 58 | 豪华采集 | 63 | 357ms | 2/3 | play_RemoteDisconnected | 2 | `https://hhzyapi.com/api.php/provide/vod/from/hhm3u8/at/json` |
| 59 | 火狐采集 | 63 | 391ms | 2/3 | play_RemoteDisconnected | 2 | `https://hhzyapi.com/api.php/provide/vod` |
| 60 | ext | 63 | 493ms | 2/3 | play_RemoteDisconnected | 2 | `https://subocaiji.com/api.php/provide/vod/from/subm3u8` |
| 61 | ext | 58 | 578ms | 2/3 | play_RemoteDisconnected | 2 | `https://api.xinlangapi.com/xinlangapi.php/provide/vod/from/xlm3u8` |
| 62 | 虎牙资源 | 58 | 580ms | 2/3 | play_RemoteDisconnected | 2 | `https://www.huyaapi.com/api.php/provide/vod/at/json` |
| 63 | 速播资源 | 58 | 584ms | 2/3 | play_RemoteDisconnected | 2 | `https://subocaiji.com/api.php/provide/vod` |
| 64 | 速播资源站 | 58 | 696ms | 2/3 | play_RemoteDisconnected | 2 | `https://www.suboziyuan.net/api.php/provide/vod` |
| 65 | 虎牙资源站 | 58 | 748ms | 2/3 | play_RemoteDisconnected | 2 | `https://huyazy.net/api.php/provide/vod` |
| 66 | 豪华资源 | 58 | 914ms | 2/3 | play_RemoteDisconnected | 2 | `https://haohuazy.com/api.php/provide/vod` |
| 67 | 速播采集 | 58 | 947ms | 2/3 | play_RemoteDisconnected | 2 | `https://subocj.com/api.php/provide/vod` |

## 3. 未入选 / 失效候选源诊断明细（Top 80）

| 名称 | 状态 | 质量分 | L1 | L2搜索 | L3流校验 | 连续失败 | 接口地址 |
|---|---|---:|---|---|---|---|---|
| 极速采集 | 未达标 | 63 | OK(183ms) | 2/3 | play_RemoteDisconnected | 1 | `https://jszyapi.com/api.php/provide/vod` |
| ext | 未达标 | 63 | OK(185ms) | 2/3 | play_RemoteDisconnected | 1 | `https://jszyapi.com/api.php/provide/vod/from/jsm3u8` |
| 金鹰云播 | 已撤回 | 63 | OK(273ms) | 2/3 | not_m3u8(bad_ct:text/html) | 8 | `https://jyzyapi.com/provide/vod/from/jinyingyun/at/json` |
| 建安资源站 | 未达标 | 40 | OK(388ms) | 0/3 | fake_unfiltered_search | 1 | `http://154.219.117.232:9981/jacloudapi.php/provide/vod` |
| sdzyapi.com | 未达标 | 40 | OK(236ms) | 0/3 | search_non_json | 1 | `http://sdzyapi.com/api.php/provide/vod` |
| 最大资源站 | 未达标 | 40 | OK(273ms) | 0/3 | fake_unfiltered_search | 1 | `http://zuidazy.me/api.php/provide/vod` |
| 牛牛资源 | 已撤回 | 40 | OK(311ms) | 0/3 | search_non_json | 18 | `https://api.niuniuzy.me/api.php/provide/vod` |
| OK资源 | 未达标 | 40 | OK(351ms) | 0/3 | search_non_json | 1 | `https://api.okzyw.net/api.php/provide/vod` |
| 无水印资源网采集接口 | 未达标 | 40 | OK(296ms) | 0/3 | search_non_json | 1 | `https://api.wsyzy.net/api.php/provide/vod` |
| wujinapi无尽 | 已撤回 | 40 | OK(441ms) | 0/3 | fake_unfiltered_search | 7 | `https://api.wujinapi.cc/api.php/provide/vod` |
| 无尽影视 | 已撤回 | 40 | OK(337ms) | 0/3 | fake_unfiltered_search | 7 | `https://api.wujinapi.com/api.php/provide/vod` |
| 无尽资源me | 已撤回 | 40 | OK(251ms) | 0/3 | fake_unfiltered_search | 6 | `https://api.wujinapi.me/api.php/provide/vod` |
| 无尽资源3 | 已撤回 | 40 | OK(360ms) | 0/3 | fake_unfiltered_search | 7 | `https://api.wujinapi.net/api.php/provide/vod` |
| 最大资源 | 未达标 | 40 | OK(334ms) | 0/3 | fake_unfiltered_search | 1 | `https://api.zuidapi.com/api.php/provide/vod` |
| 快车资源 | 已撤回 | 40 | OK(467ms) | 0/3 | search_non_json | 18 | `https://caiji.kuaichezy.org/api.php/provide/vod` |
| 鸭鸭资源 | 未达标 | 40 | OK(346ms) | 0/3 | search_non_json | 1 | `https://cj.yayazy.net/api.php/provide/vod` |
| 樱花动漫 | 已撤回 | 40 | OK(331ms) | 0/3 | search_HTTP403 | 18 | `https://m3u8.apiyhzy.com/api.php/provide/vod` |
| 闪电资源 | 未达标 | 40 | OK(302ms) | 0/3 | search_non_json | 1 | `https://sdzyapi.com/api.php/provide/vod` |
| 索尼采集 | 已撤回 | 40 | OK(353ms) | 0/3 | search_non_json | 19 | `https://suoniapi.com/api.php/provide/vod` |
| 索尼资源 | 未达标 | 40 | OK(351ms) | 0/3 | search_non_json | 1 | `https://suoniapi.com/api.php/provide/vod/from/snm3u8` |
| 索尼采集站 | 未达标 | 40 | OK(291ms) | 0/3 | search_non_json | 1 | `https://suonizy.net/api.php/provide/vod` |
| 天涯影视 | 未达标 | 40 | OK(267ms) | 0/3 | search_non_json | 1 | `https://tyyszy.com/api.php/provide/vod` |
| 天涯影视 | 未达标 | 40 | OK(257ms) | 0/3 | search_non_json | 1 | `https://tyyszyapi.com/api.php/provide/vod` |
| 闪电资源 | 已撤回 | 40 | OK(326ms) | 0/3 | search_non_json | 18 | `https://xsd.sdzyapi.com/api.php/provide/vod` |
| 最大点播 | 未达标 | 40 | OK(312ms) | 0/3 | fake_unfiltered_search | 1 | `https://zuidazy.me/api.php/provide/vod` |
| 1080资源库 | 未达标 | 35 | OK(944ms) | 0/3 | fake_unfiltered_search | 1 | `https://api.1080zyku.com/inc/api_mac10.php` |
| 茅台资源 | 未达标 | 35 | OK(955ms) | 0/3 | code=1002 | 1 | `https://caiji.maotaizy.cc/api.php/provide/vod` |
| 茅台资源站 | 未达标 | 35 | OK(913ms) | 0/3 | code=1002 | 1 | `https://mtzy5.com/api.php/provide/vod` |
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
| 小胡资源 | 已撤回 | 0 | FAIL | 0/3 | not_run | 19 | `http://c.xiaohu.icu/api.php/provide/vod` |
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
| cj.leduocaiji.com | 未达标 | 0 | FAIL | 0/3 | not_run | 1 | `http://cj.leduocaiji.com/inc/api.php` |
| 量子资源 | 已撤回 | 0 | OK(716ms) | 3/3 | adult_content_filtered | 3 | `http://cj.lziapi.com/api.php/provide/vod` |
| 量子資源 | 已撤回 | 0 | OK(536ms) | 3/3 | adult_content_filtered | 3 | `http://cj.lziapi.com/api.php/provide/vod/from/lzm3u8` |
| OK 资源 | 未达标 | 0 | FAIL | 0/3 | not_run | 1 | `http://cj.okzy.tv/inc/api.php` |
| cj.okzy.tv | 未达标 | 0 | FAIL | 0/3 | not_run | 1 | `http://cj.okzy.tv/inc/apidown.php` |
| 新浪资源 | 未达标 | 0 | FAIL | 0/3 | not_run | 1 | `http://cj.xinlangzy.com/api.php/provide/vod` |
| 永久资源 | 未达标 | 0 | FAIL | 0/3 | not_run | 1 | `http://cj.yongjiuzyw.com/inc/api.php` |
| 狼少年 | 未达标 | 0 | FAIL | 0/3 | not_run | 1 | `http://cjmygzy.com/inc/api.php` |
| eh.tvzy.cc | 未达标 | 0 | FAIL | 0/3 | not_run | 1 | `http://eh.tvzy.cc/api.php/provide/vod` |
| 极速官采 | 未达标 | 0 | FAIL | 0/3 | not_run | 1 | `http://gc.zhuijuba.vip/api.php/provide/vod` |
| hszy.vip | 未达标 | 0 | FAIL | 0/3 | not_run | 1 | `http://hszy.vip/api.php/provide/vod` |
| i.ledu8.cn | 未达标 | 0 | FAIL | 0/3 | not_run | 1 | `http://i.ledu8.cn/api.php/provide/vod` |
