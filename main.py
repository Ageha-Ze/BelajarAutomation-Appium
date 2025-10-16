import time
from appium import webdriver
from appium.options.android import UiAutomator2Options
from core.executor import run_steps
from  tests.steps import steps, wa_xpaths

def make_driver(device="d60f61f0", platform_version="13"):
    opts = UiAutomator2Options()
    opts.platform_name = "Android"
    opts.automation_name = "UiAutomator2"
    opts.device_name = device
    opts.platform_version = platform_version
    opts.app_package = "com.shopee.id"
    opts.app_activity = "com.shopee.app.ui.home.HomeActivity_"
    opts.no_reset = True
    opts.new_command_timeout = 20000
    return webdriver.Remote("http://127.0.0.1:4723", options=opts)

if __name__ == "__main__":
    driver = make_driver()  # buat driver
    try:
        time.sleep(2)
        print("=== MULAI JALANKAN STEPS ===")
        run_steps(driver, steps, wa_xpaths)  # jalankan steps sampai checkout selesai
        print("=== SEMUA STEPS SELESAI ===")
    except Exception as e:
        print("MAIN ERROR:", e)
    finally:
        try:
            driver.quit()
        except:
            pass
        print("Driver dimatikan. Program selesai.")
