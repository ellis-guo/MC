import pyautogui
import time
import winsound


def beep_short():
    """短哔一声"""
    winsound.Beep(1000, 200)


def beep_long():
    """长哔一声"""
    winsound.Beep(800, 500)


def beep_alert():
    """提醒音 - 三声短哔"""
    for _ in range(3):
        winsound.Beep(1500, 150)
        time.sleep(0.1)


print("=" * 60)
print("Minecraft Coordinate Recorder")
print("=" * 60)
print("\n提示音说明:")
print("- 1短哔 = 开始倒计时")
print("- 1长哔 = 录制完成")
print("- 3短哔 = 进入下一阶段")
print("\n" + "=" * 60)

# Disable pyautogui failsafe
pyautogui.FAILSAFE = False

coordinates = {}
relative_movements = {}

print("\n========== Part 1: Record Relative Movements ==========")
print("\n准备:")
print("1. 进入游戏")
print("2. 站在固定位置，视角对准铁砧")
print("3. 确保左箱子在左边，右箱子在右边")

input("\n按Enter开始...")
print("\n5秒后开始，请切换到游戏")
beep_alert()
for i in range(5, 0, -1):
    print(f"{i}...")
    time.sleep(1)

# 左箱子
beep_short()
print("\n>>> 录制：中心到左箱子")
print("移动鼠标对准左箱子...")
start_pos = pyautogui.position()

for i in range(3, 0, -1):
    print(f"{i}...")
    time.sleep(1)

end_pos = pyautogui.position()
dx = end_pos.x - start_pos.x
dy = end_pos.y - start_pos.y
relative_movements['to_left_chest'] = {'dx': dx, 'dy': dy}
print(f"✓ 录制完成: dx={dx}, dy={dy}")
beep_long()
time.sleep(1)

# 回中心
beep_short()
print("\n>>> 移动鼠标回中心(对准铁砧)")
print("你有5秒...")
for i in range(5, 0, -1):
    print(f"{i}...")
    time.sleep(1)
beep_long()

# 右箱子
beep_short()
print("\n>>> 录制：中心到右箱子")
print("移动鼠标对准右箱子...")
start_pos = pyautogui.position()

for i in range(3, 0, -1):
    print(f"{i}...")
    time.sleep(1)

end_pos = pyautogui.position()
dx = end_pos.x - start_pos.x
dy = end_pos.y - start_pos.y
relative_movements['to_right_chest'] = {'dx': dx, 'dy': dy}
print(f"✓ 录制完成: dx={dx}, dy={dy}")
beep_long()
time.sleep(1)

print("\n" + "=" * 60)
print("第一部分完成！")
print("=" * 60)

# 第二部分
beep_alert()
print("\n========== Part 2: Record UI Coordinates ==========")
print("\n现在录制界面坐标")
print("打开界面，按ESC显示鼠标，移动到目标位置")
print("\n10秒准备时间...")
for i in range(10, 0, -1):
    print(f"{i}...")
    time.sleep(1)

ui_tasks = [
    ("left_chest_slot1", "左箱子-第一格", "打开左箱子，移动鼠标到左上角第一格"),
    ("inventory_slot1", "背包-第一格", "保持箱子界面，移动到下方背包第一格"),
    ("anvil_name", "铁砧-命名框", "关闭箱子，打开铁砧，移动到顶部命名框"),
    ("anvil_output", "铁砧-输出槽", "保持铁砧界面，移动到右边输出槽"),
]

for key, description, instruction in ui_tasks:
    beep_short()
    print(f"\n>>> {instruction}")
    print(f">>> 移动鼠标到: {description}")
    print("5秒后录制...")

    for i in range(5, 0, -1):
        print(f"{i}...")
        time.sleep(1)

    pos = pyautogui.position()
    coordinates[key] = {"x": pos.x, "y": pos.y}
    print(f"✓ 录制完成: ({pos.x}, {pos.y})")
    beep_long()
    time.sleep(1)

print("\n" + "=" * 60)
print("全部录制完成！保存配置...")

with open("coordinates.txt", "w", encoding="utf-8") as f:
    f.write("# Minecraft Automation Coordinates\n\n")

    f.write("## Relative Movements (for opening containers)\n")
    f.write("# Mouse movement from center (anvil) to target\n")
    for key, movement in relative_movements.items():
        f.write(f"{key} = {movement['dx']},{movement['dy']}\n")

    f.write("\n## UI Coordinates (for clicking interface elements)\n")
    f.write("# Format: name = x,y\n")
    for key, description, _ in ui_tasks:
        coord = coordinates[key]
        f.write(f"{key} = {coord['x']},{coord['y']}  # {description}\n")

print(f"✓ 配置已保存: coordinates.txt")
print("\n录制结果:")
print("\n相对移动量:")
for key, movement in relative_movements.items():
    print(f"  {key}: dx={movement['dx']}, dy={movement['dy']}")
print("\n界面坐标:")
for key, description, _ in ui_tasks:
    coord = coordinates[key]
    print(f"  {description}: ({coord['x']}, {coord['y']})")

print("\n" + "=" * 60)
print("下一步: 将 coordinates.txt 的内容发给我")
print("我会生成完整的自动化脚本")
print("=" * 60)

beep_alert()
print("完成！")
