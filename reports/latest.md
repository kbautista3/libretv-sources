# LibreTV 点播源猎手（仿 lx-hunter v2.1）检测报告

- **生成时间 (UTC)**：`2026-12-19T01:30:26.807787+00:00`
- **候选池总数**：`382`（L1 目录通过 `94` / L2 真实搜索通过 `65` / L3 播放流通过 `35`）
- **本次输出有效订阅源**：`49` 个（按质量分降序，上限 100）
- **搜索测试词**：`我的有罪之人、向往的冒险、凡人`
- **上游发现统计**：Feeds 成功 `32/32`（提取 `1218` 条，哈希去重跳过 `0`）；GitHub 仓库扫描 `12` 个（状态 `ok`，抓取文件 `65` 个，提取 `435` 条）

## 1. 状态变动摘要（连续 3 轮失败宽限机制）

- **新增入库**：`0` 个（无）
- **宽限保留（单次抖动未满 3 轮）**：`5` 个（猫眼资源top(streak=1)、猫眼资源com(streak=1)、艾旦影视(streak=1)、艾旦影视(streak=1)、麒麟资源(streak=2)）
- **连续失败满 3 轮自动撤回**：`0` 个（无）

## 2. 当前订阅有效源列表（按质量分排序）

| 排名 | 名称 | 质量分 | L1延迟 | L2搜索命中 | L3流校验 | 连续失败 | 接口地址 |
|---:|---|---:|---:|---:|---|---:|---|
| 1 | 360资源站 | 100 | 211ms | 3/3 | m3u8+aes_seg(16384B) | 0 | `https://360zyzz.com/api.php/provide/vod` |
| 2 | 优质资源 | 100 | 500ms | 3/3 | m3u8+ts_0x47 | 0 | `https://api.yyzy-tv.vip/inc/apijson.php` |
| 3 | 如意资源 | 95 | 530ms | 3/3 | m3u8+ts_0x47 | 0 | `http://cj.rycjapi.com/api.php/provide/vod` |
| 4 | 优质资源 | 95 | 572ms | 3/3 | m3u8+ts_0x47 | 0 | `https://api.yzzy-api.com/inc/apijson.php` |
| 5 | 魔都动漫 | 95 | 585ms | 3/3 | m3u8+ts_0x47 | 0 | `https://caiji.moduapi.cc/api.php/provide/vod` |
| 6 | 魔都资源 | 95 | 586ms | 3/3 | m3u8+ts_0x47 | 0 | `https://www.mdzyapi.com/api.php/provide/vod` |
| 7 | 魔都影视 | 95 | 688ms | 3/3 | m3u8+ts_0x47 | 0 | `https://www.moduzy.com/api.php/provide/vod` |
| 8 | 360采集 | 95 | 991ms | 3/3 | m3u8+aes_seg(16384B) | 0 | `https://360zy.com/api.php/provide/vod` |
| 9 | 爱奇艺资源 | 95 | 1090ms | 3/3 | m3u8+jpg_ts_disguise | 0 | `https://iqiyizyapi.com/api.php/provide/vod` |
| 10 | iqiyi资源 | 90 | 1295ms | 3/3 | m3u8+jpg_ts_disguise | 0 | `https://www.iqiyizyapi.com/api.php/provide/vod` |
| 11 | 高清2K | 90 | 1355ms | 3/3 | m3u8+ts_0x47 | 0 | `https://api.1080zyku.com/inc/apijson.php` |
| 12 | 如意资源 | 90 | 1843ms | 3/3 | m3u8+ts_0x47 | 0 | `https://cj.rycjapi.com/api.php/provide/vod` |
| 13 | 金鹰资源3 | 88 | 44ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://jyzyapi.com/provide/vod/from/jinyingm3u8/at/json` |
| 14 | 金鹰M3U8 | 88 | 65ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `http://jyzyapi.com/provide/vod/from/jinyingm3u8` |
| 15 | 金鹰资源 | 88 | 82ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://jyzyapi.com/api.php/provide/vod` |
| 16 | 非凡资源 | 88 | 118ms | 2/3 | m3u8+ts_0x47 | 0 | `http://ffzy1.tv/api.php/provide/vod` |
| 17 | 红牛采集 | 88 | 121ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://www.hongniuzy2.com/api.php/provide/vod` |
| 18 | 非凡影视 | 88 | 125ms | 2/3 | m3u8+ts_0x47 | 0 | `https://cj.ffzyapi.com/api.php/provide/vod` |
| 19 | 非凡采集 | 88 | 131ms | 2/3 | m3u8+ts_0x47 | 0 | `http://ffzy.tv/api.php/provide/vod` |
| 20 | ext | 88 | 131ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://www.hongniuzy2.com/api.php/provide/vod/from/hnm3u8` |
| 21 | 金鹰影视 | 88 | 137ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://jyzyapi.com/provide/vod` |
| 22 | 无广非凡线 | 88 | 138ms | 2/3 | m3u8+ts_0x47 | 0 | `https://yonghu.ffzyapi8.com/api.php/provide/vod/from/ffm3u8/at/json` |
| 23 | 金鹰HTTP | 88 | 174ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `http://jinyingzy.com/provide/vod` |
| 24 | 红牛资源3 | 88 | 201ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://www.hongniuzy3.com/api.php/provide/vod` |
| 25 | 红牛资源站 | 88 | 243ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `http://hongniuzy2.com/api.php/provide/vod` |
| 26 | 红牛M3U8 | 88 | 255ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `http://hongniuzy2.com/api.php/provide/vod/from/hnm3u8` |
| 27 | 樱花资源 | 88 | 305ms | 2/3 | m3u8+ts_0x47 | 0 | `https://yhzy.cc/api.php/provide/vod` |
| 28 | 金鹰点播 | 83 | 526ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://jinyingzy.com/api.php/provide/vod` |
| 29 | 非凡二月红 | 83 | 556ms | 2/3 | m3u8+ts_0x47 | 0 | `http://ffzy5.tv/api.php/provide/vod` |
| 30 | 非凡资源HTTPS | 83 | 746ms | 2/3 | m3u8+ts_0x47 | 0 | `https://ffzy5.tv/api.php/provide/vod` |
| 31 | 非凡API | 78 | 1397ms | 2/3 | m3u8+ts_0x47 | 0 | `https://api.ffzyapi.com/api.php/provide/vod` |
| 32 | 非凡资源 | 78 | 1398ms | 2/3 | m3u8+ts_0x47 | 0 | `http://cj.ffzyapi.com/api.php/provide/vod` |
| 33 | 大众资源 | 77 | 142ms | 1/3 | m3u8+aes_seg(16384B) | 0 | `https://cdn.dzzyapi.com/api.php/provide/vod` |
| 34 | 淘片资源mc10 | 77 | 215ms | 1/3 | m3u8+ts_0x47 | 0 | `https://taopianapi.com/cjapi/mc10/vod/json.html` |
| 35 | 淘片资源mc | 77 | 248ms | 1/3 | m3u8+ts_0x47 | 0 | `https://taopianapi.com/cjapi/mc/vod/json.html` |
| 36 | IK | 75 | 132ms | 3/3 | play_HTTP500 | 0 | `https://ikunzyapi.com/api.php/provide/vod/from/ikm3u8` |
| 37 | iKun资源 | 75 | 140ms | 3/3 | play_HTTP500 | 0 | `https://ikunzyapi.com/api.php/provide/vod` |
| 38 | 爱坤影视 | 75 | 217ms | 3/3 | play_HTTP500 | 0 | `https://ikunzyapi.com/api.php/provide/vod/from/ikm3u8/at/json` |
| 39 | 电影天堂 | 75 | 227ms | 3/3 | play_HTTP403 | 0 | `http://caiji.dyttzyapi.com/api.php/provide/vod` |
| 40 | 天堂资源 | 75 | 276ms | 3/3 | play_HTTP403 | 0 | `https://api.dyttcj.com/api.php/provide/vod` |
| 41 | 巨量资源 | 70 | 1149ms | 3/3 | play_HTTP403 | 0 | `https://api.juliang.live/api/provide/vod` |
| 42 | U酷资源 | 63 | 158ms | 2/3 | play_HTTP403 | 0 | `https://api.ukuapi.com/api.php/provide/vod` |
| 43 | 百度采集 | 63 | 217ms | 2/3 | play_HTTP403 | 0 | `https://api.apibdzy.com/api.php/provide/vod` |
| 44 | U酷影视 | 63 | 230ms | 2/3 | play_HTTP403 | 0 | `https://api.ukuapi88.com/api.php/provide/vod` |
| 45 | 艾旦影视 | 10 | 0ms | 0/3 | not_run | 1 | `http://lovedan.net/api.php/provide/vod` |
| 46 | 猫眼资源top | 10 | 0ms | 0/3 | not_run | 1 | `https://api.maoyanapi.top/api.php/provide/vod` |
| 47 | 艾旦影视 | 10 | 0ms | 0/3 | not_run | 1 | `https://lovedan.net/api.php/provide/vod` |
| 48 | 猫眼资源com | 10 | 0ms | 0/3 | not_run | 1 | `https://maoyanzy.com/api.php/provide/vod` |
| 49 | 麒麟资源 | 10 | 0ms | 0/3 | not_run | 2 | `https://www.qlys.cc/api.php/provide/vod` |

