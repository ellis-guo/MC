import json
import time
import winsound
import win32api
import win32con
import keyboard as kb
import sys

print("=" * 60)
print("操作回放工具")
print("=" * 60)

# 读取录制文件
try:
    with open('actions.json', 'r', encoding='utf-8') as f:
        actions = json.load(f)
    print(f"\n✓ 已加载录制文件: {len(actions)} 个动作")
    print(f"总时长: {actions[-1]['time']:.1f} 秒")
except FileNotFoundError:
    print("\n错误: 找不到 actions.json 文件")
    print("请先运行 recorder.py 录制操作")
    sys.exit(1)

# 配置
LOOP_COUNT = int(input("\n请输入循环次数 (如27): "))
stop_flag = False


def beep_short():
    winsound.Beep(1000, 200)


def beep_alert():
    for _ in range(3):
        winsound.Beep(1500, 150)
        time.sleep(0.1)


def emergency_stop():
    global stop_flag
    stop_flag = True
    print("\n!!! 紧急停止 !!!")
    beep_alert()


# 设置紧急停止键
kb.add_hotkey('ctrl+shift+q', emergency_stop)


def replay_actions():
    """回放一次操作"""
    start_time = time.time()
    last_action_time = 0

    for action in actions:
        if stop_flag:
            return False

        # 等待到动作的时间点
        wait_time = action['time'] - last_action_time
        if wait_time > 0:
            time.sleep(wait_time)

        # 执行动作
        if action['type'] == 'mouse_move':
            # 使用win32api回放
            win32api.mouse_event(win32con.MOUSEEVENTF_MOVE,
                                 action['dx'], 0, 0, 0)

        elif action['type'] == 'mouse_click':
            if action['pressed']:
                if 'left' in action['button']:
                    win32api.mouse_event(
                        win32con.MOUSEEVENTF_LEFTDOWN, 0, 0, 0, 0)
                elif 'right' in action['button']:
                    win32api.mouse_event(
                        win32con.MOUSEEVENTF_RIGHTDOWN, 0, 0, 0, 0)
            else:
                if 'left' in action['button']:
                    win32api.mouse_event(
                        win32con.MOUSEEVENTF_LEFTUP, 0, 0, 0, 0)
                elif 'right' in action['button']:
                    win32api.mouse_event(
                        win32con.MOUSEEVENTF_RIGHTUP, 0, 0, 0, 0)

        elif action['type'] == 'keyboard':
            # 根据event_type决定是按下还是释放
            if action.get('event_type') == 'down':
                kb.press(action['key'])
            elif action.get('event_type') == 'up':
                kb.release(action['key'])
            else:
                # 旧格式兼容
                kb.press_and_release(action['key'])

        last_action_time = action['time']

    return True


print("\n准备工作:")
print("  1. 切换到游戏")
print("  2. 站好位置，视角对准铁砧")
print("  3. 确保左箱子已补货")
print("  4. 把物品名称复制到剪贴板")
print("\n安全提示:")
print("  - 按 Ctrl+Shift+Q 随时停止")

input("\n按 Enter 开始...")

beep_alert()
print("\n5秒后开始回放...")
for i in range(5, 0, -1):
    print(f"{i}...")
    time.sleep(1)

# 执行循环
beep_alert()
print("\n开始执行...")

start_time = time.time()

for i in range(1, LOOP_COUNT + 1):
    if stop_flag:
        print("\n程序已停止")
        break

    print(f"\n>>> 第 {i}/{LOOP_COUNT} 次循环")
    success = replay_actions()

    if not success:
        break

    beep_short()
    time.sleep(0.5)

# 完成
elapsed = time.time() - start_time
print("\n" + "=" * 60)
print(f"完成! 执行了 {i} 次循环")
print(f"总耗时: {elapsed:.1f} 秒")
print("=" * 60)
beep_alert()
