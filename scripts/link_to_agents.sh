#!/usr/bin/env bash
# 一键将统一技能库软链接到本机各大 Agent 环境 (全电脑通用)
set -e

REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
SOURCE_ALL="$REPO_ROOT/all_skills"

echo "============================================================"
echo "      Universal AI Agent Skills 全电脑通用挂载中枢          "
echo "============================================================"
echo "源技能路径: $SOURCE_ALL (共 $(ls -1 "$SOURCE_ALL" | wc -l | tr -d ' ') 个技能)"
echo ""
echo "支持的客户端生态:"
echo " 1) Claude Code (~/.claude/skills)"
echo " 2) OpenAI Codex (~/.codex/skills)"
echo " 3) Gemini / Antigravity (~/.gemini/config/skills)"
echo " 4) DeepSeek Harness Desktop & CLI (DSH Desktop, ~/.dsh, deepseek-harness)"
echo " 5) Qoder & QoderWork IDE (~/.qoder/skills, ~/.qoderwork/skills)"
echo " 6) Kimi 智能助手 (~/.kimi/skills, ~/.kimi-work/skills, kimi-desktop)"
echo " 7) 通义千问 Qwen — 不挂载 (应用自管技能目录, 见 README)"
echo " 8) 豆包 Doubao (~/.doubao/skills, AppSupport)"
echo " 9) AI 编辑器 (Cursor, Windsurf, Trae, Continue)"
echo "10) 后续新增客户端 (ZCode, 共享 ~/.agents/skills, Doubao CLI, WorkBuddy, Kimi Code)"
echo " A) 全网一键极速挂载 (全量自动备份现有目录并建立软链)"
echo " B) 仅补挂后续新增客户端 (--group extra, 幂等, 不动既有挂载)"
echo " q) 退出"
echo "============================================================"
read -p "请输入选项 [1-9, 10, A, B, q]: " choice

link_target() {
    local target_dir="$1"
    local agent_name="$2"
    echo "正在为 $agent_name 配置 [$target_dir]..."
    if [ -L "$target_dir" ]; then
        local current
        current="$(readlink "$target_dir")"
        if [ "$current" = "$SOURCE_ALL" ]; then
            echo "  ✅ 已是正确的软链，跳过"
            return 0
        fi
        rm "$target_dir"
    elif [ -d "$target_dir" ]; then
        local backup="${target_dir}.bak.$(date +%Y%m%d%H%M%S)"
        echo "  📦 备份现有目录到: $backup"
        mv "$target_dir" "$backup"
    elif [ -f "$target_dir" ]; then
        rm "$target_dir"
    fi
    mkdir -p "$(dirname "$target_dir")"
    ln -s "$SOURCE_ALL" "$target_dir"
    echo "  🎉 成功挂载 -> $target_dir"
}

case "$choice" in
    1)
        link_target "$HOME/.claude/skills" "Claude Code"
        ;;
    2)
        link_target "$HOME/.codex/skills" "OpenAI Codex"
        ;;
    3)
        link_target "$HOME/.gemini/config/skills" "Gemini CLI"
        link_target "$HOME/.gemini/antigravity/skills" "Antigravity"
        ;;
    4)
        link_target "$HOME/Library/Application Support/dsh-desktop/harness/skills" "DSH Desktop"
        link_target "$HOME/Library/Application Support/tokenworks-electron/dsh/skills" "DSH TokenWorks Desktop"
        link_target "$HOME/.dsh/skills" "DSH CLI"
        link_target "$HOME/Documents/deepseek-harness/skills" "DeepSeek Harness Root"
        link_target "$HOME/Documents/deepseek-harness/default-workspace/skills" "DeepSeek Workspace"
        ;;
    5)
        link_target "$HOME/.qoder/skills" "Qoder Home"
        link_target "$HOME/Library/Application Support/Qoder/skills" "Qoder AppSupport"
        link_target "$HOME/.qoderwork/skills" "QoderWork Home"
        link_target "$HOME/Library/Application Support/QoderWork/skills" "QoderWork AppSupport"
        ;;
    6)
        link_target "$HOME/.kimi/skills" "Kimi Home"
        link_target "$HOME/.kimi-work/skills" "Kimi Work"
        link_target "$HOME/Library/Application Support/Kimi/skills" "Kimi AppSupport"
        link_target "$HOME/Library/Application Support/kimi-desktop/skills" "Kimi Desktop AppSupport"
        ;;
    7)
        echo "Qwen 桌面版技能根由应用自管 (qwen-agent/<instance>/skills + 云端同步)，本脚本不挂载。"
        echo "旧的三条候选路径已于 2026-11-11 验证为惰性并删除；详见 README「挂载覆盖」。"
        ;;
    8)
        link_target "$HOME/.doubao/skills" "Doubao Home"
        link_target "$HOME/Library/Application Support/Doubao/skills" "Doubao AppSupport"
        ;;
    9)
        link_target "$HOME/.cursor/skills" "Cursor IDE"
        link_target "$HOME/.windsurf/skills" "Windsurf IDE"
        link_target "$HOME/.continue/skills" "Continue Extension"
        link_target "$HOME/.trae/skills" "Trae IDE"
        ;;
    10|[bB])
        # WorkBuddy / Kimi Code 使用 per-entry 模式（客户端在 skills 目录内保存自身状态），
        # 必须走 Python 实现；bash 的 link_target 只做整目录软链。
        echo "正在补挂后续新增客户端 (幂等)..."
        python3 "$(dirname "$0")/link_all_agents.py" --group extra
        ;;
    [aA])
        echo "正在执行全客户端全量挂载..."
        python3 "$(dirname "$0")/link_all_agents.py"
        ;;
    *)
        echo "已取消操作。"
        ;;
esac

# Antigravity uses a separate global discovery root.
# Use link_all_agents.py to maintain both Gemini roots.
#
# 挂载模式说明 (见 link_all_agents.py):
#   dir     — <root> 整体软链到 all_skills；客户端把该目录当作纯技能目录时使用。
#   entries — 在 <root> 内按技能逐个建软链，保留客户端自己的文件
#             (WorkBuddy 的 .*_migration.json 迁移标记、Kimi Code 的 .system/)。
#   WorkBuddy 与 Kimi Code 只能使用 entries 模式，请勿用 link_target 直接整目录替换。