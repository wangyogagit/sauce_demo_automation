import os
from datetime import datetime
from utils.logger import logger

def take_screenshot(driver, name="screenshot"):
    """保存失败截图到 logs 目录并返回完整路径"""
    logs_dir = "logs"
    os.makedirs(logs_dir, exist_ok=True)
    file_name = f"{name}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.png"
    file_path = os.path.join(logs_dir, file_name)
    driver.save_screenshot(file_path)
    logger.info(f"Screenshot saved: {file_path}")
    return file_path