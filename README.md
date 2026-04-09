# minimax-mcp-skills

基于 [MiniMax MCP](https://github.com/MiniMax-AI/MiniMax-MCP) 的 Claude Code Skills 集合，通过 stdio 协议调用 MiniMax API 能力。

## 前置条件

- 安装 `uvx`（`pip install uv` 或 `brew install uv`）
- 设置环境变量 `MINIMAX_API_KEY`（从 [MiniMax 平台](https://platform.minimaxi.com/subscribe/token-plan) 获取）

## Skills 列表

| Skill | 描述 |
|-------|------|
| [minimax-understand-image](skills/minimax-understand-image/) | 图片理解、OCR 文字提取、目标识别、视觉内容描述 |
| [minimax-web-search](skills/minimax-web-search/) | 网络搜索，获取互联网实时信息 |

## 目录结构

```
minimax-mcp-skills/
└── skills/
    ├── minimax-understand-image/
    │   ├── SKILL.md
    │   └── scripts/
    │       └── understand_image.py
    └── minimax-web-search/
        ├── SKILL.md
        └── scripts/
            └── web_search.py
```

## 快速开始

```bash
# 图片理解
python3 skills/minimax-understand-image/scripts/understand_image.py "描述这张图片" "https://example.com/image.jpg"

# 网络搜索
python3 skills/minimax-web-search/scripts/web_search.py "AI 最新进展 2025"
```
