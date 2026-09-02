import win32api
import win32con
import time
import winsound
import keyboard
import sys

# ==================== 配置参数 ====================
# 游戏画面中的相对移动（打开容器）
LEFT_DX = -150   # 转向左箱子
RIGHT_DX = 150   # 转向右箱子

# 界面内的相对移动
LEFT_CHEST_TO_SLOT = (-90, -80)   # 左箱子：光标→箱子第一格
ANVIL_TO_INV = (147, 133)           # 铁砧：光标→背包第一格
INV_TO_NAME = (0, -265)             # 铁砧：背包第一格→命名框
NAME_TO_OUTPUT = (-35, 52)          # 铁砧：命名框→输出槽

# 延迟时间（秒）
DELAY = 1.0

# 循环次数
LOOP_COUNT = 1

# ==================== 全局变量 ====================
stop_flag = False

# ==================== 工具函数 ====================


def beep_short():
    """短哔"""
    winsound.Beep(1000, 200)


def beep_long():
    """长哔"""
    winsound.Beep(800, 500)


def beep_alert():
    """提醒音"""
    for _ in range(3):
        winsound.Beep(1500, 150)
        time.sleep(0.1)


def mouse_move_relative(dx, dy):
    """相对移动鼠标"""
    win32api.mouse_event(win32con.MOUSEEVENTF_MOVE, dx, dy, 0, 0)


def reset_cursor_to_center():
    """
    强制重置鼠标到屏幕中央
    原因：mouse_event会改变Windows系统的鼠标位置
    即使游戏界面显示光标在中央，系统位置可能已偏移
    """
    import ctypes
    user32 = ctypes.windll.user32
    screen_width = user32.GetSystemMetrics(0)
    screen_height = user32.GetSystemMetrics(1)
    cx, cy = screen_width // 2, screen_height // 2
    user32.SetCursorPos(cx, cy)


def mouse_move_absolute(x, y):
    """移动鼠标到绝对坐标"""
    win32api.SetCursorPos((x, y))


def mouse_click_left():
    """左键点击"""
    win32api.mouse_event(win32con.MOUSEEVENTF_LEFTDOWN, 0, 0, 0, 0)
    time.sleep(0.05)
    win32api.mouse_event(win32con.MOUSEEVENTF_LEFTUP, 0, 0, 0, 0)


def mouse_click_right():
    """右键点击"""
    win32api.mouse_event(win32con.MOUSEEVENTF_RIGHTDOWN, 0, 0, 0, 0)
    time.sleep(0.05)
    win32api.mouse_event(win32con.MOUSEEVENTF_RIGHTUP, 0, 0, 0, 0)


def mouse_shift_click_left():
    """Shift+左键"""
    keyboard.press('shift')
    time.sleep(0.05)
    mouse_click_left()
    time.sleep(0.05)
    keyboard.release('shift')


def emergency_stop():
    """紧急停止处理"""
    global stop_flag
    stop_flag = True
    print("\n!!! 紧急停止 - 程序即将退出 !!!")
    beep_alert()

# ==================== 主流程 ====================


