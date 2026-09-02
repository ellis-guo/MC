import win32api
import win32con
import time
import winsound


def beep_short():
    winsound.Beep(1000, 200)


def beep_long():
    winsound.Beep(800, 500)


def mouse_move_relative(dx, dy):
    """相对移动鼠标"""
    win32api.mouse_event(win32con.MOUSEEVENTF_MOVE, dx, dy, 0, 0)


print("=" * 60)
print("界面内相对移动测试工具")
print("=" * 60)
print("\n需要测试的6个移动量:")
print("\n[测试1] 左箱子: 光标初始位置 → 箱子第一格")
print("[测试2] 左箱子: 箱子第一格 → 背包第一格")
print("[测试3] 铁砧: 光标初始位置 → 背包第一格")
print("[测试4] 铁砧: 背包第一格 → 命名框")
print("[测试5] 铁砧: 命名框 → 输出槽")
print("[测试6] 右箱子: 光标初始位置 → 背包第一格")
print("\n使用方法:")
print("1. 在游戏中打开对应界面")
print("2. 输入移动量: dx dy")
print("3. 3秒后鼠标移动，看是否对准")
print("4. 调整数值重复测试，直到准确")
print("\n输入 'q' 退出")
print("=" * 60)

while True:
    print("\n" + "-" * 60)
    user_input = input("\n输入移动量 (dx dy) 或 'q' 退出: ").strip()

    if user_input.lower() == 'q':
        print("退出")
        break

    try:
        parts = user_input.split()
        if len(parts) != 2:
            print("错误: 请输入两个数字，用空格分隔")
            continue

        dx = int(parts[0])
        dy = int(parts[1])

        print(f"\n准备测试: dx={dx}, dy={dy}")
        print("3秒后移动鼠标...")

        beep_short()
        for i in range(3, 0, -1):
            print(f"{i}...")
            time.sleep(1)

        # 移动鼠标
        mouse_move_relative(dx, dy)

        beep_long()
        print(f"✓ 移动完成: dx={dx}, dy={dy}")
        print("\n结果:")
        print("  - 对准了 → 记下这个值")
        print("  - 偏了 → 调整数值重新测试")

    except ValueError:
        print("错误: 请输入有效的数字")
    except Exception as e:
        print(f"错误: {e}")

print("\n=" * 60)
print("测试完成，记得把找到的值记录下来！")
print("=" * 60)
