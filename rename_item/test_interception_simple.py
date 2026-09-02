import interception
import time
import winsound


def beep():
    winsound.Beep(1000, 200)


print("=" * 60)
print("Interception 测试脚本")
print("=" * 60)

# 初始化设备
print("\n初始化Interception...")
try:
    interception.auto_capture_devices()
    print("✓ Interception初始化成功")
except Exception as e:
    print(f"✗ 初始化失败: {e}")
    print("\n请确认:")
    print("1. Interception驱动已安装")
    print("2. 电脑已重启")
    print("3. 以管理员身份运行此脚本")
    input("\n按Enter退出...")
    exit()

# 测试参数
LEFT_DX = -150
RIGHT_DX = 150

print("\n测试内容:")
print("1. 向左移动150像素")
print("2. 等待3秒")
print("3. 向右移动150像素(转回来)")
print("\n请在游戏中站好位置，视角对准铁砧")

input("\n按Enter开始...")

print("\n5秒后开始测试...")
for i in range(5, 0, -1):
    print(f"{i}...")
    time.sleep(1)

beep()
print("\n[1] 向左移动...")

# 相对移动
interception.move_relative(LEFT_DX, 0)

print("等待3秒...")
time.sleep(3)

beep()
print("\n[2] 向右移动(转回来)...")

# 相对移动
interception.move_relative(RIGHT_DX, 0)

print("\n测试完成!")
print("\n结果:")
print("  - 如果成功转回中心 → Interception可用!")
print("  - 如果没转回来 → 可能是游戏本身限制")

input("\n按Enter退出...")
