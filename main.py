from playwright.sync_api import sync_playwright
import time

def search_and_screenshot(query: str, save_path: str = "result.png"):
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()
        
        try:
            # 访问NMC主页
            page.goto("https://www.nmc.cn", wait_until="domcontentloaded")
            
            # 定位输入框并清除默认值"北京"
            search_input = page.locator("input[type='text']")
            search_input.click()  # 聚焦输入框
            search_input.press("Backspace")  # 第一次删除
            time.sleep(0.3)  # 模拟用户操作间隔
            search_input.press("Backspace")  # 第二次删除
            time.sleep(0.5)  # 等待删除完成
            
            # 输入目标城市并回车触发搜索
            search_input.fill(query)
            time.sleep(5)  # 确保输入完成
            page.keyboard.press("Tab")  # 确保焦点在输入框
            search_input.press("Enter")  # 关键：用回车代替点击搜索按钮
            
            # 等待结果加载（根据实际URL或元素调整）
            # page.wait_for_url(f"**/*{query}*", timeout=10000)  # 假设URL包含城市名
            time.sleep(5)  # 等待页面加载
            target_div = page.locator('[data-highcharts-chart="1"]')
            target_div.wait_for(state="visible", timeout=15000)
            
            
            # 截图
            target_div.screenshot(path=save_path)
            print(f"截图已保存至: {save_path}")
            
        except Exception as e:
            print(f"执行出错: {str(e)}\n当前URL: {page.url}")
        finally:
            browser.close()

if __name__ == "__main__":
    search_and_screenshot(query="都江堰")  # 替换为目标城市