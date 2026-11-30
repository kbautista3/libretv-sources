# LibreTV 点播源猎手（仿 lx-hunter v2.1）检测报告

- **生成时间 (UTC)**：`2026-11-30T06:30:09.738489+00:00`
- **候选池总数**：`374`（L1 目录通过 `97` / L2 真实搜索通过 `75` / L3 播放流通过 `37`）
- **本次输出有效订阅源**：`60` 个（按质量分降序，上限 100）
- **搜索测试词**：`我的有罪之人、向往的冒险、凡人`
- **上游发现统计**：Feeds 成功 `32/32`（提取 `1202` 条，哈希去重跳过 `0`）；GitHub 仓库扫描 `12` 个（状态 `ok`，抓取文件 `65` 个，提取 `426` 条）

## 1. 状态变动摘要（连续 3 轮失败宽限机制）

- **新增入库**：`42` 个（暴风影音、非凡资源HTTPS、非凡API、无广非凡线、360资源站、红牛资源3、红牛资源站、红牛M3U8、U酷影视、爱奇艺资源、iqiyi资源、金鹰点播、金鹰HTTP、金鹰影视、金鹰M3U8、大众资源、无尽影视、无尽资源me、樱花资源、魔都动漫、魔都资源、淘片资源mc10、淘片资源mc、猫眼资源top、猫眼资源com、iKun资源、电影天堂、如意资源、量子资源、非凡影视、U酷资源、wujinapi无尽、无尽资源3、艾旦影视、金鹰资源、IK、金鹰资源3、量子資源、艾旦影视、魔都影视、如意资源、ext）
- **宽限保留（单次抖动未满 3 轮）**：`6` 个（虎牙采集(streak=2)、极速采集(streak=2)、火狐采集(streak=2)、天涯资源(streak=2)、索尼采集(streak=2)、索尼资源(streak=2)）
- **连续失败满 3 轮自动撤回**：`0` 个（无）

## 2. 当前订阅有效源列表（按质量分排序）

