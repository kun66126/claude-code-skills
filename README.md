# Claude Code 技能集

为 Claude Code 打造的屏幕交互技能，让 AI 助手能够**看见屏幕**并**操控键鼠**。

## 包含的技能

### 1. screen-reader（屏幕阅读器）

截取屏幕并使用 EasyOCR 识别屏幕上的文字（支持中英文）。

**适用场景：**
- 让 Claude 看到当前屏幕内容
- 识别应用程序界面上的文字
- 根据屏幕内容进行调试分析
- 配合 mouse-controller 定位可点击元素

```bash
# 全屏截图 + OCR
python screen_capture.py

# 区域截图 + OCR
python screen_capture.py --region 0 0 800 600

# 仅输出纯文本
python screen_capture.py -f text-only -n 20
```

### 2. mouse-controller（键鼠控制器）

基于 pyautogui，控制鼠标移动、点击、拖拽、滚轮以及键盘输入。

**适用场景：**
- 远程操控桌面应用程序
- 自动化重复性点击任务
- 配合 screen-reader 实现「看图—定位—点击」闭环
- 发送键盘快捷键组合

```bash
# 获取鼠标位置
python mouse_control.py pos

# 移动到坐标并点击
python mouse_control.py move --x 500 --y 300 -d 0.5
python mouse_control.py click

# 拖拽
python mouse_control.py drag 100 200 500 600

# 滚轮滚动
python mouse_control.py scroll -3

# 发送快捷键
python mouse_control.py hotkey "ctrl+c"
```

## 安装

两个技能依赖不同的 Python 库：

```bash
# screen-reader 依赖
pip install pillow easyocr

# mouse-controller 依赖
pip install pyautogui

# 一次性全部安装
pip install pillow easyocr pyautogui
```

> **注意：** EasyOCR 首次运行会自动下载模型文件（约 100MB），后续使用缓存，不再下载。

## 使用方法

将技能目录复制到 Claude Code 的 skills 目录：

```bash
cp -r screen-reader ~/.claude/skills/
cp -r mouse-controller ~/.claude/skills/
```

重启 Claude Code 会话，技能会自动加载。之后在对话中直接说：

- 「读一下我的屏幕」
- 「点击屏幕上的 XXX 按钮」
- 「帮我把鼠标移到左上角」

Claude 会自动调用对应技能完成任务。

## 安全提示

- `mouse-controller` 启用了 pyautogui 的 FAILSAFE：将鼠标快速甩到**屏幕左上角 (0, 0)** 即可立即中止任何操作
- 使用 `-d` 参数增加移动时间，给自己留下反应窗口
- 执行鼠标操作前请确认坐标正确

## 系统要求

- Windows / macOS / Linux
- Python 3.8+
- 屏幕分辨率：无限制

## 许可

MIT License
