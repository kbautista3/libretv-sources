# LibreTV 点播源猎手（仿 lx-hunter v2.1）检测报告

- **生成时间 (UTC)**：`2026-12-07T03:43:53.880759+00:00`
- **候选池总数**：`380`（L1 目录通过 `97` / L2 真实搜索通过 `76` / L3 播放流通过 `42`）
- **本次输出有效订阅源**：`61` 个（按质量分降序，上限 100）
- **搜索测试词**：`我的有罪之人、向往的冒险、凡人`
- **上游发现统计**：Feeds 成功 `32/32`（提取 `1218` 条，哈希去重跳过 `0`）；GitHub 仓库扫描 `12` 个（状态 `ok`，抓取文件 `65` 个，提取 `430` 条）

## 1. 状态变动摘要（连续 3 轮失败宽限机制）

- **新增入库**：`0` 个（无）
- **宽限保留（单次抖动未满 3 轮）**：`6` 个（无尽影视(streak=2)、无尽资源me(streak=2)、如意资源(streak=1)、wujinapi无尽(streak=2)、无尽资源3(streak=2)、如意资源(streak=1)）
- **连续失败满 3 轮自动撤回**：`1` 个（金鹰云播）

## 2. 当前订阅有效源列表（按质量分排序）

| 排名 | 名称 | 质量分 | L1延迟 | L2搜索命中 | L3流校验 | 连续失败 | 接口地址 |
|---:|---|---:|---:|---:|---|---:|---|
| 1 | IK | 100 | 104ms | 3/3 | m3u8+ts_0x47 | 0 | `https://ikunzyapi.com/api.php/provide/vod/from/ikm3u8` |
| 2 | iKun资源 | 100 | 114ms | 3/3 | m3u8+ts_0x47 | 0 | `https://ikunzyapi.com/api.php/provide/vod` |
| 3 | 爱坤影视 | 100 | 161ms | 3/3 | m3u8+ts_0x47 | 0 | `https://ikunzyapi.com/api.php/provide/vod/from/ikm3u8/at/json` |
| 4 | 魔都动漫 | 100 | 189ms | 3/3 | m3u8+ts_0x47 | 0 | `https://caiji.moduapi.cc/api.php/provide/vod` |
| 5 | 魔都资源 | 100 | 215ms | 3/3 | m3u8+ts_0x47 | 0 | `https://www.mdzyapi.com/api.php/provide/vod` |
| 6 | 360资源站 | 100 | 218ms | 3/3 | m3u8+aes_seg(16384B) | 0 | `https://360zyzz.com/api.php/provide/vod` |
| 7 | 高清2K | 100 | 346ms | 3/3 | m3u8+ts_0x47 | 0 | `https://api.1080zyku.com/inc/apijson.php` |
| 8 | 量子资源 | 100 | 431ms | 3/3 | m3u8+ts_0x47 | 0 | `https://lzizy1.com/api.php/provide/vod` |
| 9 | 量子資源 | 100 | 437ms | 3/3 | m3u8+ts_0x47 | 0 | `http://cj.lziapi.com/api.php/provide/vod/from/lzm3u8` |
| 10 | 优质资源 | 95 | 519ms | 3/3 | m3u8+ts_0x47 | 0 | `https://api.yyzy-tv.vip/inc/apijson.php` |
| 11 | 优质资源 | 95 | 541ms | 3/3 | m3u8+ts_0x47 | 0 | `https://api.yzzy-api.com/inc/apijson.php` |
| 12 | 360采集 | 95 | 822ms | 3/3 | m3u8+aes_seg(16384B) | 0 | `https://360zy.com/api.php/provide/vod` |
| 13 | 麒麟资源 | 95 | 961ms | 3/3 | m3u8+ts_0x47 | 0 | `https://www.qlys.cc/api.php/provide/vod` |
| 14 | 量子资源 | 95 | 1157ms | 3/3 | m3u8+ts_0x47 | 0 | `http://cj.lziapi.com/api.php/provide/vod` |
| 15 | 量子直连 | 90 | 1274ms | 3/3 | m3u8+ts_0x47 | 0 | `https://cj.lziapi.com/api.php/provide/vod` |
| 16 | 量子资源 | 90 | 1506ms | 3/3 | m3u8+ts_0x47 | 0 | `https://cj.lzcaiji.com/api.php/provide/vod` |
| 17 | 魔都影视 | 90 | 1513ms | 3/3 | m3u8+ts_0x47 | 0 | `https://www.moduzy.com/api.php/provide/vod` |
| 18 | ext | 88 | 61ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://www.hongniuzy2.com/api.php/provide/vod/from/hnm3u8` |
| 19 | 金鹰M3U8 | 88 | 63ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `http://jyzyapi.com/provide/vod/from/jinyingm3u8` |
| 20 | 金鹰资源3 | 88 | 73ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://jyzyapi.com/provide/vod/from/jinyingm3u8/at/json` |
| 21 | 金鹰资源 | 88 | 87ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://jyzyapi.com/api.php/provide/vod` |
| 22 | 红牛采集 | 88 | 100ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://www.hongniuzy2.com/api.php/provide/vod` |
| 23 | 红牛M3U8 | 88 | 102ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `http://hongniuzy2.com/api.php/provide/vod/from/hnm3u8` |
| 24 | 金鹰影视 | 88 | 121ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://jyzyapi.com/provide/vod` |
| 25 | 非凡资源HTTPS | 88 | 123ms | 2/3 | m3u8+ts_0x47 | 0 | `https://ffzy5.tv/api.php/provide/vod` |
| 26 | 金鹰HTTP | 88 | 141ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `http://jinyingzy.com/provide/vod` |
| 27 | 非凡二月红 | 88 | 146ms | 2/3 | m3u8+ts_0x47 | 0 | `http://ffzy5.tv/api.php/provide/vod` |
| 28 | 无广非凡线 | 88 | 152ms | 2/3 | m3u8+ts_0x47 | 0 | `https://yonghu.ffzyapi8.com/api.php/provide/vod/from/ffm3u8/at/json` |
| 29 | 金鹰点播 | 88 | 193ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://jinyingzy.com/api.php/provide/vod` |
| 30 | 红牛资源站 | 88 | 199ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `http://hongniuzy2.com/api.php/provide/vod` |
| 31 | 红牛资源3 | 88 | 203ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://www.hongniuzy3.com/api.php/provide/vod` |
| 32 | 非凡影视 | 88 | 461ms | 2/3 | m3u8+ts_0x47 | 0 | `https://cj.ffzyapi.com/api.php/provide/vod` |
| 33 | 爱奇艺资源 | 85 | 2502ms | 3/3 | m3u8+jpg_ts_disguise | 0 | `https://iqiyizyapi.com/api.php/provide/vod` |
| 34 | iqiyi资源 | 85 | 2511ms | 3/3 | m3u8+jpg_ts_disguise | 0 | `https://www.iqiyizyapi.com/api.php/provide/vod` |
| 35 | 非凡资源 | 83 | 559ms | 2/3 | m3u8+ts_0x47 | 0 | `http://ffzy1.tv/api.php/provide/vod` |
| 36 | 樱花资源 | 83 | 559ms | 2/3 | m3u8+ts_0x47 | 0 | `https://yhzy.cc/api.php/provide/vod` |
| 37 | 非凡采集 | 83 | 588ms | 2/3 | m3u8+ts_0x47 | 0 | `http://ffzy.tv/api.php/provide/vod` |
| 38 | 非凡资源 | 78 | 1276ms | 2/3 | m3u8+ts_0x47 | 0 | `http://cj.ffzyapi.com/api.php/provide/vod` |
| 39 | 非凡API | 78 | 1418ms | 2/3 | m3u8+ts_0x47 | 0 | `https://api.ffzyapi.com/api.php/provide/vod` |
| 40 | 大众资源 | 77 | 141ms | 1/3 | m3u8+aes_seg(16384B) | 0 | `https://cdn.dzzyapi.com/api.php/provide/vod` |
| 41 | 淘片资源mc10 | 77 | 207ms | 1/3 | m3u8+ts_0x47 | 0 | `https://taopianapi.com/cjapi/mc10/vod/json.html` |
| 42 | 淘片资源mc | 77 | 344ms | 1/3 | m3u8+ts_0x47 | 0 | `https://taopianapi.com/cjapi/mc/vod/json.html` |
| 43 | 天堂资源 | 75 | 300ms | 3/3 | play_HTTP403 | 0 | `https://api.dyttcj.com/api.php/provide/vod` |
| 44 | 电影天堂 | 75 | 306ms | 3/3 | play_HTTP403 | 0 | `http://caiji.dyttzyapi.com/api.php/provide/vod` |
| 45 | 艾旦影视 | 70 | 587ms | 3/3 | play_HTTP403 | 0 | `http://lovedan.net/api.php/provide/vod` |
| 46 | 艾旦影视 | 70 | 945ms | 3/3 | play_HTTP403 | 0 | `https://lovedan.net/api.php/provide/vod` |
| 47 | 巨量资源 | 70 | 1125ms | 3/3 | play_HTTP403 | 0 | `https://api.juliang.live/api/provide/vod` |
| 48 | U酷资源 | 63 | 142ms | 2/3 | play_HTTP403 | 0 | `https://api.ukuapi.com/api.php/provide/vod` |
| 49 | U酷影视 | 63 | 157ms | 2/3 | play_HTTP403 | 0 | `https://api.ukuapi88.com/api.php/provide/vod` |
| 50 | 百度采集 | 63 | 239ms | 2/3 | play_HTTP403 | 0 | `https://api.apibdzy.com/api.php/provide/vod` |
| 51 | 暴风影音 | 63 | 395ms | 2/3 | play_HTTP404 | 0 | `https://app.bfzyapi.com/api.php/provide/vod` |
| 52 | 暴风资源 | 63 | 437ms | 2/3 | play_HTTP404 | 0 | `https://bfzy2.tv/api.php/provide/vod` |
| 53 | 暴风采集 | 63 | 443ms | 2/3 | play_HTTP404 | 0 | `https://bfzyapi.com/api.php/provide/vod` |
| 54 | 猫眼资源com | 58 | 547ms | 2/3 | play_URLError | 0 | `https://maoyanzy.com/api.php/provide/vod` |
| 55 | 猫眼资源top | 58 | 616ms | 2/3 | play_URLError | 0 | `https://api.maoyanapi.top/api.php/provide/vod` |
| 56 | 如意资源 | 10 | 0ms | 0/3 | not_run | 1 | `http://cj.rycjapi.com/api.php/provide/vod` |
| 57 | wujinapi无尽 | 10 | 0ms | 0/3 | not_run | 2 | `https://api.wujinapi.cc/api.php/provide/vod` |
| 58 | 无尽影视 | 10 | 0ms | 0/3 | not_run | 2 | `https://api.wujinapi.com/api.php/provide/vod` |
| 59 | 无尽资源me | 10 | 0ms | 0/3 | not_run | 2 | `https://api.wujinapi.me/api.php/provide/vod` |
| 60 | 无尽资源3 | 10 | 0ms | 0/3 | not_run | 2 | `https://api.wujinapi.net/api.php/provide/vod` |
| 61 | 如意资源 | 10 | 0ms | 0/3 | not_run | 1 | `https://cj.rycjapi.com/api.php/provide/vod` |