| 排名 | 名称 | 质量分 | L1延迟 | L2搜索命中 | L3流校验 | 连续失败 | 接口地址 |
|---:|---|---:|---:|---:|---|---:|---|
| 1 | iKun资源 | 100 | 144ms | 3/3 | m3u8+ts_0x47 | 0 | `https://ikunzyapi.com/api.php/provide/vod` |
| 2 | 360资源站 | 100 | 255ms | 3/3 | m3u8+aes_seg(16384B) | 0 | `https://360zyzz.com/api.php/provide/vod` |
| 3 | IK | 100 | 267ms | 3/3 | m3u8+ts_0x47 | 0 | `https://ikunzyapi.com/api.php/provide/vod/from/ikm3u8` |
| 4 | 爱坤影视 | 100 | 290ms | 3/3 | m3u8+ts_0x47 | 0 | `https://ikunzyapi.com/api.php/provide/vod/from/ikm3u8/at/json` |
| 5 | 魔都资源 | 100 | 311ms | 3/3 | m3u8+ts_0x47 | 0 | `https://www.mdzyapi.com/api.php/provide/vod` |
| 6 | 魔都影视 | 100 | 483ms | 3/3 | m3u8+ts_0x47 | 0 | `https://www.moduzy.com/api.php/provide/vod` |
| 7 | 魔都动漫 | 95 | 511ms | 3/3 | m3u8+ts_0x47 | 0 | `https://caiji.moduapi.cc/api.php/provide/vod` |
| 8 | 如意资源 | 95 | 739ms | 3/3 | m3u8+ts_0x47 | 0 | `http://cj.rycjapi.com/api.php/provide/vod` |
| 9 | 360采集 | 90 | 1390ms | 3/3 | m3u8+aes_seg(16384B) | 0 | `https://360zy.com/api.php/provide/vod` |
| 10 | 如意资源 | 90 | 1519ms | 3/3 | m3u8+ts_0x47 | 0 | `https://cj.rycjapi.com/api.php/provide/vod` |
| 11 | 爱奇艺资源 | 90 | 1571ms | 3/3 | m3u8+jpg_ts_disguise | 0 | `https://iqiyizyapi.com/api.php/provide/vod` |
| 12 | iqiyi资源 | 90 | 2089ms | 3/3 | m3u8+jpg_ts_disguise | 0 | `https://www.iqiyizyapi.com/api.php/provide/vod` |
| 13 | 金鹰M3U8 | 88 | 106ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `http://jyzyapi.com/provide/vod/from/jinyingm3u8` |
| 14 | 金鹰资源 | 88 | 116ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://jyzyapi.com/api.php/provide/vod` |
| 15 | 金鹰影视 | 88 | 152ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://jyzyapi.com/provide/vod` |
| 16 | ext | 88 | 173ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://www.hongniuzy2.com/api.php/provide/vod/from/hnm3u8` |
| 17 | 非凡资源 | 88 | 207ms | 2/3 | m3u8+ts_0x47 | 0 | `http://ffzy1.tv/api.php/provide/vod` |
| 18 | 非凡二月红 | 88 | 209ms | 2/3 | m3u8+ts_0x47 | 0 | `http://ffzy5.tv/api.php/provide/vod` |
| 19 | 无广非凡线 | 88 | 219ms | 2/3 | m3u8+ts_0x47 | 0 | `https://yonghu.ffzyapi8.com/api.php/provide/vod/from/ffm3u8/at/json` |
| 20 | 金鹰HTTP | 88 | 224ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `http://jinyingzy.com/provide/vod` |
| 21 | 红牛M3U8 | 88 | 239ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `http://hongniuzy2.com/api.php/provide/vod/from/hnm3u8` |
| 22 | 金鹰资源3 | 88 | 252ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://jyzyapi.com/provide/vod/from/jinyingm3u8/at/json` |
| 23 | 红牛资源3 | 88 | 274ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://www.hongniuzy3.com/api.php/provide/vod` |
| 24 | 红牛采集 | 88 | 299ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://www.hongniuzy2.com/api.php/provide/vod` |
| 25 | 红牛资源站 | 88 | 303ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `http://hongniuzy2.com/api.php/provide/vod` |
| 26 | 樱花资源 | 88 | 368ms | 2/3 | m3u8+ts_0x47 | 0 | `https://yhzy.cc/api.php/provide/vod` |
| 27 | 非凡影视 | 88 | 372ms | 2/3 | m3u8+ts_0x47 | 0 | `https://cj.ffzyapi.com/api.php/provide/vod` |
| 28 | 金鹰点播 | 88 | 376ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://jinyingzy.com/api.php/provide/vod` |
| 29 | 非凡资源HTTPS | 83 | 777ms | 2/3 | m3u8+ts_0x47 | 0 | `https://ffzy5.tv/api.php/provide/vod` |
| 30 | 非凡采集 | 83 | 798ms | 2/3 | m3u8+ts_0x47 | 0 | `http://ffzy.tv/api.php/provide/vod` |
| 31 | 非凡资源 | 83 | 844ms | 2/3 | m3u8+ts_0x47 | 0 | `http://cj.ffzyapi.com/api.php/provide/vod` |
| 32 | 猫眼资源top | 83 | 844ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://api.maoyanapi.top/api.php/provide/vod` |
| 33 | 猫眼资源com | 83 | 849ms | 2/3 | m3u8+ts_0x47 | 0 | `https://maoyanzy.com/api.php/provide/vod` |
| 34 | 非凡API | 83 | 855ms | 2/3 | m3u8+ts_0x47 | 0 | `https://api.ffzyapi.com/api.php/provide/vod` |
| 35 | 大众资源 | 77 | 223ms | 1/3 | m3u8+aes_seg(16384B) | 0 | `https://cdn.dzzyapi.com/api.php/provide/vod` |
| 36 | 淘片资源mc10 | 77 | 433ms | 1/3 | m3u8+ts_0x47 | 0 | `https://taopianapi.com/cjapi/mc10/vod/json.html` |
| 37 | 电影天堂 | 75 | 250ms | 3/3 | play_HTTP403 | 0 | `http://caiji.dyttzyapi.com/api.php/provide/vod` |
| 38 | 淘片资源mc | 72 | 547ms | 1/3 | m3u8+ts_0x47 | 0 | `https://taopianapi.com/cjapi/mc/vod/json.html` |
| 39 | 量子資源 | 70 | 627ms | 3/3 | play_HTTP404 | 0 | `http://cj.lziapi.com/api.php/provide/vod/from/lzm3u8` |
| 40 | 艾旦影视 | 70 | 664ms | 3/3 | play_HTTP403 | 0 | `http://lovedan.net/api.php/provide/vod` |
| 41 | 量子资源 | 70 | 783ms | 3/3 | play_HTTP404 | 0 | `https://cj.lzcaiji.com/api.php/provide/vod` |
| 42 | 量子资源 | 70 | 960ms | 3/3 | play_HTTP404 | 0 | `http://cj.lziapi.com/api.php/provide/vod` |
| 43 | 艾旦影视 | 70 | 975ms | 3/3 | play_HTTP403 | 0 | `https://lovedan.net/api.php/provide/vod` |
| 44 | 量子直连 | 70 | 1195ms | 3/3 | play_HTTP404 | 0 | `https://cj.lziapi.com/api.php/provide/vod` |
| 45 | U酷资源 | 63 | 185ms | 2/3 | play_HTTP403 | 0 | `https://api.ukuapi.com/api.php/provide/vod` |
| 46 | 无尽资源me | 63 | 216ms | 2/3 | play_HTTP403 | 0 | `https://api.wujinapi.me/api.php/provide/vod` |
| 47 | 无尽资源3 | 63 | 261ms | 2/3 | play_HTTP403 | 0 | `https://api.wujinapi.net/api.php/provide/vod` |
| 48 | 无尽影视 | 63 | 269ms | 2/3 | play_HTTP403 | 0 | `https://api.wujinapi.com/api.php/provide/vod` |
| 49 | wujinapi无尽 | 63 | 270ms | 2/3 | play_HTTP403 | 0 | `https://api.wujinapi.cc/api.php/provide/vod` |
| 50 | 百度采集 | 63 | 298ms | 2/3 | play_HTTP403 | 0 | `https://api.apibdzy.com/api.php/provide/vod` |
| 51 | U酷影视 | 63 | 358ms | 2/3 | play_HTTP403 | 0 | `https://api.ukuapi88.com/api.php/provide/vod` |
| 52 | 量子资源 | 60 | 2685ms | 3/3 | play_HTTP404 | 0 | `https://lzizy1.com/api.php/provide/vod` |
| 53 | 暴风采集 | 58 | 532ms | 2/3 | play_HTTP404 | 0 | `https://bfzyapi.com/api.php/provide/vod` |
| 54 | 暴风影音 | 58 | 534ms | 2/3 | play_HTTP404 | 0 | `https://app.bfzyapi.com/api.php/provide/vod` |
| 55 | 极速采集 | 63 | 123ms | 2/3 | play_RemoteDisconnected | 2 | `https://jszyapi.com/api.php/provide/vod` |
| 56 | 虎牙采集 | 63 | 178ms | 2/3 | play_RemoteDisconnected | 2 | `https://www.huyaapi.com/api.php/provide/vod/from/hym3u8` |
| 57 | 火狐采集 | 53 | 1256ms | 2/3 | play_RemoteDisconnected | 2 | `https://hhzyapi.com/api.php/provide/vod` |
| 58 | 索尼采集 | 40 | 106ms | 0/3 | search_non_json | 2 | `https://suoniapi.com/api.php/provide/vod` |
| 59 | 索尼资源 | 40 | 142ms | 0/3 | search_non_json | 2 | `https://suoniapi.com/api.php/provide/vod/from/snm3u8` |
| 60 | 天涯资源 | 40 | 251ms | 0/3 | search_non_json | 2 | `http://tyyszy.com/api.php/provide/vod` |

