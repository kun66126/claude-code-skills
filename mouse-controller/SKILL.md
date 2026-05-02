---
name: mouse-controller
description: Use when needing to control the mouse, click on screen elements, move the cursor, drag and drop, scroll, type text, or send keyboard shortcuts. Also use with screen-reader to find and interact with on-screen elements.
---

# Mouse Controller

Control mouse and keyboard via pyautogui. Move, click, drag, scroll, type, and send hotkeys.

FAILSAFE: move mouse to top-left corner (0,0) to instantly abort any action.

## Quick Reference

| Command | Description |
|---------|-------------|
| `pos` | Get current mouse position |
| `move --x X --y Y` | Move to absolute position |
| `move --dx DX --dy DY` | Move relative to current |
| `click` | Left click at current position |
| `click --x X --y Y` | Left click at position |
| `click -b right` | Right click |
| `click --double` | Double click |
| `drag X1 Y1 X2 Y2` | Drag from start to end |
| `scroll N` | Scroll (positive=up, negative=down) |
| `type "text"` | Type text at keyboard focus |
| `hotkey "ctrl+c"` | Send key combination |
| `screenshot` | Take screenshot |

## Common Patterns

### Click by coordinates
```bash
python ~/.claude/skills/mouse-controller/mouse_control.py click --x 500 --y 300
```

### Slow move then click (safer, easier to abort)
```bash
python ~/.claude/skills/mouse-controller/mouse_control.py move --x 500 --y 300 -d 1.0
python ~/.claude/skills/mouse-controller/mouse_control.py click
```

### Drag and drop
```bash
python ~/.claude/skills/mouse-controller/mouse_control.py drag 100 200 500 600 -d 0.8
```

### Scroll at position
```bash
python ~/.claude/skills/mouse-controller/mouse_control.py scroll -3 --x 500 --y 300
```

### Copy then paste
```bash
python ~/.claude/skills/mouse-controller/mouse_control.py hotkey "ctrl+c"
python ~/.claude/skills/mouse-controller/mouse_control.py hotkey "ctrl+v"
```

## Dependencies

`pip install pyautogui`

## Safety

- FAILSAFE is ON: `move --x 0 --y 0` or manually slam mouse to top-left corner to abort
- Use `--duration` with higher values for visible, interruptible movement
- Combine with `screen-reader` skill to locate elements before clicking