def single_cycle(item_name, cycle_num):
    """单次循环"""
    global stop_flag

    if stop_flag:
        print("\n程序已停止")
        sys.exit(0)

    print(f"\n>>> 开始第 {cycle_num} 次循环")

    # 如果是第一次循环，多等2秒确保游戏准备好接收输入
    if cycle_num == 1:
        print("  等待游戏准备...")
        time.sleep(2.0)

    # Step 1: 左箱子拿铁粒
    print("  [1/3] 左箱子拿铁粒...")
    mouse_move_relative(LEFT_DX, 0)  # 转向左箱子
    time.sleep(1.0)
    mouse_click_right()  # 打开箱子
    time.sleep(DELAY)

    reset_cursor_to_center()  # 重置到屏幕中央（修正系统鼠标位置）
    time.sleep(0.2)

    mouse_move_relative(*LEFT_CHEST_TO_SLOT)  # 移到箱子第一格
    time.sleep(1.0)
    mouse_shift_click_left()  # 拿铁粒
    time.sleep(1.0)

    keyboard.press_and_release('r')  # 整理箱子
    time.sleep(1.0)
    keyboard.press_and_release('esc')  # 关闭箱子
    time.sleep(DELAY)

    # 等待3秒确保游戏准备好接收下一个输入
    time.sleep(2.0)

    mouse_move_relative(RIGHT_DX, 0)  # 转回中心
    time.sleep(1.0)

    if stop_flag:
        print("\n程序已停止")
        sys.exit(0)

    # Step 2: 铁砧改名
    print("  [2/3] 铁砧改名...")
    mouse_click_right()  # 打开铁砧
    time.sleep(DELAY)

    reset_cursor_to_center()  # 重置到屏幕中央
    time.sleep(0.2)

    mouse_move_relative(*ANVIL_TO_INV)  # 移到背包第一格
    time.sleep(1.0)
    mouse_shift_click_left()  # 放铁粒到铁砧
    time.sleep(1.0)

    mouse_move_relative(*INV_TO_NAME)  # 移到命名框
    time.sleep(1.0)
    mouse_click_left()  # 激活命名框
    time.sleep(1.0)

    # 清空命名框
    keyboard.press_and_release('backspace')
    time.sleep(0.5)
    keyboard.press_and_release('backspace')
    time.sleep(1.0)

    # 输入名字
    keyboard.write(item_name)
    time.sleep(1.0)

    mouse_move_relative(*NAME_TO_OUTPUT)  # 移到输出槽
    time.sleep(1.0)
    mouse_shift_click_left()  # 拿改名后的铁粒
    time.sleep(1.0)

    keyboard.press_and_release('esc')  # 关闭铁砧
    time.sleep(DELAY)

    # 等待3秒确保游戏准备好接收下一个输入
    time.sleep(2.0)

    if stop_flag:
        print("\n程序已停止")
        sys.exit(0)

    # Step 3: 右箱子放铁粒
    print("  [3/3] 右箱子放铁粒...")
    mouse_move_relative(RIGHT_DX, 0)  # 转向右箱子
    time.sleep(1.0)
    mouse_click_right()  # 打开箱子
    time.sleep(DELAY)

    reset_cursor_to_center()  # 重置到屏幕中央
    time.sleep(0.2)

    mouse_move_relative(*ANVIL_TO_INV)  # 移到背包第一格（和铁砧界面一样）
    time.sleep(1.0)
    mouse_shift_click_left()  # 放铁粒
    time.sleep(1.0)

    keyboard.press_and_release('esc')  # 关闭箱子
    time.sleep(DELAY)

    # 等待3秒确保游戏准备好接收下一个输入
    time.sleep(2.0)

    mouse_move_relative(LEFT_DX, 0)  # 转回中心
    time.sleep(1.0)

    print(f"  ✓ 第 {cycle_num} 次循环完成")
    beep_short()


def main():
    """主函数"""
    # 设置Ctrl+Shift+Q为紧急停止键
    keyboard.add_hotkey('ctrl+shift+q', emergency_stop)

    print("=" * 60)
    print("Minecraft 铁粒自动改名脚本")
    print("=" * 60)
    print("\n安全提示:")
    print("  - 按 Ctrl+Shift+Q 随时紧急停止")
    print(f"  - 本次循环: {LOOP_COUNT}次")
    print("\n" + "=" * 60)

    # 输入物品名称
    item_name = input("\n请输入物品名称: ")

    if not item_name:
        print("错误: 物品名称不能为空")
        return

    print(f"\n物品名称: {item_name}")
    print(f"循环次数: {LOOP_COUNT}")
    print("\n准备工作:")
    print("  1. 切换到游戏")
    print("  2. 站好位置，视角对准铁砧")
    print("  3. 确保左箱子已补货")

    input("\n按 Enter 开始...")

    beep_alert()
    print("\n5秒后开始，请切换到游戏")
    for i in range(5, 0, -1):
        print(f"{i}...")
        time.sleep(1)

    # 执行循环
    beep_long()
    print("\n开始执行...")

    start_time = time.time()

    for i in range(1, LOOP_COUNT + 1):
        if stop_flag:
            print("\n程序已停止")
            break
        single_cycle(item_name, i)
        time.sleep(0.2)

    # 完成
    elapsed = time.time() - start_time
    print("\n" + "=" * 60)
    print(f"全部完成！")
    print(f"总循环次数: {LOOP_COUNT}")
    print(f"耗时: {elapsed:.1f} 秒")
    print("=" * 60)
    beep_alert()


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n程序被手动中断")
    except Exception as e:
        print(f"\n\n错误: {e}")
        beep_alert()