## 3. 未入选 / 失效候选源诊断明细（Top 80）

| 名称 | 状态 | 质量分 | L1 | L2搜索 | L3流校验 | 连续失败 | 接口地址 |
|---|---|---:|---|---|---|---|---|
| 光速资源 | 已撤回 | 63 | OK(353ms) | 2/3 | play_RemoteDisconnected | 8 | `http://api.guangsuapi.com/api.php/provide/vod/from/gsm3u8` |
| TV-新浪资源 | 已撤回 | 63 | OK(171ms) | 2/3 | play_RemoteDisconnected | 8 | `http://api.xinlangapi.com/xinlangapi.php/provide/vod` |
| 光速资源 | 已撤回 | 63 | OK(116ms) | 2/3 | play_RemoteDisconnected | 8 | `https://api.guangsuapi.com/api.php/provide/vod` |
| ext | 已撤回 | 63 | OK(35ms) | 2/3 | play_RemoteDisconnected | 8 | `https://api.guangsuapi.com/api.php/provide/vod/from/gsm3u8` |
| 火狐采集 | 已撤回 | 63 | OK(240ms) | 2/3 | play_RemoteDisconnected | 9 | `https://hhzyapi.com/api.php/provide/vod` |
| ext | 已撤回 | 63 | OK(183ms) | 2/3 | play_RemoteDisconnected | 8 | `https://hhzyapi.com/api.php/provide/vod/from/hhm3u8` |
| 豪华采集 | 已撤回 | 63 | OK(227ms) | 2/3 | play_RemoteDisconnected | 8 | `https://hhzyapi.com/api.php/provide/vod/from/hhm3u8/at/json` |
| 虎牙资源站 | 已撤回 | 63 | OK(233ms) | 2/3 | play_RemoteDisconnected | 8 | `https://huyazy.net/api.php/provide/vod` |
| 极速采集 | 已撤回 | 63 | OK(121ms) | 2/3 | play_RemoteDisconnected | 9 | `https://jszyapi.com/api.php/provide/vod` |
| ext | 已撤回 | 63 | OK(156ms) | 2/3 | play_RemoteDisconnected | 8 | `https://jszyapi.com/api.php/provide/vod/from/jsm3u8` |
| 金鹰云播 | 已撤回 | 63 | OK(43ms) | 2/3 | not_m3u8(bad_ct:text/html) | 3 | `https://jyzyapi.com/provide/vod/from/jinyingyun/at/json` |
| 速播资源 | 已撤回 | 63 | OK(436ms) | 2/3 | play_RemoteDisconnected | 8 | `https://subocaiji.com/api.php/provide/vod` |
| ext | 已撤回 | 63 | OK(430ms) | 2/3 | play_RemoteDisconnected | 8 | `https://subocaiji.com/api.php/provide/vod/from/subm3u8` |
| 虎牙资源 | 已撤回 | 63 | OK(63ms) | 2/3 | play_RemoteDisconnected | 8 | `https://www.huyaapi.com/api.php/provide/vod` |
| 虎牙资源 | 已撤回 | 63 | OK(451ms) | 2/3 | play_RemoteDisconnected | 8 | `https://www.huyaapi.com/api.php/provide/vod/at/json` |
| 虎牙采集 | 已撤回 | 63 | OK(101ms) | 2/3 | play_RemoteDisconnected | 9 | `https://www.huyaapi.com/api.php/provide/vod/from/hym3u8` |
| 新浪资源 | 已撤回 | 58 | OK(567ms) | 2/3 | play_RemoteDisconnected | 8 | `https://api.xinlangapi.com/xinlangapi.php/provide/vod` |
| ext | 已撤回 | 58 | OK(611ms) | 2/3 | play_RemoteDisconnected | 8 | `https://api.xinlangapi.com/xinlangapi.php/provide/vod/from/xlm3u8` |
| 豪华资源 | 已撤回 | 58 | OK(559ms) | 2/3 | play_RemoteDisconnected | 8 | `https://haohuazy.com/api.php/provide/vod` |
| 速播采集 | 已撤回 | 58 | OK(750ms) | 2/3 | play_RemoteDisconnected | 8 | `https://subocj.com/api.php/provide/vod` |
| 速播资源站 | 已撤回 | 58 | OK(672ms) | 2/3 | play_RemoteDisconnected | 8 | `https://www.suboziyuan.net/api.php/provide/vod` |
| 建安资源站 | 已撤回 | 40 | OK(350ms) | 0/3 | fake_unfiltered_search | 8 | `http://154.219.117.232:9981/jacloudapi.php/provide/vod` |
| sdzyapi.com | 已撤回 | 40 | OK(155ms) | 0/3 | search_non_json | 8 | `http://sdzyapi.com/api.php/provide/vod` |
| 天涯资源 | 已撤回 | 40 | OK(230ms) | 0/3 | search_non_json | 9 | `http://tyyszy.com/api.php/provide/vod` |
| 最大资源站 | 已撤回 | 40 | OK(170ms) | 0/3 | fake_unfiltered_search | 8 | `http://zuidazy.me/api.php/provide/vod` |
| 1080资源库 | 已撤回 | 40 | OK(286ms) | 0/3 | fake_unfiltered_search | 8 | `https://api.1080zyku.com/inc/api_mac10.php` |
| 牛牛资源 | 已撤回 | 40 | OK(227ms) | 0/3 | search_non_json | 8 | `https://api.niuniuzy.me/api.php/provide/vod` |
| OK资源 | 已撤回 | 40 | OK(224ms) | 0/3 | search_non_json | 8 | `https://api.okzyw.net/api.php/provide/vod` |
| 无水印资源网采集接口 | 已撤回 | 40 | OK(223ms) | 0/3 | search_non_json | 8 | `https://api.wsyzy.net/api.php/provide/vod` |
| 最大资源 | 已撤回 | 40 | OK(88ms) | 0/3 | fake_unfiltered_search | 8 | `https://api.zuidapi.com/api.php/provide/vod` |
| 快车资源 | 已撤回 | 40 | OK(222ms) | 0/3 | search_non_json | 8 | `https://caiji.kuaichezy.org/api.php/provide/vod` |
| 鸭鸭资源 | 已撤回 | 40 | OK(223ms) | 0/3 | search_non_json | 8 | `https://cj.yayazy.net/api.php/provide/vod` |
| 樱花动漫 | 已撤回 | 40 | OK(340ms) | 0/3 | search_HTTP403 | 8 | `https://m3u8.apiyhzy.com/api.php/provide/vod` |
| 闪电资源 | 已撤回 | 40 | OK(169ms) | 0/3 | search_non_json | 8 | `https://sdzyapi.com/api.php/provide/vod` |
| 索尼采集 | 已撤回 | 40 | OK(97ms) | 0/3 | search_non_json | 9 | `https://suoniapi.com/api.php/provide/vod` |
| 天涯影视 | 已撤回 | 40 | OK(150ms) | 0/3 | search_non_json | 8 | `https://tyyszy.com/api.php/provide/vod` |
| 天涯影视 | 已撤回 | 40 | OK(202ms) | 0/3 | search_non_json | 8 | `https://tyyszyapi.com/api.php/provide/vod` |
| 闪电资源 | 已撤回 | 40 | OK(182ms) | 0/3 | search_non_json | 8 | `https://xsd.sdzyapi.com/api.php/provide/vod` |
| 最大点播 | 已撤回 | 40 | OK(207ms) | 0/3 | fake_unfiltered_search | 8 | `https://zuidazy.me/api.php/provide/vod` |
| 茅台资源站 | 已撤回 | 35 | OK(1146ms) | 0/3 | code=1002 | 8 | `https://mtzy5.com/api.php/provide/vod` |
| 茅台资源 | 已撤回 | 30 | OK(1371ms) | 0/3 | code=1002 | 8 | `https://caiji.maotaizy.cc/api.php/provide/vod` |
| 0hzy.cn | 已撤回 | 0 | FAIL | 0/3 | not_run | 8 | `http://0hzy.cn:9990/api.php/provide/vod` |
| 119.29.1.173 | 已撤回 | 0 | FAIL | 0/3 | not_run | 8 | `http://119.29.1.173/api.php/provide/vod` |
| 125.62.68.228 | 已撤回 | 0 | FAIL | 0/3 | not_run | 8 | `http://125.62.68.228/inc/api.php` |
| 175.178.7.35 | 已撤回 | 0 | FAIL | 0/3 | not_run | 8 | `http://175.178.7.35:2020/api.php/provide/vod` |
| 204240.top | 已撤回 | 0 | FAIL | 0/3 | not_run | 8 | `http://204240.top:8899/api.php/provide/vod` |
| 2345.tgzy.cc | 已撤回 | 0 | FAIL | 0/3 | not_run | 8 | `http://2345.tgzy.cc/api.php/provide/vod` |
| 360.tgzy.cc | 已撤回 | 0 | FAIL | 0/3 | not_run | 8 | `http://360.tgzy.cc/api.php/provide/vod` |
| 小蜻蜓 | 已撤回 | 0 | FAIL | 0/3 | not_run | 8 | `http://3ketv.com/api.php/provide/vod` |
| 43.135.75.180 | 已撤回 | 0 | FAIL | 0/3 | not_run | 8 | `http://43.135.75.180:9999/api.php/provide/vod` |
| 45.125.46.41 | 已撤回 | 0 | FAIL | 0/3 | not_run | 8 | `http://45.125.46.41:4433/api.php/provide/vod` |
| 47.102.85.40 | 已撤回 | 0 | FAIL | 0/3 | not_run | 8 | `http://47.102.85.40/api.php/provide/vod` |
| 49.235.107.145 | 已撤回 | 0 | FAIL | 0/3 | not_run | 8 | `http://49.235.107.145:81/api.php/provide/vod` |
| 4kdog.tk | 已撤回 | 0 | FAIL | 0/3 | not_run | 8 | `http://4kdog.tk/api.php/provide/vod` |
| 82.156.186.35 | 已撤回 | 0 | FAIL | 0/3 | not_run | 8 | `http://82.156.186.35:5678/api.php/provide/vod` |
| 99zy.pw | 已撤回 | 0 | FAIL | 0/3 | not_run | 8 | `http://99zy.pw/api.php/provide/vod` |
| aliys.cn | 已撤回 | 0 | FAIL | 0/3 | not_run | 8 | `http://aliys.cn:90/api.php/provide/vod` |
| anltv.cn | 已撤回 | 0 | FAIL | 0/3 | not_run | 8 | `http://anltv.cn/api.php/provide/vod` |
| api.11bat.com | 已撤回 | 0 | FAIL | 0/3 | not_run | 8 | `http://api.11bat.com/api.php/provide/vod` |
| 独播库 | 已撤回 | 0 | FAIL | 0/3 | not_run | 8 | `http://api.dbyunzy.com/api.php/provide/vod` |
| api.iixxzyapi.com | 已撤回 | 0 | FAIL | 0/3 | not_run | 8 | `http://api.iixxzyapi.com/inc/api.php` |
| 酷播资源 | 已撤回 | 0 | FAIL | 0/3 | not_run | 8 | `http://api.kbzyapi.com/inc/api.php` |
| 乐多资源网 | 已撤回 | 0 | FAIL | 0/3 | not_run | 8 | `http://api.leduozy.com/inc/api.php` |
| 麻雀资源 | 已撤回 | 0 | FAIL | 0/3 | not_run | 8 | `http://api.maquezy.com/inc/api.php` |
| api.nguonphim.tv | 已撤回 | 0 | FAIL | 0/3 | not_run | 8 | `http://api.nguonphim.tv/api.php/provide/vod` |
| 最新资源 | 已撤回 | 0 | FAIL | 0/3 | not_run | 8 | `http://api.zuixinapi.com/inc/api.php` |
| app.7en7.com | 已撤回 | 0 | FAIL | 0/3 | not_run | 8 | `http://app.7en7.com/api.php/provide/vod` |
| 畅视影视 | 已撤回 | 0 | FAIL | 0/3 | not_run | 8 | `http://app.reboju.net/api.php/provide/vod` |
| appimg.ssxmall.cn | 已撤回 | 0 | FAIL | 0/3 | not_run | 8 | `http://appimg.ssxmall.cn/api.php/provide/vod` |
| 小胡资源 | 已撤回 | 0 | FAIL | 0/3 | not_run | 9 | `http://c.xiaohu.icu/api.php/provide/vod` |
| 小胡资源 | 已撤回 | 0 | FAIL | 0/3 | not_run | 9 | `http://c.小胡.icu/api.php/provide/vod` |
| caiji.kuyun98.com | 已撤回 | 0 | FAIL | 0/3 | not_run | 8 | `http://caiji.kuyun98.com/inc/apidown.php` |
| 秒播资源 | 已撤回 | 0 | FAIL | 0/3 | not_run | 8 | `http://caiji.mb77.vip/inc/api.php` |
| caiji.nxflv.com | 已撤回 | 0 | FAIL | 0/3 | not_run | 8 | `http://caiji.nxflv.com/api.php/provide/vod` |
| 209 资源 | 已撤回 | 0 | FAIL | 0/3 | not_run | 8 | `http://cj.1156zy.com/inc/api.php` |
| 33uu资源 | 已撤回 | 0 | FAIL | 0/3 | not_run | 8 | `http://cj.1156zy.net/inc/api.php` |
| 123 资源 | 已撤回 | 0 | FAIL | 0/3 | not_run | 8 | `http://cj.123ku2.com:12315/inc/api.php` |
| 1186资源 | 已撤回 | 0 | FAIL | 0/3 | not_run | 8 | `http://cj.1886zy.co/inc/api.php` |
| 八戒资源 | 已撤回 | 0 | FAIL | 0/3 | not_run | 8 | `http://cj.bajiecaiji.com/inc/api.php` |
| cj.bajiecaiji.com | 已撤回 | 0 | FAIL | 0/3 | not_run | 8 | `http://cj.bajiecaiji.com/inc/apijson_vod.php` |
