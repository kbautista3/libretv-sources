# LibreTV 点播源猎手（仿 lx-hunter）检测报告

- **生成时间 (UTC)**：`2026-11-30T04:42:16.042770+00:00`
- **候选池总数**：`33`（L1 目录通过 `19` / L2 搜索通过 `16` / L3 播放流通过 `7`）
- **本次输出有效订阅源**：`18` 个（按质量分降序，上限 100）
- **搜索测试词**：`我的有罪之人、向往的冒险、凡人`
- **上游发现统计**：Feeds 成功 `5/5`（提取 `43` 条，哈希去重跳过 `0`）；GitHub 仓库扫描 `4` 个（状态 `ok`，抓取文件 `41` 个，提取 `18` 条）

## 1. 状态变动摘要（连续 3 轮失败宽限机制）

- **新增入库**：`0` 个（无）
- **宽限保留（单次抖动未满 3 轮）**：`11` 个（虎牙采集(streak=1)、极速采集(streak=1)、火狐采集(streak=1)、百度采集(streak=1)、量子资源(streak=1)、天涯资源(streak=1)、索尼采集(streak=1)、暴风采集(streak=1)、量子直连(streak=1)、量子资源(streak=1)、索尼资源(streak=1)）
- **连续失败满 3 轮自动撤回**：`0` 个（无）

## 2. 当前订阅有效源列表（按质量分排序）

| 排名 | 名称 | 质量分 | L1延迟 | L2搜索命中 | L3流校验 | 连续失败 | 接口地址 |
|---:|---|---:|---:|---:|---|---:|---|
| 1 | 爱坤影视 | 100 | 384ms | 3/3 | m3u8+ts_0x47 | 0 | `https://ikunzyapi.com/api.php/provide/vod/from/ikm3u8/at/json` |
| 2 | 360采集 | 90 | 1256ms | 3/3 | m3u8+aes_seg(16384B) | 0 | `https://360zy.com/api.php/provide/vod` |
| 3 | 红牛采集 | 88 | 201ms | 2/3 | m3u8+aes_seg(16384B) | 0 | `https://www.hongniuzy2.com/api.php/provide/vod` |
| 4 | 非凡二月红 | 88 | 255ms | 2/3 | m3u8+ts_0x47 | 0 | `http://ffzy5.tv/api.php/provide/vod` |
| 5 | 非凡采集 | 83 | 709ms | 2/3 | m3u8+ts_0x47 | 0 | `http://ffzy.tv/api.php/provide/vod` |
| 6 | 非凡资源 | 83 | 821ms | 2/3 | m3u8+ts_0x47 | 0 | `http://ffzy1.tv/api.php/provide/vod` |
| 7 | 非凡资源 | 83 | 1028ms | 2/3 | m3u8+ts_0x47 | 0 | `http://cj.ffzyapi.com/api.php/provide/vod` |
| 8 | 量子资源 | 70 | 557ms | 3/3 | play_HTTP404 | 1 | `https://lzizy1.com/api.php/provide/vod` |
| 9 | 量子资源 | 70 | 561ms | 3/3 | play_HTTP404 | 1 | `http://cj.lziapi.com/api.php/provide/vod` |
| 10 | 暴风采集 | 70 | 646ms | 3/3 | play_HTTP404 | 1 | `https://bfzyapi.com/api.php/provide/vod` |
| 11 | 量子直连 | 70 | 1085ms | 3/3 | play_HTTP404 | 1 | `https://cj.lziapi.com/api.php/provide/vod` |
| 12 | 极速采集 | 63 | 117ms | 2/3 | play_RemoteDisconnected | 1 | `https://jszyapi.com/api.php/provide/vod` |
| 13 | 虎牙采集 | 63 | 246ms | 2/3 | play_RemoteDisconnected | 1 | `https://www.huyaapi.com/api.php/provide/vod/from/hym3u8` |
| 14 | 百度采集 | 63 | 351ms | 2/3 | play_HTTP403 | 1 | `https://api.apibdzy.com/api.php/provide/vod` |
| 15 | 火狐采集 | 63 | 359ms | 2/3 | play_RemoteDisconnected | 1 | `https://hhzyapi.com/api.php/provide/vod` |
| 16 | 索尼资源 | 40 | 288ms | 0/3 | search_non_json | 1 | `https://suoniapi.com/api.php/provide/vod/from/snm3u8` |
| 17 | 天涯资源 | 40 | 302ms | 0/3 | search_non_json | 1 | `http://tyyszy.com/api.php/provide/vod` |
| 18 | 索尼采集 | 40 | 374ms | 0/3 | search_non_json | 1 | `https://suoniapi.com/api.php/provide/vod` |

## 3. 未入选 / 失效候选源诊断明细

| 名称 | 状态 | 质量分 | L1 | L2搜索 | L3流校验 | 连续失败 | 接口地址 |
|---|---|---:|---|---|---|---|---|
| 暴风影音 | 未达标 | 70 | OK(569ms) | 3/3 | play_HTTP404 | 1 | `https://app.bfzyapi.com/api.php/provide/vod` |
| 小胡资源 | 未达标 | 0 | FAIL | 0/3 | not_run | 1 | `http://c.xiaohu.icu/api.php/provide/vod` |
| 小胡资源 | 未达标 | 0 | FAIL | 0/3 | not_run | 1 | `http://c.小胡.icu/api.php/provide/vod` |
| 四九资源 | 未达标 | 0 | FAIL | 0/3 | not_run | 1 | `https://49zy1.com/api.php/provide/vod` |
| 极速资源 | 未达标 | 0 | FAIL | 0/3 | not_run | 1 | `https://api.jszyapi.com/api.php/provide/vod` |
| 快帆采集 | 未达标 | 0 | FAIL | 0/3 | not_run | 1 | `https://api.kuaifan.tv/api.php/provide/vod` |
| 天空资源 | 未达标 | 0 | FAIL | 0/3 | not_run | 1 | `https://api.tiankongapi.com/api.php/provide/vod` |
| 快车影视 | 未达标 | 0 | FAIL | 0/3 | not_run | 1 | `https://caiji.kczyapi.com/api.php/provide/vod` |
| 奇虎采集 | 未达标 | 0 | FAIL | 0/3 | not_run | 1 | `https://caiji.qhzyapi.com/api.php/provide/vod` |
| 微吧影视 | 未达标 | 0 | FAIL | 0/3 | not_run | 1 | `https://cjhwba.com/api.php/provide/vod` |
| 海外看采集 | 未达标 | 0 | FAIL | 0/3 | not_run | 1 | `https://haiwaikan.com/api.php/provide/vod` |
| 可可采集 | 未达标 | 0 | FAIL | 0/3 | not_run | 1 | `https://kekezy1.com/api.php/provide/vod` |
| 乐视 | 未达标 | 0 | FAIL | 0/3 | not_run | 1 | `https://leshiapi.com/api.php/provide/vod` |
| 卧龙资源 | 未达标 | 0 | FAIL | 0/3 | not_run | 1 | `https://wolongzyw.com/api.php/provide/vod` |
| 飞速采集 | 未达标 | 0 | FAIL | 0/3 | not_run | 1 | `https://www.feisuzyapi.com/api.php/provide/vod` |