## 3. 未入选 / 失效候选源诊断明细（Top 80）

| 名称 | 状态 | 质量分 | L1 | L2搜索 | L3流校验 | 连续失败 | 接口地址 |
|---|---|---:|---|---|---|---|---|
| 光速资源 | 未达标 | 63 | OK(147ms) | 2/3 | play_RemoteDisconnected | 1 | `http://api.guangsuapi.com/api.php/provide/vod/from/gsm3u8` |
| api.xinlangapi.com | 未达标 | 63 | OK(95ms) | 2/3 | play_RemoteDisconnected | 1 | `http://api.xinlangapi.com/xinlangapi.php/provide/vod` |
| 光速资源 | 未达标 | 63 | OK(164ms) | 2/3 | play_RemoteDisconnected | 1 | `https://api.guangsuapi.com/api.php/provide/vod` |
| ext | 未达标 | 63 | OK(53ms) | 2/3 | play_RemoteDisconnected | 1 | `https://api.guangsuapi.com/api.php/provide/vod/from/gsm3u8` |
| 新浪资源 | 未达标 | 63 | OK(171ms) | 2/3 | play_RemoteDisconnected | 1 | `https://api.xinlangapi.com/xinlangapi.php/provide/vod` |
| ext | 未达标 | 63 | OK(268ms) | 2/3 | play_RemoteDisconnected | 1 | `https://hhzyapi.com/api.php/provide/vod/from/hhm3u8` |
| 豪华采集 | 未达标 | 63 | OK(279ms) | 2/3 | play_RemoteDisconnected | 1 | `https://hhzyapi.com/api.php/provide/vod/from/hhm3u8/at/json` |
| 虎牙资源站 | 未达标 | 63 | OK(329ms) | 2/3 | play_RemoteDisconnected | 1 | `https://huyazy.net/api.php/provide/vod` |
| ext | 未达标 | 63 | OK(110ms) | 2/3 | play_RemoteDisconnected | 1 | `https://jszyapi.com/api.php/provide/vod/from/jsm3u8` |
| 金鹰云播 | 未达标 | 63 | OK(115ms) | 2/3 | not_m3u8(bad_ct:text/html) | 1 | `https://jyzyapi.com/provide/vod/from/jinyingyun/at/json` |
| ext | 未达标 | 63 | OK(454ms) | 2/3 | play_RemoteDisconnected | 1 | `https://subocaiji.com/api.php/provide/vod/from/subm3u8` |
| 虎牙资源 | 未达标 | 63 | OK(115ms) | 2/3 | play_RemoteDisconnected | 1 | `https://www.huyaapi.com/api.php/provide/vod` |
| ext | 未达标 | 58 | OK(590ms) | 2/3 | play_RemoteDisconnected | 1 | `https://api.xinlangapi.com/xinlangapi.php/provide/vod/from/xlm3u8` |
| 豪华资源 | 未达标 | 58 | OK(781ms) | 2/3 | play_RemoteDisconnected | 1 | `https://haohuazy.com/api.php/provide/vod` |
| 速播资源 | 未达标 | 58 | OK(679ms) | 2/3 | play_RemoteDisconnected | 1 | `https://subocaiji.com/api.php/provide/vod` |
| 速播采集 | 未达标 | 58 | OK(873ms) | 2/3 | play_RemoteDisconnected | 1 | `https://subocj.com/api.php/provide/vod` |
| 虎牙资源 | 未达标 | 58 | OK(534ms) | 2/3 | play_RemoteDisconnected | 1 | `https://www.huyaapi.com/api.php/provide/vod/at/json` |
| 速播资源站 | 未达标 | 58 | OK(709ms) | 2/3 | play_RemoteDisconnected | 1 | `https://www.suboziyuan.net/api.php/provide/vod` |
| 建安资源站 | 未达标 | 40 | OK(404ms) | 0/3 | fake_unfiltered_search | 1 | `http://154.219.117.232:9981/jacloudapi.php/provide/vod` |
| sdzyapi.com | 未达标 | 40 | OK(171ms) | 0/3 | search_non_json | 1 | `http://sdzyapi.com/api.php/provide/vod` |
| 牛牛资源 | 未达标 | 40 | OK(285ms) | 0/3 | search_non_json | 1 | `https://api.niuniuzy.me/api.php/provide/vod` |
| OK资源 | 未达标 | 40 | OK(290ms) | 0/3 | search_non_json | 1 | `https://api.okzyw.net/api.php/provide/vod` |
| 无水印资源网采集接口 | 未达标 | 40 | OK(304ms) | 0/3 | search_non_json | 1 | `https://api.wsyzy.net/api.php/provide/vod` |
| 快车资源 | 未达标 | 40 | OK(283ms) | 0/3 | search_non_json | 1 | `https://caiji.kuaichezy.org/api.php/provide/vod` |
| 鸭鸭资源 | 未达标 | 40 | OK(271ms) | 0/3 | search_non_json | 1 | `https://cj.yayazy.net/api.php/provide/vod` |
| 樱花动漫 | 未达标 | 40 | OK(358ms) | 0/3 | search_HTTP403 | 1 | `https://m3u8.apiyhzy.com/api.php/provide/vod` |
| 闪电资源 | 未达标 | 40 | OK(311ms) | 0/3 | search_non_json | 1 | `https://sdzyapi.com/api.php/provide/vod` |
| 索尼采集站 | 未达标 | 40 | OK(270ms) | 0/3 | search_non_json | 1 | `https://suonizy.net/api.php/provide/vod` |
| 天涯影视 | 未达标 | 40 | OK(185ms) | 0/3 | search_non_json | 1 | `https://tyyszy.com/api.php/provide/vod` |
| 天涯影视 | 未达标 | 40 | OK(213ms) | 0/3 | search_non_json | 1 | `https://tyyszyapi.com/api.php/provide/vod` |
| 闪电资源 | 未达标 | 40 | OK(307ms) | 0/3 | search_non_json | 1 | `https://xsd.sdzyapi.com/api.php/provide/vod` |
| 茅台资源 | 未达标 | 35 | OK(1154ms) | 0/3 | code=1002 | 1 | `https://caiji.maotaizy.cc/api.php/provide/vod` |
| 茅台资源站 | 未达标 | 35 | OK(1075ms) | 0/3 | code=1002 | 1 | `https://mtzy5.com/api.php/provide/vod` |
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
| 小胡资源 | 未达标 | 0 | FAIL | 0/3 | not_run | 2 | `http://c.xiaohu.icu/api.php/provide/vod` |
| 小胡资源 | 未达标 | 0 | FAIL | 0/3 | not_run | 2 | `http://c.小胡.icu/api.php/provide/vod` |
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
| OK 资源 | 未达标 | 0 | FAIL | 0/3 | not_run | 1 | `http://cj.okzy.tv/inc/api.php` |
| cj.okzy.tv | 未达标 | 0 | FAIL | 0/3 | not_run | 1 | `http://cj.okzy.tv/inc/apidown.php` |
| 新浪资源 | 未达标 | 0 | FAIL | 0/3 | not_run | 1 | `http://cj.xinlangzy.com/api.php/provide/vod` |
| 永久资源 | 未达标 | 0 | FAIL | 0/3 | not_run | 1 | `http://cj.yongjiuzyw.com/inc/api.php` |
| 狼少年 | 未达标 | 0 | FAIL | 0/3 | not_run | 1 | `http://cjmygzy.com/inc/api.php` |
| eh.tvzy.cc | 未达标 | 0 | FAIL | 0/3 | not_run | 1 | `http://eh.tvzy.cc/api.php/provide/vod` |
