# pairwise-tts-follow-scroll

## 领域

应用开发

## 主题

朗读跟随与断点续读

## 说明

滚动按用户意图让位、偏移按节点映射、恢复按断点续读。

## 目录

- `mobile/__init__.py`
- `mobile/ttsfollow.py`：15 个待实现函数，当前全部抛出 `NotImplementedError`
- `tests/test_ttsfollow.py`：15 个参数化用例
- `conftest.py`：把仓库根目录加入 `sys.path`

## 运行

```bash
python -m pytest -q
```

初始状态：15 个用例全部失败。
