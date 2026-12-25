# LibreTV 点播源猎手（仿 lx-hunter v2.1）检测报告

- **生成时间 (UTC)**：`2026-12-25T02:43:07.928685+00:00`
- **候选池总数**：`381`（L1 目录通过 `98` / L2 真实搜索通过 `73` / L3 播放流通过 `32`）
- **本次输出有效订阅源**：`51` 个（按质量分降序，上限 100）
- **搜索测试词**：`我的有罪之人、向往的冒险、凡人`
- **上游发现统计**：Feeds 成功 `32/32`（提取 `1205` 条，哈希去重跳过 `0`）；GitHub 仓库扫描 `12` 个（状态 `ok`，抓取文件 `65` 个，提取 `426` 条）

## 1. 状态变动摘要（连续 3 轮失败宽限机制）

- **新增入库**：`0` 个（无）
- **宽限保留（单次抖动未满 3 轮）**：`2` 个（U酷影视(streak=1)、U酷资源(streak=1)）
- **连续失败满 3 轮自动撤回**：`18` 个（火狐采集、虎牙资源站、豪华资源、豪华采集、速播采集、速播资源站、新浪资源、光速资源、虎牙采集、速播资源、虎牙资源、虎牙资源、光速资源、TV-新浪资源、ext、ext、ext、ext）

## 2. 当前订阅有效源列表（按质量分排序）

