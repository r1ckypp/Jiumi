# 从角色体型到可试玩的桌宠

先选一个能认出角色的中立姿势，固定视角、头身比例、配饰和光源，再画整组透明 PNG。按动作选重心和支点。

| 体型 | 被摸 | 悬空、松手与触地 |
| --- | --- | --- |
| 人形 | 眼神跟随，歪头或抬手 | 悬空时肩和髋带动四肢，松手时张臂找平衡，落地屈膝再站稳。需要关节轨道时查[分件指南](articulation.md)。 |
| 四足 | 眯眼、抬脸，带动耳朵或尾巴 | 前爪垂下、后腿收起，松手伸爪，触地时胸腹下沉。可用[四足姿势模板](quadruped.md)。 |
| 蔬果、团子、软体 | 叶尖、果柄或身体向触点靠拢，配合表情 | 按材质画形变。软果冻落地会压扁回弹，硬壳角色可用倾身和配饰惯性表现冲击。 |
| 翼形、长尾及其他 | 选角色实际拥有的部位回应触摸 | 分别安排躯干、翅尖、尾尖的先后动作；用轮廓区分悬挂、下落和承重。 |

所有帧共用透明画布和缩放比例。站立和落地对齐脚底，悬挂对齐拎起点。在桌宠显示尺寸下逐帧检查肢体、配饰和边缘，再写制作清单。下面的 performance.json 描述一只只完成待机和抚摸的小梨。帧路径相对清单，可多次引用同一 PNG。

```json
{
  "id": "little-pear",
  "bodyType": "果冻软体",
  "clips": {
    "idle": {"frameMs": 400, "loop": true, "frames": ["stand.png", "blink.png"]},
    "nuzzle": {"frameMs": 160, "loop": false, "frames": ["look-up.png", "smile.png", "stand.png"]}
  },
  "events": {"pet.tap": "nuzzle"}
}
```

```sh
python3 pet.py create "小梨" --image art/stand.png --performance art/performance.json --language zh-CN --html-only --output delivery
```

做完拎起帧后可绑定 pet.grab；松手用 pet.release，松手片段播完进入落地用 release.complete。agent.completed 可绑定任务完成反馈。只填写已有帧的动作及对应事件。只有原画时可用空的 clips 和 events。已有 quadruped.py 生成的动作时，clips 也可填相对路径，例如 "build/clips.json"。

打开返回的 preview，点击并按住拖动，核对手感和回到待机的顺序。package 指向可继续编辑的独立角色 JSON，内嵌 PNG、体型、动作列表和事件绑定。导出桌宠 HTML，断网重新打开，重复同样的操作；确认动作菜单和 JSON 一致，未制作的动作不会出现。
