import win32api
import win32con
import keyboard
import json
import time
import winsound
import ctypes

print("=" * 60)
print("操作录制工具 (底层API版)")
print("=" * 60)
print("\n使用说明:")
print("1. 准备好游戏(站好位置,视角对准铁砧)")
print("2. 把名字复制到剪贴板")
print("3. 按 F8 开始录制")
print("4. 手动操作完整流程(记得最后转回铁砧中心)")
print("5. 按 F8 停止录制")
print("\n注意: 只录制鼠标左右移动量(dx)和点击/按键")
print("=" * 60)

recording = False
actions = []
start_time = None
last_x = None


def beep():
    winsound.Beep(1000, 300)


def get_mouse_pos():
    """获取鼠标位置"""
    class POINT(ctypes.Structure):
        _fields_ = [("x", ctypes.c_long), ("y", ctypes.c_long)]
    pt = POINT()
    ctypes.windll.user32.GetCursorPos(ctypes.byref(pt))
    return pt.x, pt.y

# 监控鼠标移动


def monitor_mouse():
    """监控鼠标移动"""
    global last_x

    while recording:
        x, y = get_mouse_pos()

        if last_x is not None and x != last_x:
            dx = x - last_x
            # 只记录横向移动
            if abs(dx) > 1:
                current_time = time.time() - start_time
                actions.append({
                    'type': 'mouse_move',
                    'dx': dx,
                    'time': current_time
                })

        last_x = x
        time.sleep(0.01)


def on_f8():
    """F8切换录制状态"""
    global recording, start_time, last_x

    if not recording:
        # 开始录制
        recording = True
        start_time = time.time()
        last_x = None
        actions.clear()
        beep()
        print("\n>>> 开始录制! 请操作...")

        # 启动鼠标监控线程
        import threading
        threading.Thread(target=monitor_mouse, daemon=True).start()
    else:
        # 停止录制
        recording = False
        beep()
        beep()
        print(f"\n>>> 录制结束! 共录制 {len(actions)} 个动作")

        # 保存
        with open('actions.json', 'w', encoding='utf-8') as f:
            json.dump(actions, f, indent=2)

        print(f"✓ 已保存到: actions.json")
        if actions:
            print(f"总时长: {actions[-1]['time']:.1f} 秒")
        print("\n下一步: 运行 replay.py 回放")

# 监听键盘


def on_key(event):
    """监听所有按键"""
    global recording, start_time

    if recording and start_time:
        current_time = time.time() - start_time

        # 记录按键（排除F8本身）
        if event.name != 'f8':
            actions.append({
                'type': 'keyboard',
                'key': event.name,
                'event_type': event.event_type,  # 'down' or 'up'
                'time': current_time
            })


# 注册F8热键
keyboard.add_hotkey('f8', on_f8)

# 监听所有按键
keyboard.hook(on_key)

print("\n等待按 F8 开始录制...")
print("(按 Ctrl+C 退出)")

try:
    keyboard.wait()
except KeyboardInterrupt:
    print("\n\n录制工具已退出")