| 排名 | 名称 | 质量分 | L1延迟 | L2搜索命中 | L3流校验 | 连续失败 | 接口地址 |
|---:|---|---:|---:|---:|---|---:|---|
| 1 | 360资源站 | 100 | 241ms | 3/3 | m3u8+aes_seg(16384B) | 0 | `https://360zyzz.com/api.php/provide/vod` |
| 2 | 魔都动漫 | 100 | 287ms | 3/3 | m3u8+ts_0x47 | 0 | `https://caiji.moduapi.cc/api.php/provide/vod` |
| 3 | 魔都资源 | 100 | 454ms | 3/3 | m3u8+ts_0x47 | 0 | `https://www.mdzyapi.com/api.php/provide/vod` |
| 4 | 魔都影视 | 95 | 722ms | 3/3 | m3u8+ts_0x47 | 0 | `https://www.moduzy.com/api.php/provide/vod` |
| 5 | 如意资源 | 95 | 738ms | 3/3 | m3u8+ts_0x47 | 0 | `http://cj.rycjapi.com/api.php/provide/vod` |
| 6 | 360采集 | 95 | 1190ms | 3/3 | m3u8+aes_seg(16384B) | 0 | `https://360zy.com/api.php/provide/vod` |
| 7 | 爱奇艺资源 | 90 | 1355ms | 3/3 | m3u8+jpg_ts_disguise | 0 | `https://iqiyizyapi.com/api.php/provide/vod` |
| 8 | iqiyi资源 | 90 | 1368ms | 3/3 | m3u8+jpg_ts_disguise | 0 | `https://www.iqiyizyapi.com/api.php/provide/vod` |
| 9 | 如意资源 | 90 | 1421ms | 3/3 | m3u8+ts_0x47 | 0 | `https://cj.rycjapi.com/api.php/provide/vod` |
| 10 | 金鹰资源 | 88 | 79ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://jyzyapi.com/api.php/provide/vod` |
| 11 | 金鹰M3U8 | 88 | 86ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `http://jyzyapi.com/provide/vod/from/jinyingm3u8` |
| 12 | 金鹰资源3 | 88 | 114ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://jyzyapi.com/provide/vod/from/jinyingm3u8/at/json` |
| 13 | 非凡资源 | 88 | 129ms | 2/3 | m3u8+ts_0x47 | 0 | `http://ffzy1.tv/api.php/provide/vod` |
| 14 | 金鹰影视 | 88 | 134ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://jyzyapi.com/provide/vod` |
| 15 | 非凡采集 | 88 | 146ms | 2/3 | m3u8+ts_0x47 | 0 | `http://ffzy.tv/api.php/provide/vod` |
| 16 | 非凡资源HTTPS | 88 | 164ms | 2/3 | m3u8+ts_0x47 | 0 | `https://ffzy5.tv/api.php/provide/vod` |
| 17 | 非凡二月红 | 88 | 174ms | 2/3 | m3u8+ts_0x47 | 0 | `http://ffzy5.tv/api.php/provide/vod` |
| 18 | 红牛采集 | 88 | 200ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://www.hongniuzy2.com/api.php/provide/vod` |
| 19 | ext | 88 | 202ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://www.hongniuzy2.com/api.php/provide/vod/from/hnm3u8` |
| 20 | 无广非凡线 | 88 | 230ms | 2/3 | m3u8+ts_0x47 | 0 | `https://yonghu.ffzyapi8.com/api.php/provide/vod/from/ffm3u8/at/json` |
| 21 | 红牛资源3 | 88 | 231ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://www.hongniuzy3.com/api.php/provide/vod` |
| 22 | 红牛资源站 | 88 | 240ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `http://hongniuzy2.com/api.php/provide/vod` |
| 23 | 红牛M3U8 | 88 | 314ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `http://hongniuzy2.com/api.php/provide/vod/from/hnm3u8` |
| 24 | 非凡影视 | 88 | 343ms | 2/3 | m3u8+ts_0x47 | 0 | `https://cj.ffzyapi.com/api.php/provide/vod` |
| 25 | 樱花资源 | 88 | 441ms | 2/3 | m3u8+ts_0x47 | 0 | `https://yhzy.cc/api.php/provide/vod` |
| 26 | 金鹰点播 | 83 | 656ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://jinyingzy.com/api.php/provide/vod` |
| 27 | 金鹰HTTP | 83 | 682ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `http://jinyingzy.com/provide/vod` |
| 28 | 非凡资源 | 83 | 705ms | 2/3 | m3u8+ts_0x47 | 0 | `http://cj.ffzyapi.com/api.php/provide/vod` |
| 29 | 非凡API | 83 | 727ms | 2/3 | m3u8+ts_0x47 | 0 | `https://api.ffzyapi.com/api.php/provide/vod` |
| 30 | 大众资源 | 77 | 244ms | 1/3 | m3u8+aes_seg(16384B) | 0 | `https://cdn.dzzyapi.com/api.php/provide/vod` |
| 31 | 淘片资源mc10 | 77 | 416ms | 1/3 | m3u8+ts_0x47 | 0 | `https://taopianapi.com/cjapi/mc10/vod/json.html` |
| 32 | 电影天堂 | 75 | 278ms | 3/3 | play_HTTP403 | 0 | `http://caiji.dyttzyapi.com/api.php/provide/vod` |
| 33 | 天堂资源 | 75 | 292ms | 3/3 | play_HTTP403 | 0 | `https://api.dyttcj.com/api.php/provide/vod` |
| 34 | 量子資源 | 75 | 478ms | 3/3 | play_HTTP404 | 0 | `http://cj.lziapi.com/api.php/provide/vod/from/lzm3u8` |
| 35 | 淘片资源mc | 72 | 544ms | 1/3 | m3u8+ts_0x47 | 0 | `https://taopianapi.com/cjapi/mc/vod/json.html` |
| 36 | 艾旦影视 | 70 | 523ms | 3/3 | play_HTTP403 | 0 | `http://lovedan.net/api.php/provide/vod` |
| 37 | 量子资源 | 70 | 526ms | 3/3 | play_HTTP404 | 0 | `https://lzizy1.com/api.php/provide/vod` |
| 38 | 优质资源 | 70 | 647ms | 3/3 | play_HTTP403 | 0 | `https://api.yyzy-tv.vip/inc/apijson.php` |
| 39 | 优质资源 | 70 | 680ms | 3/3 | play_HTTP403 | 0 | `https://api.yzzy-api.com/inc/apijson.php` |
| 40 | 高清2K | 70 | 731ms | 3/3 | play_HTTP403 | 0 | `https://api.1080zyku.com/inc/apijson.php` |
| 41 | 艾旦影视 | 70 | 759ms | 3/3 | play_HTTP403 | 0 | `https://lovedan.net/api.php/provide/vod` |
| 42 | 量子资源 | 70 | 929ms | 3/3 | play_HTTP404 | 0 | `https://cj.lzcaiji.com/api.php/provide/vod` |
| 43 | 量子资源 | 70 | 1018ms | 3/3 | play_HTTP404 | 0 | `http://cj.lziapi.com/api.php/provide/vod` |
| 44 | 量子直连 | 70 | 1199ms | 3/3 | play_HTTP404 | 0 | `https://cj.lziapi.com/api.php/provide/vod` |
| 45 | 巨量资源 | 65 | 1758ms | 3/3 | play_HTTP403 | 0 | `https://api.juliang.live/api/provide/vod` |
| 46 | 百度采集 | 63 | 242ms | 2/3 | play_HTTP403 | 0 | `https://api.apibdzy.com/api.php/provide/vod` |
| 47 | 暴风资源 | 58 | 523ms | 2/3 | play_HTTP404 | 0 | `https://bfzy2.tv/api.php/provide/vod` |
| 48 | 暴风采集 | 58 | 528ms | 2/3 | play_HTTP404 | 0 | `https://bfzyapi.com/api.php/provide/vod` |
| 49 | 暴风影音 | 58 | 536ms | 2/3 | play_HTTP404 | 0 | `https://app.bfzyapi.com/api.php/provide/vod` |
| 50 | U酷资源 | 10 | 0ms | 0/3 | not_run | 1 | `https://api.ukuapi.com/api.php/provide/vod` |
| 51 | U酷影视 | 10 | 0ms | 0/3 | not_run | 1 | `https://api.ukuapi88.com/api.php/provide/vod` |

