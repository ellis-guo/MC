import win32api
import win32con
import time
import winsound


def beep_short():
    winsound.Beep(1000, 200)


def beep_long():
    winsound.Beep(800, 500)


def beep_alert():
    for _ in range(3):
        winsound.Beep(1500, 150)
        time.sleep(0.1)


def mouse_move_event(dx, dy):
    """发送真实的鼠标移动事件"""
    # MOUSEEVENTF_MOVE = 相对移动
    win32api.mouse_event(win32con.MOUSEEVENTF_MOVE, dx, dy, 0, 0)


# ========== 在这里修改参数 ==========
LEFT_DX = -150  # 向左移动的像素数
# ===================================

print("=" * 60)
print("测试左箱子移动距离 (真实鼠标事件)")
print("=" * 60)
print(f"\n当前参数: LEFT_DX = {LEFT_DX}")
print("\n说明:")
print("1. 在游戏中站好位置，视角对准铁砧")
print("2. 脚本会发送真实鼠标移动事件")
print("3. 看看能不能对准并打开左箱子")
print("4. 如果不准，修改脚本开头的 LEFT_DX 值再试")
print("\n" + "=" * 60)

input("\n按 Enter 开始测试...")

beep_alert()
print("\n5秒后开始，请切换到游戏")
for i in range(5, 0, -1):
    print(f"{i}...")
    time.sleep(1)

beep_short()
print("\n开始移动鼠标向左...")
print(f"移动距离: {LEFT_DX} 像素")

# 发送鼠标移动事件
mouse_move_event(LEFT_DX, 0)

time.sleep(0.5)
beep_long()
print("\n移动完成！")
print("\n现在尝试在游戏里按右键，看能否打开左箱子")
print("\n结果:")
print("  - 能打开 → 这个值刚好")
print("  - 转过头了 → LEFT_DX 改小一点 (比如 -250)")
print("  - 转得不够 → LEFT_DX 改大一点 (比如 -350)")
print("\n修改后重新运行脚本测试")
print("=" * 60)
