#!/usr/bin/env python3
"""將 data.json 與 CHANGELOG.md 轉換為專供 Google Drive + Gemini Gem 讀取的 Markdown 攻略知識庫。"""
from __future__ import annotations

import json
from pathlib import Path

TIER_LABEL = {"prismatic": "稜鏡", "gold": "金級", "silver": "銀級"}


def main() -> None:
    root = Path(__file__).resolve().parent
    data_path = root / "data.json"
    changelog_path = root / "CHANGELOG.md"
    out_path = root / "ARAM-Mayhem-Gem-Knowledge.md"

    data = json.loads(data_path.read_text(encoding="utf-8"))
    aug_map = {a["id"]: a for a in data.get("augments", [])}

    patch = data.get("patch", "")
    version = data.get("version", "")
    champions = data.get("champions", [])
    augments = data.get("augments", [])

    lines: list[str] = [
        f"# 英雄聯盟《隨機單中：大混戰 (ARAM: Mayhem)》全英雄極速攻略知識庫（Patch {patch}）",
        "",
        f"- **資料版本**：台服 Data Dragon `{version}` / Patch `{patch}`",
        f"- **收錄範圍**：共 `{len(champions)}` 位英雄、`{len(augments)}` 個增幅裝置",
        "- **模式核心規則**：無符文系統、建議必帶閃現；角色於 Lv.3 / Lv.7 / Lv.11 / Lv.15 回泉水（陣亡重生）時進行增幅裝置三選一。",
        "- **三選一比對原則**（供 Gemini 回答玩家三選一時使用）：",
        "  1. 若選項為該英雄當前流派各階級**首位（標註 ★必拿）**，優先度最高（T0 秒鎖）。",
        "  2. 次選列於該流派推薦清單中之增幅裝置。",
        "  3. 若三個選項皆不在推薦清單內，比對增幅標籤（tags）與英雄流派標籤（tags）的重疊數量；重疊 2 項以上為高度契合，0 項則建議重骰（Reroll）。",
        "  4. 同等契合度下，階級優先度為：稜鏡 (Prismatic) > 金級 (Gold) > 銀級 (Silver)。",
        "",
        "---",
        "",
        "## 一、全增幅裝置圖鑑（Augments）",
        "",
    ]

    for tier_key in ("prismatic", "gold", "silver"):
        t_lbl = TIER_LABEL[tier_key]
        lines.append(f"### {t_lbl}級 ({tier_key.capitalize()})")
        for a in augments:
            if a.get("tier") != tier_key:
                continue
            tags_str = ", ".join(a.get("tags") or [])
            lines.append(
                f"- **{a['name']}** (`{a.get('en', '')}` / id: `{a['id']}`)｜標籤：`{tags_str}`｜效果：{a.get('desc', '')}"
            )
        lines.append("")

    lines.extend([
        "---",
        "",
        f"## 二、全 {len(champions)} 位英雄出裝與增幅攻略（依 OP.GG 排名排序）",
        "",
    ])

    for c in champions:
        aliases = "、".join(c.get("aliases") or [])
        roles = "・".join(c.get("roles") or [])
        depth = "深度攻略" if c.get("isDeep") else "基礎推薦"
        alias_part = f"｜俗稱：{aliases}" if aliases else ""
        lines.append(
            f"### #{c.get('rank', '-')} {c['nameZh']} ({c['nameEn']} / {c.get('titleZh', '')}) — {c.get('tier', '-')} 梯隊 [{depth}]"
        )
        lines.append(f"- 定位：{roles}{alias_part}")

        for idx, b in enumerate(c.get("builds") or [], 1):
            starter = " + ".join(b.get("starter") or [])
            core = " → ".join(b.get("core") or [])
            sit_parts = [f"{s['item']}({s['when']})" for s in (b.get("situational") or [])]
            sit_str = "、".join(sit_parts)
            b_tags = ", ".join(b.get("tags") or [])

            def fmt_augs(tier_k: str) -> str:
                ids = (b.get("augments") or {}).get(tier_k) or []
                names = []
                for i, aid in enumerate(ids):
                    nm = aug_map.get(aid, {}).get("name", aid)
                    names.append(f"★{nm}" if i == 0 else nm)
                return "、".join(names) if names else "無"

            lines.append(f"- **流派 {idx}：{b.get('name', '')}**（{b.get('styleTag', '')}｜流派標籤：`{b_tags}`）")
            lines.append(
                f"  - 技能與召喚師：主點 `{b.get('skillMax', '')}`（前3等 `{b.get('skillLv3', '')}`）｜召喚師：`{b.get('summoners', '')}`"
            )
            lines.append(f"  - 出裝：起手 `{starter}` ｜ 鞋子 `{b.get('boots', '')}` ｜ 核心三件 `{core}`")
            if sit_str:
                lines.append(f"  - 後續情境裝：{sit_str}")
            lines.append(
                f"  - 推薦增幅：稜鏡【{fmt_augs('prismatic')}】｜金級【{fmt_augs('gold')}】｜銀級【{fmt_augs('silver')}】"
            )
            for tip in (b.get("tips") or []):
                lines.append(f"  - 實戰技巧：{tip}")
        lines.append("")

    if changelog_path.exists():
        lines.extend([
            "---",
            "",
            "## 三、近期版本更新紀錄",
            "",
            changelog_path.read_text(encoding="utf-8").strip(),
            "",
        ])

    out_path.write_text("\n".join(lines), encoding="utf-8")
    print(f"Generated {out_path.name} ({out_path.stat().st_size:,} bytes)")


if __name__ == "__main__":
    main()
