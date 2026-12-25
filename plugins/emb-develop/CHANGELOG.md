# emb-develop 变更记录

格式参考 [Keep a Changelog](https://keepachangelog.com/zh-CN/1.1.0/)，版本号遵循 [语义化版本](https://semver.org/lang/zh-CN/)。

## [0.2.0] - 2026-12-25

### 变更

- `mcu-pin-map` 正式发布，内容不变。

### 修复

- `mcu-pin-map/no-trigger` 的评分器 `answer-scope` 使用了 JavaScript 不支持的正则写法。

## [0.1.0] - 2026-12-25

### 新增

- `mcu-pin-map` 从 `emb-repo` 0.14.1 移入，内容不变。

### 修复

- `mcu-pin-map/check-stale` 的评分器 `map-untouched` 无法加载，且使用了 JavaScript 不支持的正则写法。
