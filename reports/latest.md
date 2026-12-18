# LibreTV 点播源猎手（仿 lx-hunter v2.1）检测报告

- **生成时间 (UTC)**：`2026-12-18T01:39:03.409703+00:00`
- **候选池总数**：`377`（L1 目录通过 `99` / L2 真实搜索通过 `67` / L3 播放流通过 `35`）
- **本次输出有效订阅源**：`49` 个（按质量分降序，上限 100）
- **搜索测试词**：`我的有罪之人、向往的冒险、凡人`
- **上游发现统计**：Feeds 成功 `32/32`（提取 `1214` 条，哈希去重跳过 `0`）；GitHub 仓库扫描 `12` 个（状态 `ok`，抓取文件 `65` 个，提取 `430` 条）

## 1. 状态变动摘要（连续 3 轮失败宽限机制）

- **新增入库**：`0` 个（无）
- **宽限保留（单次抖动未满 3 轮）**：`3` 个（非凡采集(streak=1)、非凡资源(streak=1)、麒麟资源(streak=1)）
- **连续失败满 3 轮自动撤回**：`18` 个（火狐采集、虎牙资源站、豪华资源、豪华采集、速播采集、速播资源站、新浪资源、光速资源、虎牙采集、速播资源、虎牙资源、虎牙资源、光速资源、TV-新浪资源、ext、ext、ext、ext）

## 2. 当前订阅有效源列表（按质量分排序）

