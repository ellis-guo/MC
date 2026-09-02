import win32api
import win32con
import ctypes
import time
import winsound

# ==================== Windows API 定义 ====================
# SendInput structures
PUL = ctypes.POINTER(ctypes.c_ulong)


class MOUSEINPUT(ctypes.Structure):
    _fields_ = [
        ("dx", ctypes.c_long),
        ("dy", ctypes.c_long),
        ("mouseData", ctypes.c_ulong),
        ("dwFlags", ctypes.c_ulong),
        ("time", ctypes.c_ulong),
        ("dwExtraInfo", PUL)
    ]


class INPUT(ctypes.Structure):
    class _INPUT(ctypes.Union):
        _fields_ = [("mi", MOUSEINPUT)]
    _anonymous_ = ("_input",)
    _fields_ = [("type", ctypes.c_ulong), ("_input", _INPUT)]


# Constants
INPUT_MOUSE = 0
MOUSEEVENTF_MOVE = 0x0001

# ==================== 测试参数 ====================
LEFT_DX = -150
RIGHT_DX = 150

# ==================== 方法1: win32api.mouse_event ====================


def method1_move_left():
    """方法1: win32api.mouse_event"""
    win32api.mouse_event(win32con.MOUSEEVENTF_MOVE, LEFT_DX, 0, 0, 0)


def method1_move_right():
    """方法1: win32api.mouse_event"""
    win32api.mouse_event(win32con.MOUSEEVENTF_MOVE, RIGHT_DX, 0, 0, 0)

# ==================== 方法2: SendInput ====================


def method2_move(dx, dy):
    """方法2: SendInput"""
    extra = ctypes.c_ulong(0)
    ii_ = INPUT()
    ii_.type = INPUT_MOUSE
    ii_.mi = MOUSEINPUT(dx, dy, 0, MOUSEEVENTF_MOVE, 0, ctypes.pointer(extra))
    ctypes.windll.user32.SendInput(1, ctypes.byref(ii_), ctypes.sizeof(ii_))


def method2_move_left():
    method2_move(LEFT_DX, 0)


def method2_move_right():
    method2_move(RIGHT_DX, 0)

# ==================== 方法3: SetCursorPos (绝对坐标) ====================


def method3_move_left():
    """方法3: SetCursorPos (绝对坐标移动)"""
    # 先获取当前位置
    class POINT(ctypes.Structure):
        _fields_ = [("x", ctypes.c_long), ("y", ctypes.c_long)]

    pt = POINT()
    ctypes.windll.user32.GetCursorPos(ctypes.byref(pt))

    # 计算新位置
    new_x = pt.x + LEFT_DX
    new_y = pt.y

    # 移动到新位置
    ctypes.windll.user32.SetCursorPos(new_x, new_y)


def method3_move_right():
    """方法3: SetCursorPos (绝对坐标移动)"""
    class POINT(ctypes.Structure):
        _fields_ = [("x", ctypes.c_long), ("y", ctypes.c_long)]

    pt = POINT()
    ctypes.windll.user32.GetCursorPos(ctypes.byref(pt))

    new_x = pt.x + RIGHT_DX
    new_y = pt.y

    ctypes.windll.user32.SetCursorPos(new_x, new_y)

# ==================== 方法4: 分步移动 ====================


def method4_move_left():
    """方法4: 分步移动 (模拟真实鼠标)"""
    steps = 10
    step_dx = LEFT_DX // steps

    for _ in range(steps):
        win32api.mouse_event(win32con.MOUSEEVENTF_MOVE, step_dx, 0, 0, 0)
        time.sleep(0.01)


def method4_move_right():
    """方法4: 分步移动 (模拟真实鼠标)"""
    steps = 10
    step_dx = RIGHT_DX // steps

    for _ in range(steps):
        win32api.mouse_event(win32con.MOUSEEVENTF_MOVE, step_dx, 0, 0, 0)
        time.sleep(0.01)

# ==================== 方法5: 绝对坐标 + 屏幕中心计算 ====================


def get_screen_center():
    """获取屏幕中心"""
    user32 = ctypes.windll.user32
    screen_width = user32.GetSystemMetrics(0)
    screen_height = user32.GetSystemMetrics(1)
    return screen_width // 2, screen_height // 2


