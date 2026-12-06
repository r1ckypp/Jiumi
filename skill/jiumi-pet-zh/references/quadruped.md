# 四足角色的拎起与落地

先定体型和身份特征：胸有多深、腹部离地多高、脚掌多宽，以及口鼻、耳朵、尾巴和一件标志性配饰。柯基长身短腿，英短宽胸圆爪，缅因的蓬毛和大尾巴需要额外留白。用户指定已有角色时，按要求保留其辨识特征。

一次生成同一角色的六个完整姿势，透明背景，三列两行，从左往右读。固定朝向、四分之三视角、头部大小、光线、花纹和配饰位置；每格留足空隙，省去地面阴影。四肢从肩胛和臀部自然过渡到毛茸茸的脚掌，远侧腿略有遮挡，在桌宠实际尺寸下仍要能看清姿势。

| PNG 文件名 | 要画什么 |
| --- | --- |
| stand.png | 放松站立，四爪承重。 |
| dangle.png | 胸腹悬空，前爪自然垂下，后腿微弯。 |
| swing.png | 保持拎起位置，四爪和尾巴向另一侧轻摆。 |
| reach.png | 刚松手，前爪向下伸，后腿仍收着。 |
| contact.png | 前爪先承重，后躯还在下落。 |
| crouch.png | 四爪落地，胸和臀一起沉低，然后起身。 |

六张并排看：头和配饰要稳定，关节要柔和，爪子不能粘连，落地和悬空轮廓应当一眼可辨。个别姿势或肢体不对就重画该帧。切出完整轮廓，保留须毛、尾尖与配饰，清掉残余底色。全部用同一比例缩放、同一透明画布（例如 320 × 310）。横向用肩部对齐，站立、触地、蹲低对齐承重爪的地面线，两张悬空图对齐上身拎起点。避免按每帧尾巴的包围盒分别放大居中，导致脸部跳动。

在解压后的 Skill 目录运行，用实际路径替换示例。第一个命令把六张 PNG 编成内嵌动作帧和互动状态机。悬空时循环两帧，松手播放伸爪，再进入触地、蹲低、站稳。

```sh
python3 quadruped.py poses build
python3 pet.py create "Momo" --language zh-CN --image poses/stand.png --performance performance.json --html-only --output preview
```

按[角色制作清单](performance.md)写 performance.json，将 clips 填为 "build/clips.json"。把 pet.grab、pet.release、release.complete 分别绑定 held、release、landing；画好抚摸帧后再把 pet.tap 绑定到 pet。已有角色可使用原 UUID 和编译出的 pickup.json、clips.json 运行 install-module。

如需被摸表演，可在 stand.png 旁添加 notice.png 和 nuzzle.png。第一张画察觉触摸的反应，第二张用眯眼、抬脸等表情配合耳朵、脸颊、爪子或尾巴的小动作。对齐站姿大小和支撑爪；编译器会把这两张加入 pet 动作，表演后回到站立。