## 3. 未入选 / 失效候选源诊断明细（Top 80）

| 名称 | 状态 | 质量分 | L1 | L2搜索 | L3流校验 | 连续失败 | 接口地址 |
|---|---|---:|---|---|---|---|---|
| 光速资源 | 已撤回 | 63 | OK(105ms) | 2/3 | play_RemoteDisconnected | 4 | `http://api.guangsuapi.com/api.php/provide/vod/from/gsm3u8` |
| TV-新浪资源 | 已撤回 | 63 | OK(164ms) | 2/3 | play_RemoteDisconnected | 4 | `http://api.xinlangapi.com/xinlangapi.php/provide/vod` |
| 光速资源 | 已撤回 | 63 | OK(155ms) | 2/3 | play_RemoteDisconnected | 4 | `https://api.guangsuapi.com/api.php/provide/vod` |
| ext | 已撤回 | 63 | OK(34ms) | 2/3 | play_RemoteDisconnected | 4 | `https://api.guangsuapi.com/api.php/provide/vod/from/gsm3u8` |
| 新浪资源 | 已撤回 | 63 | OK(308ms) | 2/3 | play_RemoteDisconnected | 4 | `https://api.xinlangapi.com/xinlangapi.php/provide/vod` |
| 火狐采集 | 已撤回 | 63 | OK(271ms) | 2/3 | play_RemoteDisconnected | 4 | `https://hhzyapi.com/api.php/provide/vod` |
| ext | 已撤回 | 63 | OK(233ms) | 2/3 | play_RemoteDisconnected | 4 | `https://hhzyapi.com/api.php/provide/vod/from/hhm3u8` |
| 豪华采集 | 已撤回 | 63 | OK(228ms) | 2/3 | play_RemoteDisconnected | 4 | `https://hhzyapi.com/api.php/provide/vod/from/hhm3u8/at/json` |
| 虎牙资源站 | 已撤回 | 63 | OK(197ms) | 2/3 | play_RemoteDisconnected | 4 | `https://huyazy.net/api.php/provide/vod` |
| 极速采集 | 已撤回 | 63 | OK(138ms) | 2/3 | play_RemoteDisconnected | 3 | `https://jszyapi.com/api.php/provide/vod` |
| ext | 已撤回 | 63 | OK(417ms) | 2/3 | play_RemoteDisconnected | 3 | `https://jszyapi.com/api.php/provide/vod/from/jsm3u8` |
| 金鹰云播 | 已撤回 | 63 | OK(99ms) | 2/3 | not_m3u8(bad_ct:text/html) | 10 | `https://jyzyapi.com/provide/vod/from/jinyingyun/at/json` |
| ext | 已撤回 | 63 | OK(413ms) | 2/3 | play_RemoteDisconnected | 4 | `https://subocaiji.com/api.php/provide/vod/from/subm3u8` |
| 虎牙资源 | 已撤回 | 63 | OK(338ms) | 2/3 | play_RemoteDisconnected | 4 | `https://www.huyaapi.com/api.php/provide/vod` |
| 虎牙资源 | 已撤回 | 63 | OK(77ms) | 2/3 | play_RemoteDisconnected | 4 | `https://www.huyaapi.com/api.php/provide/vod/at/json` |
| 虎牙采集 | 已撤回 | 63 | OK(97ms) | 2/3 | play_RemoteDisconnected | 4 | `https://www.huyaapi.com/api.php/provide/vod/from/hym3u8` |
| ext | 已撤回 | 58 | OK(633ms) | 2/3 | play_RemoteDisconnected | 4 | `https://api.xinlangapi.com/xinlangapi.php/provide/vod/from/xlm3u8` |
| 豪华资源 | 已撤回 | 58 | OK(591ms) | 2/3 | play_RemoteDisconnected | 4 | `https://haohuazy.com/api.php/provide/vod` |
| 速播资源 | 已撤回 | 58 | OK(620ms) | 2/3 | play_RemoteDisconnected | 4 | `https://subocaiji.com/api.php/provide/vod` |
| 速播采集 | 已撤回 | 58 | OK(788ms) | 2/3 | play_RemoteDisconnected | 4 | `https://subocj.com/api.php/provide/vod` |
| 速播资源站 | 已撤回 | 58 | OK(631ms) | 2/3 | play_RemoteDisconnected | 4 | `https://www.suboziyuan.net/api.php/provide/vod` |
| 建安资源站 | 已撤回 | 40 | OK(333ms) | 0/3 | fake_unfiltered_search | 3 | `http://154.219.117.232:9981/jacloudapi.php/provide/vod` |
| sdzyapi.com | 已撤回 | 40 | OK(138ms) | 0/3 | search_non_json | 3 | `http://sdzyapi.com/api.php/provide/vod` |
| 1080资源库 | 已撤回 | 40 | OK(272ms) | 0/3 | fake_unfiltered_search | 3 | `https://api.1080zyku.com/inc/api_mac10.php` |
| 牛牛资源 | 已撤回 | 40 | OK(245ms) | 0/3 | search_non_json | 20 | `https://api.niuniuzy.me/api.php/provide/vod` |
| OK资源 | 已撤回 | 40 | OK(244ms) | 0/3 | search_non_json | 3 | `https://api.okzyw.net/api.php/provide/vod` |
| 无水印资源网采集接口 | 已撤回 | 40 | OK(347ms) | 0/3 | search_non_json | 3 | `https://api.wsyzy.net/api.php/provide/vod` |
| wujinapi无尽 | 未达标 | 40 | OK(191ms) | 0/3 | fake_unfiltered_search | 1 | `https://api.wujinapi.cc/api.php/provide/vod` |
| 无尽影视 | 已撤回 | 40 | OK(207ms) | 0/3 | fake_unfiltered_search | 9 | `https://api.wujinapi.com/api.php/provide/vod` |
| 无尽资源me | 已撤回 | 40 | OK(137ms) | 0/3 | fake_unfiltered_search | 8 | `https://api.wujinapi.me/api.php/provide/vod` |
| 无尽资源3 | 未达标 | 40 | OK(183ms) | 0/3 | fake_unfiltered_search | 1 | `https://api.wujinapi.net/api.php/provide/vod` |
| 鸭鸭资源 | 已撤回 | 40 | OK(294ms) | 0/3 | search_non_json | 3 | `https://cj.yayazy.net/api.php/provide/vod` |
| 樱花动漫 | 已撤回 | 40 | OK(465ms) | 0/3 | search_HTTP403 | 20 | `https://m3u8.apiyhzy.com/api.php/provide/vod` |
| 闪电资源 | 已撤回 | 40 | OK(208ms) | 0/3 | search_non_json | 3 | `https://sdzyapi.com/api.php/provide/vod` |
| 索尼采集 | 已撤回 | 40 | OK(227ms) | 0/3 | search_non_json | 21 | `https://suoniapi.com/api.php/provide/vod` |
| 索尼资源 | 已撤回 | 40 | OK(329ms) | 0/3 | search_non_json | 3 | `https://suoniapi.com/api.php/provide/vod/from/snm3u8` |
| 索尼采集站 | 已撤回 | 40 | OK(227ms) | 0/3 | search_non_json | 3 | `https://suonizy.net/api.php/provide/vod` |
| 天涯影视 | 已撤回 | 40 | OK(203ms) | 0/3 | search_non_json | 3 | `https://tyyszy.com/api.php/provide/vod` |
| 天涯影视 | 已撤回 | 40 | OK(222ms) | 0/3 | search_non_json | 3 | `https://tyyszyapi.com/api.php/provide/vod` |
| 闪电资源 | 已撤回 | 40 | OK(236ms) | 0/3 | search_non_json | 20 | `https://xsd.sdzyapi.com/api.php/provide/vod` |
| 茅台资源 | 已撤回 | 35 | OK(1127ms) | 0/3 | code=1002 | 3 | `https://caiji.maotaizy.cc/api.php/provide/vod` |
| 茅台资源站 | 已撤回 | 35 | OK(1146ms) | 0/3 | code=1002 | 3 | `https://mtzy5.com/api.php/provide/vod` |
| 0hzy.cn | 已撤回 | 0 | FAIL | 0/3 | not_run | 3 | `http://0hzy.cn:9990/api.php/provide/vod` |
| 119.29.1.173 | 已撤回 | 0 | FAIL | 0/3 | not_run | 3 | `http://119.29.1.173/api.php/provide/vod` |
| 125.62.68.228 | 已撤回 | 0 | FAIL | 0/3 | not_run | 3 | `http://125.62.68.228/inc/api.php` |
| 175.178.7.35 | 已撤回 | 0 | FAIL | 0/3 | not_run | 3 | `http://175.178.7.35:2020/api.php/provide/vod` |
| 204240.top | 已撤回 | 0 | FAIL | 0/3 | not_run | 3 | `http://204240.top:8899/api.php/provide/vod` |
| 2345.tgzy.cc | 已撤回 | 0 | FAIL | 0/3 | not_run | 3 | `http://2345.tgzy.cc/api.php/provide/vod` |
| 360.tgzy.cc | 已撤回 | 0 | FAIL | 0/3 | not_run | 3 | `http://360.tgzy.cc/api.php/provide/vod` |
| 小蜻蜓 | 已撤回 | 0 | FAIL | 0/3 | not_run | 3 | `http://3ketv.com/api.php/provide/vod` |
| 43.135.75.180 | 已撤回 | 0 | FAIL | 0/3 | not_run | 3 | `http://43.135.75.180:9999/api.php/provide/vod` |
| 45.125.46.41 | 已撤回 | 0 | FAIL | 0/3 | not_run | 3 | `http://45.125.46.41:4433/api.php/provide/vod` |
| 47.102.85.40 | 已撤回 | 0 | FAIL | 0/3 | not_run | 3 | `http://47.102.85.40/api.php/provide/vod` |
| 49.235.107.145 | 已撤回 | 0 | FAIL | 0/3 | not_run | 3 | `http://49.235.107.145:81/api.php/provide/vod` |
| 4kdog.tk | 已撤回 | 0 | FAIL | 0/3 | not_run | 3 | `http://4kdog.tk/api.php/provide/vod` |
| 82.156.186.35 | 已撤回 | 0 | FAIL | 0/3 | not_run | 3 | `http://82.156.186.35:5678/api.php/provide/vod` |
| 99zy.pw | 已撤回 | 0 | FAIL | 0/3 | not_run | 3 | `http://99zy.pw/api.php/provide/vod` |
| aliys.cn | 已撤回 | 0 | FAIL | 0/3 | not_run | 3 | `http://aliys.cn:90/api.php/provide/vod` |
| anltv.cn | 已撤回 | 0 | FAIL | 0/3 | not_run | 3 | `http://anltv.cn/api.php/provide/vod` |
| api.11bat.com | 已撤回 | 0 | FAIL | 0/3 | not_run | 3 | `http://api.11bat.com/api.php/provide/vod` |
| 独播库 | 已撤回 | 0 | FAIL | 0/3 | not_run | 3 | `http://api.dbyunzy.com/api.php/provide/vod` |
| api.iixxzyapi.com | 已撤回 | 0 | FAIL | 0/3 | not_run | 3 | `http://api.iixxzyapi.com/inc/api.php` |
| 酷播资源 | 已撤回 | 0 | FAIL | 0/3 | not_run | 3 | `http://api.kbzyapi.com/inc/api.php` |
| 乐多资源网 | 已撤回 | 0 | FAIL | 0/3 | not_run | 3 | `http://api.leduozy.com/inc/api.php` |
| 麻雀资源 | 已撤回 | 0 | FAIL | 0/3 | not_run | 3 | `http://api.maquezy.com/inc/api.php` |
| api.nguonphim.tv | 已撤回 | 0 | FAIL | 0/3 | not_run | 3 | `http://api.nguonphim.tv/api.php/provide/vod` |
| 最新资源 | 已撤回 | 0 | FAIL | 0/3 | not_run | 3 | `http://api.zuixinapi.com/inc/api.php` |
| app.7en7.com | 已撤回 | 0 | FAIL | 0/3 | not_run | 3 | `http://app.7en7.com/api.php/provide/vod` |
| 畅视影视 | 已撤回 | 0 | FAIL | 0/3 | not_run | 3 | `http://app.reboju.net/api.php/provide/vod` |
| appimg.ssxmall.cn | 已撤回 | 0 | FAIL | 0/3 | not_run | 3 | `http://appimg.ssxmall.cn/api.php/provide/vod` |
| 小胡资源 | 已撤回 | 0 | FAIL | 0/3 | not_run | 21 | `http://c.xiaohu.icu/api.php/provide/vod` |
| 小胡资源 | 已撤回 | 0 | FAIL | 0/3 | not_run | 3 | `http://c.小胡.icu/api.php/provide/vod` |
| caiji.kuyun98.com | 已撤回 | 0 | FAIL | 0/3 | not_run | 3 | `http://caiji.kuyun98.com/inc/apidown.php` |
| 秒播资源 | 已撤回 | 0 | FAIL | 0/3 | not_run | 3 | `http://caiji.mb77.vip/inc/api.php` |
| caiji.nxflv.com | 已撤回 | 0 | FAIL | 0/3 | not_run | 3 | `http://caiji.nxflv.com/api.php/provide/vod` |
| 209 资源 | 已撤回 | 0 | FAIL | 0/3 | not_run | 3 | `http://cj.1156zy.com/inc/api.php` |
| 33uu资源 | 已撤回 | 0 | FAIL | 0/3 | not_run | 3 | `http://cj.1156zy.net/inc/api.php` |
| 123 资源 | 已撤回 | 0 | FAIL | 0/3 | not_run | 3 | `http://cj.123ku2.com:12315/inc/api.php` |
| 1186资源 | 已撤回 | 0 | FAIL | 0/3 | not_run | 3 | `http://cj.1886zy.co/inc/api.php` |
| 八戒资源 | 已撤回 | 0 | FAIL | 0/3 | not_run | 3 | `http://cj.bajiecaiji.com/inc/api.php` |
