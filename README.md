# pairwise-table-column-freeze

## 领域

应用开发

## 主题

表格列宽与固定列

## 说明

固定列按同步滚动、列宽按统一列模型、宽度按用户配置保存。

## 目录

- `web/__init__.py`
- `web/colfreeze.py`：15 个待实现函数，当前全部抛出 `NotImplementedError`
- `tests/test_colfreeze.py`：15 个参数化用例
- `conftest.py`：把仓库根目录加入 `sys.path`

## 运行

```bash
python -m pytest -q
```

初始状态：15 个用例全部失败。