## 3. 未入选 / 失效候选源诊断明细（Top 80）

| 名称 | 状态 | 质量分 | L1 | L2搜索 | L3流校验 | 连续失败 | 接口地址 |
|---|---|---:|---|---|---|---|---|
| iKun资源 | 已撤回 | 75 | OK(167ms) | 3/3 | play_RemoteDisconnected | 5 | `https://ikunzyapi.com/api.php/provide/vod` |
| IK | 已撤回 | 75 | OK(150ms) | 3/3 | play_RemoteDisconnected | 5 | `https://ikunzyapi.com/api.php/provide/vod/from/ikm3u8` |
| 爱坤影视 | 已撤回 | 75 | OK(255ms) | 3/3 | play_RemoteDisconnected | 5 | `https://ikunzyapi.com/api.php/provide/vod/from/ikm3u8/at/json` |
| 光速资源 | 已撤回 | 63 | OK(147ms) | 2/3 | play_RemoteDisconnected | 3 | `http://api.guangsuapi.com/api.php/provide/vod/from/gsm3u8` |
| TV-新浪资源 | 已撤回 | 63 | OK(107ms) | 2/3 | play_RemoteDisconnected | 3 | `http://api.xinlangapi.com/xinlangapi.php/provide/vod` |
| 光速资源 | 已撤回 | 63 | OK(181ms) | 2/3 | play_RemoteDisconnected | 3 | `https://api.guangsuapi.com/api.php/provide/vod` |
| ext | 已撤回 | 63 | OK(60ms) | 2/3 | play_RemoteDisconnected | 3 | `https://api.guangsuapi.com/api.php/provide/vod/from/gsm3u8` |
| 新浪资源 | 已撤回 | 63 | OK(201ms) | 2/3 | play_RemoteDisconnected | 3 | `https://api.xinlangapi.com/xinlangapi.php/provide/vod` |
| 火狐采集 | 已撤回 | 63 | OK(318ms) | 2/3 | play_RemoteDisconnected | 3 | `https://hhzyapi.com/api.php/provide/vod` |
| 虎牙资源站 | 已撤回 | 63 | OK(295ms) | 2/3 | play_RemoteDisconnected | 3 | `https://huyazy.net/api.php/provide/vod` |
| 极速采集 | 未达标 | 63 | OK(165ms) | 2/3 | play_RemoteDisconnected | 1 | `https://jszyapi.com/api.php/provide/vod` |
| ext | 未达标 | 63 | OK(378ms) | 2/3 | play_RemoteDisconnected | 1 | `https://jszyapi.com/api.php/provide/vod/from/jsm3u8` |
| 金鹰云播 | 已撤回 | 63 | OK(131ms) | 2/3 | not_m3u8(bad_ct:text/html) | 16 | `https://jyzyapi.com/provide/vod/from/jinyingyun/at/json` |
| ext | 已撤回 | 63 | OK(465ms) | 2/3 | play_RemoteDisconnected | 3 | `https://subocaiji.com/api.php/provide/vod/from/subm3u8` |
| 虎牙资源 | 已撤回 | 63 | OK(121ms) | 2/3 | play_RemoteDisconnected | 3 | `https://www.huyaapi.com/api.php/provide/vod` |
| 虎牙资源 | 已撤回 | 63 | OK(106ms) | 2/3 | play_RemoteDisconnected | 3 | `https://www.huyaapi.com/api.php/provide/vod/at/json` |
| 虎牙采集 | 已撤回 | 63 | OK(136ms) | 2/3 | play_RemoteDisconnected | 3 | `https://www.huyaapi.com/api.php/provide/vod/from/hym3u8` |
| ext | 已撤回 | 58 | OK(653ms) | 2/3 | play_RemoteDisconnected | 3 | `https://api.xinlangapi.com/xinlangapi.php/provide/vod/from/xlm3u8` |
| 豪华资源 | 已撤回 | 58 | OK(751ms) | 2/3 | play_RemoteDisconnected | 3 | `https://haohuazy.com/api.php/provide/vod` |
| ext | 已撤回 | 58 | OK(640ms) | 2/3 | play_RemoteDisconnected | 3 | `https://hhzyapi.com/api.php/provide/vod/from/hhm3u8` |
| 豪华采集 | 已撤回 | 58 | OK(623ms) | 2/3 | play_RemoteDisconnected | 3 | `https://hhzyapi.com/api.php/provide/vod/from/hhm3u8/at/json` |
| 速播资源 | 已撤回 | 58 | OK(678ms) | 2/3 | play_RemoteDisconnected | 3 | `https://subocaiji.com/api.php/provide/vod` |
| 速播采集 | 已撤回 | 58 | OK(871ms) | 2/3 | play_RemoteDisconnected | 3 | `https://subocj.com/api.php/provide/vod` |
| 速播资源站 | 已撤回 | 58 | OK(687ms) | 2/3 | play_RemoteDisconnected | 3 | `https://www.suboziyuan.net/api.php/provide/vod` |
| 建安资源站 | 未达标 | 40 | OK(391ms) | 0/3 | fake_unfiltered_search | 1 | `http://154.219.117.232:9981/jacloudapi.php/provide/vod` |
| sdzyapi.com | 未达标 | 40 | OK(212ms) | 0/3 | search_non_json | 1 | `http://sdzyapi.com/api.php/provide/vod` |
| 牛牛资源 | 已撤回 | 40 | OK(218ms) | 0/3 | search_non_json | 26 | `https://api.niuniuzy.me/api.php/provide/vod` |
| OK资源 | 未达标 | 40 | OK(260ms) | 0/3 | search_non_json | 1 | `https://api.okzyw.net/api.php/provide/vod` |
| 无水印资源网采集接口 | 未达标 | 40 | OK(300ms) | 0/3 | search_non_json | 1 | `https://api.wsyzy.net/api.php/provide/vod` |
| wujinapi无尽 | 已撤回 | 40 | OK(216ms) | 0/3 | fake_unfiltered_search | 4 | `https://api.wujinapi.cc/api.php/provide/vod` |
| 无尽影视 | 已撤回 | 40 | OK(250ms) | 0/3 | fake_unfiltered_search | 4 | `https://api.wujinapi.com/api.php/provide/vod` |
| 无尽资源me | 已撤回 | 40 | OK(130ms) | 0/3 | fake_unfiltered_search | 4 | `https://api.wujinapi.me/api.php/provide/vod` |
| 无尽资源3 | 已撤回 | 40 | OK(220ms) | 0/3 | fake_unfiltered_search | 4 | `https://api.wujinapi.net/api.php/provide/vod` |
| 快车资源 | 已撤回 | 40 | OK(293ms) | 0/3 | search_non_json | 26 | `https://caiji.kuaichezy.org/api.php/provide/vod` |
| 鸭鸭资源 | 未达标 | 40 | OK(296ms) | 0/3 | search_non_json | 1 | `https://cj.yayazy.net/api.php/provide/vod` |
| 樱花动漫 | 已撤回 | 40 | OK(459ms) | 0/3 | search_HTTP403 | 26 | `https://m3u8.apiyhzy.com/api.php/provide/vod` |
| 闪电资源 | 未达标 | 40 | OK(261ms) | 0/3 | search_non_json | 1 | `https://sdzyapi.com/api.php/provide/vod` |
| 索尼采集 | 已撤回 | 40 | OK(139ms) | 0/3 | search_non_json | 27 | `https://suoniapi.com/api.php/provide/vod` |
| 索尼资源 | 未达标 | 40 | OK(290ms) | 0/3 | search_non_json | 1 | `https://suoniapi.com/api.php/provide/vod/from/snm3u8` |
| 索尼采集站 | 未达标 | 40 | OK(255ms) | 0/3 | search_non_json | 1 | `https://suonizy.net/api.php/provide/vod` |
| 天涯影视 | 未达标 | 40 | OK(271ms) | 0/3 | search_non_json | 1 | `https://tyyszy.com/api.php/provide/vod` |
| 天涯影视 | 未达标 | 40 | OK(273ms) | 0/3 | search_non_json | 1 | `https://tyyszyapi.com/api.php/provide/vod` |
| 闪电资源 | 已撤回 | 40 | OK(278ms) | 0/3 | search_non_json | 26 | `https://xsd.sdzyapi.com/api.php/provide/vod` |
| 1080资源库 | 未达标 | 35 | OK(587ms) | 0/3 | fake_unfiltered_search | 1 | `https://api.1080zyku.com/inc/api_mac10.php` |
| 茅台资源 | 未达标 | 35 | OK(1109ms) | 0/3 | code=1002 | 1 | `https://caiji.maotaizy.cc/api.php/provide/vod` |
| 茅台资源站 | 未达标 | 35 | OK(1040ms) | 0/3 | code=1002 | 1 | `https://mtzy5.com/api.php/provide/vod` |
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
| 小胡资源 | 已撤回 | 0 | FAIL | 0/3 | not_run | 27 | `http://c.xiaohu.icu/api.php/provide/vod` |
| 小胡资源 | 未达标 | 0 | FAIL | 0/3 | not_run | 1 | `http://c.小胡.icu/api.php/provide/vod` |
| caiji.kuyun98.com | 未达标 | 0 | FAIL | 0/3 | not_run | 1 | `http://caiji.kuyun98.com/inc/apidown.php` |
| 秒播资源 | 未达标 | 0 | FAIL | 0/3 | not_run | 1 | `http://caiji.mb77.vip/inc/api.php` |
| caiji.nxflv.com | 未达标 | 0 | FAIL | 0/3 | not_run | 1 | `http://caiji.nxflv.com/api.php/provide/vod` |
| 209 资源 | 未达标 | 0 | FAIL | 0/3 | not_run | 1 | `http://cj.1156zy.com/inc/api.php` |