| 排名 | 名称 | 质量分 | L1延迟 | L2搜索命中 | L3流校验 | 连续失败 | 接口地址 |
|---:|---|---:|---:|---:|---|---:|---|
| 1 | iKun资源 | 100 | 177ms | 3/3 | m3u8+ts_0x47 | 0 | `https://ikunzyapi.com/api.php/provide/vod` |
| 2 | IK | 100 | 223ms | 3/3 | m3u8+ts_0x47 | 0 | `https://ikunzyapi.com/api.php/provide/vod/from/ikm3u8` |
| 3 | 360资源站 | 100 | 328ms | 3/3 | m3u8+aes_seg(16384B) | 0 | `https://360zyzz.com/api.php/provide/vod` |
| 4 | 爱坤影视 | 100 | 330ms | 3/3 | m3u8+ts_0x47 | 0 | `https://ikunzyapi.com/api.php/provide/vod/from/ikm3u8/at/json` |
| 5 | 魔都动漫 | 100 | 359ms | 3/3 | m3u8+ts_0x47 | 0 | `https://caiji.moduapi.cc/api.php/provide/vod` |
| 6 | 魔都资源 | 95 | 752ms | 3/3 | m3u8+ts_0x47 | 0 | `https://www.mdzyapi.com/api.php/provide/vod` |
| 7 | 如意资源 | 95 | 823ms | 3/3 | m3u8+ts_0x47 | 0 | `http://cj.rycjapi.com/api.php/provide/vod` |
| 8 | 360采集 | 95 | 899ms | 3/3 | m3u8+aes_seg(16384B) | 0 | `https://360zy.com/api.php/provide/vod` |
| 9 | 魔都影视 | 95 | 911ms | 3/3 | m3u8+ts_0x47 | 0 | `https://www.moduzy.com/api.php/provide/vod` |
| 10 | 爱奇艺资源 | 90 | 1346ms | 3/3 | m3u8+jpg_ts_disguise | 0 | `https://iqiyizyapi.com/api.php/provide/vod` |
| 11 | 如意资源 | 90 | 1553ms | 3/3 | m3u8+ts_0x47 | 0 | `https://cj.rycjapi.com/api.php/provide/vod` |
| 12 | iqiyi资源 | 90 | 1559ms | 3/3 | m3u8+jpg_ts_disguise | 0 | `https://www.iqiyizyapi.com/api.php/provide/vod` |
| 13 | 金鹰影视 | 88 | 85ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://jyzyapi.com/provide/vod` |
| 14 | 金鹰M3U8 | 88 | 104ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `http://jyzyapi.com/provide/vod/from/jinyingm3u8` |
| 15 | 金鹰资源 | 88 | 111ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://jyzyapi.com/api.php/provide/vod` |
| 16 | ext | 88 | 130ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://www.hongniuzy2.com/api.php/provide/vod/from/hnm3u8` |
| 17 | 金鹰资源3 | 88 | 143ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://jyzyapi.com/provide/vod/from/jinyingm3u8/at/json` |
| 18 | 红牛采集 | 88 | 178ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://www.hongniuzy2.com/api.php/provide/vod` |
| 19 | 红牛M3U8 | 88 | 221ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `http://hongniuzy2.com/api.php/provide/vod/from/hnm3u8` |
| 20 | 金鹰HTTP | 88 | 243ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `http://jinyingzy.com/provide/vod` |
| 21 | 无广非凡线 | 88 | 273ms | 2/3 | m3u8+ts_0x47 | 0 | `https://yonghu.ffzyapi8.com/api.php/provide/vod/from/ffm3u8/at/json` |
| 22 | 红牛资源3 | 88 | 279ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://www.hongniuzy3.com/api.php/provide/vod` |
| 23 | 金鹰点播 | 88 | 282ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://jinyingzy.com/api.php/provide/vod` |
| 24 | 红牛资源站 | 88 | 333ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `http://hongniuzy2.com/api.php/provide/vod` |
| 25 | 樱花资源 | 88 | 433ms | 2/3 | m3u8+ts_0x47 | 0 | `https://yhzy.cc/api.php/provide/vod` |
| 26 | 非凡资源HTTPS | 83 | 562ms | 2/3 | m3u8+ts_0x47 | 0 | `https://ffzy5.tv/api.php/provide/vod` |
| 27 | 非凡二月红 | 83 | 647ms | 2/3 | m3u8+ts_0x47 | 0 | `http://ffzy5.tv/api.php/provide/vod` |
| 28 | 猫眼资源top | 83 | 723ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://api.maoyanapi.top/api.php/provide/vod` |
| 29 | 非凡影视 | 83 | 741ms | 2/3 | m3u8+ts_0x47 | 0 | `https://cj.ffzyapi.com/api.php/provide/vod` |
| 30 | 猫眼资源com | 83 | 804ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://maoyanzy.com/api.php/provide/vod` |
| 31 | 非凡资源 | 78 | 1212ms | 2/3 | m3u8+ts_0x47 | 0 | `http://cj.ffzyapi.com/api.php/provide/vod` |
| 32 | 非凡API | 78 | 1823ms | 2/3 | m3u8+ts_0x47 | 0 | `https://api.ffzyapi.com/api.php/provide/vod` |
| 33 | 大众资源 | 77 | 230ms | 1/3 | m3u8+aes_seg(16384B) | 0 | `https://cdn.dzzyapi.com/api.php/provide/vod` |
| 34 | 淘片资源mc10 | 77 | 425ms | 1/3 | m3u8+ts_0x47 | 0 | `https://taopianapi.com/cjapi/mc10/vod/json.html` |
| 35 | 电影天堂 | 75 | 409ms | 3/3 | play_HTTP403 | 0 | `http://caiji.dyttzyapi.com/api.php/provide/vod` |
| 36 | 天堂资源 | 75 | 439ms | 3/3 | play_HTTP403 | 0 | `https://api.dyttcj.com/api.php/provide/vod` |
| 37 | 高清2K | 75 | 500ms | 3/3 | play_HTTP403 | 0 | `https://api.1080zyku.com/inc/apijson.php` |
| 38 | 淘片资源mc | 72 | 609ms | 1/3 | m3u8+ts_0x47 | 0 | `https://taopianapi.com/cjapi/mc/vod/json.html` |
| 39 | 优质资源 | 70 | 667ms | 3/3 | play_HTTP403 | 0 | `https://api.yyzy-tv.vip/inc/apijson.php` |
| 40 | 优质资源 | 70 | 671ms | 3/3 | play_HTTP403 | 0 | `https://api.yzzy-api.com/inc/apijson.php` |
| 41 | 艾旦影视 | 70 | 692ms | 3/3 | play_HTTP403 | 0 | `http://lovedan.net/api.php/provide/vod` |
| 42 | 艾旦影视 | 70 | 850ms | 3/3 | play_HTTP403 | 0 | `https://lovedan.net/api.php/provide/vod` |
| 43 | 巨量资源 | 65 | 1650ms | 3/3 | play_HTTP403 | 0 | `https://api.juliang.live/api/provide/vod` |
| 44 | U酷影视 | 63 | 177ms | 2/3 | play_HTTP403 | 0 | `https://api.ukuapi88.com/api.php/provide/vod` |
| 45 | 百度采集 | 63 | 303ms | 2/3 | play_HTTP403 | 0 | `https://api.apibdzy.com/api.php/provide/vod` |
| 46 | U酷资源 | 63 | 417ms | 2/3 | play_HTTP403 | 0 | `https://api.ukuapi.com/api.php/provide/vod` |
| 47 | 非凡采集 | 10 | 0ms | 0/3 | not_run | 1 | `http://ffzy.tv/api.php/provide/vod` |
| 48 | 非凡资源 | 10 | 0ms | 0/3 | not_run | 1 | `http://ffzy1.tv/api.php/provide/vod` |
| 49 | 麒麟资源 | 10 | 0ms | 0/3 | not_run | 1 | `https://www.qlys.cc/api.php/provide/vod` |

## 3. 未入选 / 失效候选源诊断明细（Top 80）

