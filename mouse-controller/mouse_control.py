#!/usr/bin/env python3
"""Mouse control tool using pyautogui. Move, click, drag, scroll, query position."""

import sys
import json
import argparse
import time
import pyautogui

pyautogui.FAILSAFE = True  # Move to (0,0) to abort


def cmd_position(args):
    pos = pyautogui.position()
    screen = pyautogui.size()
    result = {"x": pos.x, "y": pos.y, "screen_w": screen.width, "screen_h": screen.height}
    print(json.dumps(result))


def cmd_move(args):
    if args.x is not None and args.y is not None:
        pyautogui.moveTo(args.x, args.y, duration=args.duration)
    elif args.dx is not None or args.dy is not None:
        pyautogui.moveRel(args.dx or 0, args.dy or 0, duration=args.duration)
    else:
        print("Error: need --x/--y (absolute) or --dx/--dy (relative)", file=sys.stderr)
        sys.exit(1)
    print(json.dumps({"x": pyautogui.position().x, "y": pyautogui.position().y}))


def cmd_click(args):
    x, y = args.x, args.y
    button = args.button
    if args.double:
        if x is not None and y is not None:
            pyautogui.doubleClick(x, y, button=button)
        else:
            pyautogui.doubleClick(button=button)
        action = "double-click"
    else:
        if x is not None and y is not None:
            pyautogui.click(x, y, button=button)
        else:
            pyautogui.click(button=button)
        action = "click"
    pos = pyautogui.position()
    print(json.dumps({"action": action, "button": button, "x": pos.x, "y": pos.y}))


def cmd_drag(args):
    pyautogui.moveTo(args.x1, args.y1, duration=args.duration)
    pyautogui.drag(args.x2 - args.x1, args.y2 - args.y1, duration=args.duration, button=args.button)
    pos = pyautogui.position()
    print(json.dumps({"action": "drag", "from": [args.x1, args.y1], "to": [pos.x, pos.y]}))


def cmd_scroll(args):
    pyautogui.scroll(args.amount)
    if args.x is not None and args.y is not None:
        pyautogui.moveTo(args.x, args.y, duration=0.1)
        pyautogui.scroll(args.amount)


def cmd_typewrite(args):
    if args.text:
        pyautogui.typewrite(args.text, interval=args.interval)
    print(json.dumps({"action": "type", "text": args.text}))


def cmd_hotkey(args):
    keys = args.keys.split("+")
    pyautogui.hotkey(*[k.strip() for k in keys])
    print(json.dumps({"action": "hotkey", "keys": args.keys}))


def cmd_screenshot(args):
    img = pyautogui.screenshot()
    path = args.output or "screenshot.png"
    img.save(path)
    print(json.dumps({"action": "screenshot", "path": path, "size": list(img.size)}))


def main():
    parser = argparse.ArgumentParser(description="Mouse control via pyautogui")
    sub = parser.add_subparsers(dest="command", help="Commands")

    # position
    sub.add_parser("pos", help="Get current mouse position")

    # move
    p_move = sub.add_parser("move", help="Move mouse")
    p_move.add_argument("--x", type=int)
    p_move.add_argument("--y", type=int)
    p_move.add_argument("--dx", type=int)
    p_move.add_argument("--dy", type=int)
    p_move.add_argument("--duration", "-d", type=float, default=0.3)

    # click
    p_click = sub.add_parser("click", help="Click mouse")
    p_click.add_argument("--x", type=int)
    p_click.add_argument("--y", type=int)
    p_click.add_argument("--button", "-b", choices=["left", "right", "middle"], default="left")
    p_click.add_argument("--double", action="store_true")

    # drag
    p_drag = sub.add_parser("drag", help="Drag from (x1,y1) to (x2,y2)")
    p_drag.add_argument("x1", type=int)
    p_drag.add_argument("y1", type=int)
    p_drag.add_argument("x2", type=int)
    p_drag.add_argument("y2", type=int)
    p_drag.add_argument("--button", "-b", choices=["left", "right", "middle"], default="left")
    p_drag.add_argument("--duration", "-d", type=float, default=0.5)

    # scroll
    p_scroll = sub.add_parser("scroll", help="Scroll mouse wheel")
    p_scroll.add_argument("amount", type=int, help="Positive=up, negative=down")
    p_scroll.add_argument("--x", type=int)
    p_scroll.add_argument("--y", type=int)

    # type
    p_type = sub.add_parser("type", help="Type text at keyboard focus")
    p_type.add_argument("text")
    p_type.add_argument("--interval", "-i", type=float, default=0.05)

    # hotkey
    p_hk = sub.add_parser("hotkey", help="Press key combination")
    p_hk.add_argument("keys", help="e.g. 'ctrl+c', 'alt+tab', 'ctrl+shift+esc'")

    # screenshot
    p_shot = sub.add_parser("screenshot", help="Take screenshot")
    p_shot.add_argument("--output", "-o", help="Output path")

    args = parser.parse_args()
    if not args.command:
        parser.print_help()
        return

    commands = {
        "pos": cmd_position,
        "move": cmd_move,
        "click": cmd_click,
        "drag": cmd_drag,
        "scroll": cmd_scroll,
        "type": cmd_typewrite,
        "hotkey": cmd_hotkey,
        "screenshot": cmd_screenshot,
    }
    commands[args.command](args)


if __name__ == "__main__":
    main()