def method5_move_left():
    """方法5: 使用屏幕中心计算绝对坐标"""
    cx, cy = get_screen_center()
    new_x = cx + LEFT_DX
    ctypes.windll.user32.SetCursorPos(new_x, cy)


def method5_move_right():
    """方法5: 使用屏幕中心计算绝对坐标"""
    cx, cy = get_screen_center()
    new_x = cx + RIGHT_DX
    ctypes.windll.user32.SetCursorPos(new_x, cy)


def method5_reset_center():
    """方法5: 重置到屏幕中心"""
    cx, cy = get_screen_center()
    ctypes.windll.user32.SetCursorPos(cx, cy)

# ==================== 主测试程序 ====================


def beep():
    winsound.Beep(1000, 200)


def test_method(method_name, move_left_func, move_right_func, has_reset=False, reset_func=None):
    """测试一种方法"""
    print(f"\n{'='*60}")
    print(f"测试: {method_name}")
    print(f"{'='*60}")
    print("\n流程: 转左 → 等3秒 → 转回中心")
    print("\n10秒后开始，请切换到游戏...")

    for i in range(10, 0, -1):
        print(f"{i}...")
        time.sleep(1)

    # 第1步: 转左
    beep()
    print("\n[1] 转向左边...")
    move_left_func()

    print("等待3秒...")
    time.sleep(3)

    # 第2步: 转回中心
    beep()
    print("\n[2] 转回中心...")
    if has_reset and reset_func:
        reset_func()
    move_right_func()

    print("\n测试完成！")
    print("结果:")
    print("  - 如果成功转回中心 → 记下这个方法")
    print("  - 如果没转回来 → 这个方法不可用")

    input("\n按Enter继续测试下一个方法...")


def main():
    print("="*60)
    print("鼠标移动方法对比测试 - 连续版")
    print("="*60)
    print("\n本脚本会连续测试5种方法")
    print("每种方法: 左移 → 右键 → ESC → 移回来 → 等5秒")
    print("\n请在游戏中:")
    print("  1. 站好位置")
    print("  2. 视角对准铁砧(中心)")
    print("  3. 准备好左边的箱子")

    input("\n准备好按Enter开始...")

    print("\n10秒后开始，请切换到游戏...")
    for i in range(10, 0, -1):
        print(f"{i}...")
        time.sleep(1)

    methods = [
        ("方法1: mouse_event", method1_move_left, method1_move_right, False, None),
        ("方法2: SendInput", method2_move_left, method2_move_right, False, None),
        ("方法3: SetCursorPos相对", method3_move_left, method3_move_right, False, None),
        ("方法4: 分步移动", method4_move_left, method4_move_right, False, None),
        ("方法5: 绝对坐标", method5_move_left,
         method5_move_right, True, method5_reset_center),
    ]

    for i, (name, move_left, move_right, has_reset, reset_func) in enumerate(methods, 1):
        beep()
        print(f"\n>>> [{i}/5] {name}")

        # 左移
        move_left()
        time.sleep(0.5)

        # 右键
        win32api.mouse_event(win32con.MOUSEEVENTF_RIGHTDOWN, 0, 0, 0, 0)
        time.sleep(0.05)
        win32api.mouse_event(win32con.MOUSEEVENTF_RIGHTUP, 0, 0, 0, 0)
        time.sleep(1.0)

        # ESC
        import keyboard
        keyboard.press_and_release('esc')
        time.sleep(1.0)

        # 移回来
        if has_reset and reset_func:
            reset_func()
        move_right()

        # 等待5秒
        print(f"  等待5秒...")
        time.sleep(5)

    print("\n" + "="*60)
    print("测试完成！")
    print("="*60)
    print("\n哪个方法能成功转回中心？")
    print("1=mouse_event, 2=SendInput, 3=SetCursorPos, 4=分步, 5=绝对坐标")

    result = input("\n输入能用的方法编号(如果都不行输入0): ")

    if result == "0":
        print("\n很遗憾，所有方法都不行...")
        print("只能用半自动方案: 你手动打开容器，脚本处理界面")
    else:
        print(f"\n好！方法{result}可用，我会用这个方法更新脚本！")

    return result


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n测试中断")
    except Exception as e:
        print(f"\n\n错误: {e}")
