import pyautogui
import time
import pyttsx3

# 初始化语音引擎
engine = pyttsx3.init()
engine.setProperty('rate', 150)  # 语速
engine.setProperty('volume', 1.0)  # 音量


def speak(text):
    """语音播报"""
    print(text)
    engine.say(text)
    engine.runAndWait()


print("=" * 60)
print("Minecraft 相对移动录制工具")
print("=" * 60)
print("\n使用说明:")
print("这个工具分两部分:")
print("1. 录制相对移动量 - 用于打开箱子/铁砧(需要在游戏中)")
print("2. 录制界面坐标 - 用于点击界面元素(需要打开对应界面)")
print("\n" + "=" * 60)

# 禁用pyautogui的安全功能，允许移动到屏幕边缘
pyautogui.FAILSAFE = False

coordinates = {}
relative_movements = {}

print("\n========== 第一部分：录制相对移动量 ==========")
print("\n准备工作:")
print("1. 进入游戏")
print("2. 站在固定位置，调整视角对准铁砧(作为中心参考点)")
print("3. 确保左箱子在左边，右箱子在右边")
print("4. 准备好后会有5秒时间切换回游戏")
print("\n注意：录制时请保持鼠标在游戏画面中")

input("\n准备好了按 Enter 开始...")
speak("5秒后开始录制，请切换到游戏")
time.sleep(5)

speak("开始录制，请移动鼠标对准左边的箱子，然后按右键")
print("\n>>> 开始录制：从中心(铁砧)到左箱子的移动量")

start_pos = pyautogui.position()
print(f"起始位置: {start_pos}")

# 等待右键点击
print("等待右键点击...")
while True:
    if pyautogui.mouseDown(button='right'):
        end_pos = pyautogui.position()
        break
    time.sleep(0.01)

# 等待释放
while pyautogui.mouseDown(button='right'):
    time.sleep(0.01)

dx = end_pos.x - start_pos.x
dy = end_pos.y - start_pos.y
relative_movements['to_left_chest'] = {'dx': dx, 'dy': dy}
print(f"✓ 已记录：向左移动 dx={dx}, dy={dy}")
speak("左箱子已记录，请把视角转回中间对准铁砧")
time.sleep(1)

print("\n>>> 现在请移动鼠标回到中心(对准铁砧)")
print("移动好后按 Enter 继续...")
input()

speak("现在请移动鼠标对准右边的箱子，然后按右键")
print("\n>>> 开始录制：从中心(铁砧)到右箱子的移动量")

start_pos = pyautogui.position()
print(f"起始位置: {start_pos}")

# 等待右键点击
print("等待右键点击...")
while True:
    if pyautogui.mouseDown(button='right'):
        end_pos = pyautogui.position()
        break
    time.sleep(0.01)

# 等待释放
while pyautogui.mouseDown(button='right'):
    time.sleep(0.01)

dx = end_pos.x - start_pos.x
dy = end_pos.y - start_pos.y
relative_movements['to_right_chest'] = {'dx': dx, 'dy': dy}
print(f"✓ 已记录：向右移动 dx={dx}, dy={dy}")
speak("右箱子已记录，相对移动录制完成")
time.sleep(1)

print("\n" + "=" * 60)
print("相对移动量录制完成!")
print("=" * 60)

print("\n========== 第二部分：录制界面坐标 ==========")
print("\n现在需要录制界面内的点击位置")
print("请按照提示打开对应界面，然后按ESC显示鼠标光标")
print("移动鼠标到指定位置后按 Enter 记录")
speak("接下来录制界面坐标，请切回命令行窗口")

ui_tasks = [
    ("left_chest_slot1", "左箱子界面 - 左上角第一个格子", "请手动打开左箱子，然后按ESC显示鼠标"),
    ("inventory_slot1", "背包第一格 - 下方背包区左上角第一格", "保持左箱子界面打开"),
    ("anvil_input", "铁砧界面 - 左边输入槽", "请关闭箱子，手动打开铁砧，然后按ESC"),
    ("anvil_name", "铁砧界面 - 顶部命名框", "保持铁砧界面打开"),
    ("anvil_output", "铁砧界面 - 右边输出槽", "保持铁砧界面打开"),
]

input("\n准备好了按 Enter 开始界面坐标录制...")

for key, description, instruction in ui_tasks:
    print(f"\n>>> {instruction}")
    print(f">>> 请将鼠标移动到: {description}")
    input("移动完成后按 Enter 键记录坐标...")

    pos = pyautogui.position()
    coordinates[key] = {"x": pos.x, "y": pos.y}
    print(f"✓ 已记录: ({pos.x}, {pos.y})")
    time.sleep(0.5)

print("\n" + "=" * 60)
print("所有录制完成! 生成配置文件...")

with open("coordinates.txt", "w", encoding="utf-8") as f:
    f.write("# Minecraft 自动化坐标配置\n\n")

    f.write("## 相对移动量(用于打开容器)\n")
    f.write("# 从中心位置(铁砧)到目标的鼠标移动量\n")
    for key, movement in relative_movements.items():
        f.write(f"{key} = {movement['dx']},{movement['dy']}\n")

    f.write("\n## 界面坐标(用于点击界面元素)\n")
    f.write("# 格式: 名称 = x,y\n")
    for key, description, _ in ui_tasks:
        coord = coordinates[key]
        f.write(f"{key} = {coord['x']},{coord['y']}  # {description}\n")

print(f"✓ 配置已保存到: coordinates.txt")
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