| 名称 | 状态 | 质量分 | L1 | L2搜索 | L3流校验 | 连续失败 | 接口地址 |
|---|---|---:|---|---|---|---|---|
| 光速资源 | 已撤回 | 63 | OK(266ms) | 2/3 | play_RemoteDisconnected | 3 | `http://api.guangsuapi.com/api.php/provide/vod/from/gsm3u8` |
| TV-新浪资源 | 已撤回 | 63 | OK(243ms) | 2/3 | play_RemoteDisconnected | 3 | `http://api.xinlangapi.com/xinlangapi.php/provide/vod` |
| 光速资源 | 已撤回 | 63 | OK(162ms) | 2/3 | play_RemoteDisconnected | 3 | `https://api.guangsuapi.com/api.php/provide/vod` |
| ext | 已撤回 | 63 | OK(43ms) | 2/3 | play_RemoteDisconnected | 3 | `https://api.guangsuapi.com/api.php/provide/vod/from/gsm3u8` |
| 新浪资源 | 已撤回 | 63 | OK(258ms) | 2/3 | play_RemoteDisconnected | 3 | `https://api.xinlangapi.com/xinlangapi.php/provide/vod` |
| 火狐采集 | 已撤回 | 63 | OK(366ms) | 2/3 | play_RemoteDisconnected | 3 | `https://hhzyapi.com/api.php/provide/vod` |
| ext | 已撤回 | 63 | OK(292ms) | 2/3 | play_RemoteDisconnected | 3 | `https://hhzyapi.com/api.php/provide/vod/from/hhm3u8` |
| 豪华采集 | 已撤回 | 63 | OK(277ms) | 2/3 | play_RemoteDisconnected | 3 | `https://hhzyapi.com/api.php/provide/vod/from/hhm3u8/at/json` |
| 虎牙资源站 | 已撤回 | 63 | OK(347ms) | 2/3 | play_RemoteDisconnected | 3 | `https://huyazy.net/api.php/provide/vod` |
| 极速采集 | 未达标 | 63 | OK(112ms) | 2/3 | play_RemoteDisconnected | 2 | `https://jszyapi.com/api.php/provide/vod` |
| ext | 未达标 | 63 | OK(420ms) | 2/3 | play_RemoteDisconnected | 2 | `https://jszyapi.com/api.php/provide/vod/from/jsm3u8` |
| 金鹰云播 | 已撤回 | 63 | OK(59ms) | 2/3 | not_m3u8(bad_ct:text/html) | 9 | `https://jyzyapi.com/provide/vod/from/jinyingyun/at/json` |
| ext | 已撤回 | 63 | OK(494ms) | 2/3 | play_RemoteDisconnected | 3 | `https://subocaiji.com/api.php/provide/vod/from/subm3u8` |
| 虎牙资源 | 已撤回 | 63 | OK(144ms) | 2/3 | play_RemoteDisconnected | 3 | `https://www.huyaapi.com/api.php/provide/vod` |
| 虎牙采集 | 已撤回 | 63 | OK(187ms) | 2/3 | play_RemoteDisconnected | 3 | `https://www.huyaapi.com/api.php/provide/vod/from/hym3u8` |
| ext | 已撤回 | 58 | OK(625ms) | 2/3 | play_RemoteDisconnected | 3 | `https://api.xinlangapi.com/xinlangapi.php/provide/vod/from/xlm3u8` |
| 豪华资源 | 已撤回 | 58 | OK(763ms) | 2/3 | play_RemoteDisconnected | 3 | `https://haohuazy.com/api.php/provide/vod` |
| 速播资源 | 已撤回 | 58 | OK(679ms) | 2/3 | play_RemoteDisconnected | 3 | `https://subocaiji.com/api.php/provide/vod` |
| 速播采集 | 已撤回 | 58 | OK(924ms) | 2/3 | play_RemoteDisconnected | 3 | `https://subocj.com/api.php/provide/vod` |
| 虎牙资源 | 已撤回 | 58 | OK(568ms) | 2/3 | play_RemoteDisconnected | 3 | `https://www.huyaapi.com/api.php/provide/vod/at/json` |
| 速播资源站 | 已撤回 | 58 | OK(722ms) | 2/3 | play_RemoteDisconnected | 3 | `https://www.suboziyuan.net/api.php/provide/vod` |
| 建安资源站 | 未达标 | 40 | OK(448ms) | 0/3 | fake_unfiltered_search | 2 | `http://154.219.117.232:9981/jacloudapi.php/provide/vod` |
| sdzyapi.com | 未达标 | 40 | OK(242ms) | 0/3 | search_non_json | 2 | `http://sdzyapi.com/api.php/provide/vod` |
| 最大资源站 | 未达标 | 40 | OK(251ms) | 0/3 | fake_unfiltered_search | 2 | `http://zuidazy.me/api.php/provide/vod` |
| 牛牛资源 | 已撤回 | 40 | OK(309ms) | 0/3 | search_non_json | 19 | `https://api.niuniuzy.me/api.php/provide/vod` |
| OK资源 | 未达标 | 40 | OK(289ms) | 0/3 | search_non_json | 2 | `https://api.okzyw.net/api.php/provide/vod` |
| 无水印资源网采集接口 | 未达标 | 40 | OK(312ms) | 0/3 | search_non_json | 2 | `https://api.wsyzy.net/api.php/provide/vod` |
| 无尽影视 | 已撤回 | 40 | OK(252ms) | 0/3 | fake_unfiltered_search | 8 | `https://api.wujinapi.com/api.php/provide/vod` |
| 无尽资源me | 已撤回 | 40 | OK(121ms) | 0/3 | fake_unfiltered_search | 7 | `https://api.wujinapi.me/api.php/provide/vod` |
| 最大资源 | 未达标 | 40 | OK(105ms) | 0/3 | fake_unfiltered_search | 2 | `https://api.zuidapi.com/api.php/provide/vod` |
| 快车资源 | 已撤回 | 40 | OK(401ms) | 0/3 | search_non_json | 19 | `https://caiji.kuaichezy.org/api.php/provide/vod` |
| 鸭鸭资源 | 未达标 | 40 | OK(313ms) | 0/3 | search_non_json | 2 | `https://cj.yayazy.net/api.php/provide/vod` |
| 闪电资源 | 未达标 | 40 | OK(281ms) | 0/3 | search_non_json | 2 | `https://sdzyapi.com/api.php/provide/vod` |
| 索尼采集 | 已撤回 | 40 | OK(312ms) | 0/3 | search_non_json | 20 | `https://suoniapi.com/api.php/provide/vod` |
| 索尼资源 | 未达标 | 40 | OK(40ms) | 0/3 | search_non_json | 2 | `https://suoniapi.com/api.php/provide/vod/from/snm3u8` |
| 索尼采集站 | 未达标 | 40 | OK(246ms) | 0/3 | search_non_json | 2 | `https://suonizy.net/api.php/provide/vod` |
| 天涯影视 | 未达标 | 40 | OK(187ms) | 0/3 | search_non_json | 2 | `https://tyyszy.com/api.php/provide/vod` |
| 天涯影视 | 未达标 | 40 | OK(240ms) | 0/3 | search_non_json | 2 | `https://tyyszyapi.com/api.php/provide/vod` |
| 闪电资源 | 已撤回 | 40 | OK(258ms) | 0/3 | search_non_json | 19 | `https://xsd.sdzyapi.com/api.php/provide/vod` |
| 最大点播 | 未达标 | 40 | OK(197ms) | 0/3 | fake_unfiltered_search | 2 | `https://zuidazy.me/api.php/provide/vod` |
| 1080资源库 | 未达标 | 35 | OK(595ms) | 0/3 | fake_unfiltered_search | 2 | `https://api.1080zyku.com/inc/api_mac10.php` |
| 樱花动漫 | 已撤回 | 35 | OK(566ms) | 0/3 | search_HTTP403 | 19 | `https://m3u8.apiyhzy.com/api.php/provide/vod` |
| 茅台资源站 | 未达标 | 35 | OK(996ms) | 0/3 | code=1002 | 2 | `https://mtzy5.com/api.php/provide/vod` |
| 茅台资源 | 未达标 | 30 | OK(1232ms) | 0/3 | code=1002 | 2 | `https://caiji.maotaizy.cc/api.php/provide/vod` |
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
| 小胡资源 | 已撤回 | 0 | FAIL | 0/3 | not_run | 20 | `http://c.xiaohu.icu/api.php/provide/vod` |
| 小胡资源 | 未达标 | 0 | FAIL | 0/3 | not_run | 2 | `http://c.小胡.icu/api.php/provide/vod` |
| caiji.kuyun98.com | 未达标 | 0 | FAIL | 0/3 | not_run | 2 | `http://caiji.kuyun98.com/inc/apidown.php` |
| 秒播资源 | 未达标 | 0 | FAIL | 0/3 | not_run | 2 | `http://caiji.mb77.vip/inc/api.php` |
| caiji.nxflv.com | 未达标 | 0 | FAIL | 0/3 | not_run | 2 | `http://caiji.nxflv.com/api.php/provide/vod` |
| 209 资源 | 未达标 | 0 | FAIL | 0/3 | not_run | 2 | `http://cj.1156zy.com/inc/api.php` |
| 33uu资源 | 未达标 | 0 | FAIL | 0/3 | not_run | 2 | `http://cj.1156zy.net/inc/api.php` |
| 123 资源 | 未达标 | 0 | FAIL | 0/3 | not_run | 2 | `http://cj.123ku2.com:12315/inc/api.php` |
