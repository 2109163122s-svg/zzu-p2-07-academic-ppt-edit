# 学术 PPT 生成与编辑 Skill

本 Skill 面向**学术 PPT 生成与编辑**任务，支持从论文/大纲生成或按审稿/导师意见精准修改可编辑 `.pptx` 文件，守住数值、图注、版式与页序一致性。

## 目录结构
- `SKILL.md`：Skill 主工作流、版式约束与异常处置。
- `scripts/verify_ppt.py`：`.pptx` 完整性、空占位符与文本溢出自检脚本。
- `examples/`：最小示例。

## 快速校验
```bash
python scripts/verify_ppt.py <path/to/deck.pptx>
```
