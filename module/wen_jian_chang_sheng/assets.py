from module.base.button import Button
from module.base.template import Template


"""
问剑长生 UI 元素定义
使用前请先用 dev_tools/button_extract.py 提取实际的按钮坐标和颜色
"""

# === 启动/登录相关 ===
# 启动页/登录按钮 (坐标待提取)
LOGIN_START_BUTTON = Button(
    file={'': './assets/cn/wen_jian_chang_sheng/LOGIN_START_BUTTON.png'},
    area=(540, 380, 740, 460),
    color=(230, 200, 150),
    button=(540, 380, 740, 460),
)

# === 日常功能按钮 (placeholder) ===
DAILY_CHECK_BUTTON = Button(
    file={'': './assets/cn/wen_jian_chang_sheng/DAILY_CHECK_BUTTON.png'},
    area=(0, 0, 100, 100),
    color=(0, 0, 0),
    button=(0, 0, 100, 100),
)

# === 通用弹窗 ===
# 关闭按钮 placeholder
CLOSE_POPUP = Button(
    file={'': './assets/cn/wen_jian_chang_sheng/CLOSE_POPUP.png'},
    area=(0, 0, 100, 100),
    color=(0, 0, 0),
    button=(0, 0, 100, 100),
)
