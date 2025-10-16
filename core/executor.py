# executor.py
import time
import os
import re
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import NoAlertPresentException, NoSuchElementException

BASE_W, BASE_H = 1080, 2400

def init_scaling(driver):
    s = driver.get_window_size()
    return s["width"], s["height"]

def scale_coords(x, y, DW, DH):
    return int(x * DW / BASE_W), int(y * DH / BASE_H)

def tap(driver, x, y):
    try:
        driver.tap([(x, y)])
        print(f"Tapped at ({x},{y})")
    except Exception as e:
        print("tap ERROR:", e)

def wait_and_click(driver, by, locator, timeout=10):
    el = WebDriverWait(driver, timeout).until(EC.presence_of_element_located((by, locator)))
    el.click()
    print("Clicked:", locator)
    return el

def input_text(driver, xpath, txt, timeout=8):
    el = WebDriverWait(driver, timeout).until(EC.presence_of_element_located((By.XPATH, xpath)))
    try:
        el.click(); time.sleep(0.3)
        el.clear()
    except: pass
    el.send_keys(txt)
    print("Input text into", xpath)
    return el

def click_if_present(driver, check_xpath, target_xpath, timeout=3):
    try:
        WebDriverWait(driver, timeout).until(EC.presence_of_element_located((By.XPATH, check_xpath)))
        driver.find_element(By.XPATH, target_xpath).click()
        print("Popup detected & closed")
        return True
    except:
        print("Popup not present")
        return False

def click_any_voucher(driver, timeout=2):
    xps = [
        '//android.widget.ImageView[@resource-id="radioBtnVoucher_1246127027011604_selected"]',
        '//android.widget.ImageView[@resource-id="radioBtnVoucher_1246113302724620_selected"]',
        '//android.widget.ImageView[@resource-id="radioBtnVoucher_1232333260734480_selected"]',
        '//android.widget.ImageView[@resource-id="radioBtnVoucher_855460496375808_selected"]',
        '//android.widget.ImageView[@resource-id="radioBtnVoucher_1253270027517960_selected"]',
        '//android.widget.ImageView[@resource-id="radioBtnVoucher_1256234250682368_selected"]',
        '//android.widget.ImageView[@resource-id="radioBtnVoucher_1242566415368192_selected"]',
        '//android.widget.ImageView[@resource-id="radioBtnVoucher_1257816234278912_selected"]',
        '//android.widget.ImageView[@resource-id="radioBtnVoucher_1263426845687808_selected"]',
        '//android.widget.ImageView[@resource-id="radioBtnVoucher_1256234250682368_selected"]'
        '//android.view.ViewGroup[@resource-id="rightsectionVoucherCard_1247730291064832"]/android.view.ViewGroup',
    ]
    for xp in xps:
        try:
            driver.find_element(By.XPATH, xp).click()
            print("Clicked voucher:", xp)
            return True
        except:
            continue
    print("No voucher found")
    return False

def read_last_index(path="data/last_index.txt"):
    try:
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path,"r") as f:
            return int(f.read().strip() or 0)
    except:
        return 0

def save_last_index(idx, path="data/last_index.txt"):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path,"w") as f:
        f.write(str(idx))

# =============================
#  WA Text Cleaning Utilities
# =============================
_phone_re = re.compile(r'(\+62|0)\d[\d\-\s]*\d')
_bracket_ts_re = re.compile(r'\[[^\]]*\]')
_deco_re = re.compile(r'[•★✦✶═\-\*_]{2,}')
_rp_re = re.compile(r'Rp[.,\d\s]+', re.IGNORECASE)

def _is_order_quantity_line(line):
    l = line.strip().lower()
    if not l:
        return True
    if 'total pembayaran' in l or 'total' == l or 'rp' in l:
        return True
    if len(l.split()) <= 4 and re.search(r'\b(\d+\s*(box|pcs|pc|pack|kg|gram|g)|satu|dua|tiga)\b', l):
        return True
    if 'box' in l and len(l.split()) <= 6:
        return True
    return False

def clean_wa_text(raw_text):
    if not raw_text:
        return ""
    s = raw_text.replace('\r','')
    s = _bracket_ts_re.sub('', s)
    s = _deco_re.sub('', s)
    s = s.replace('\t',' ')
    lines = [ln.strip() for ln in s.split('\n')]
    cleaned_lines = []
    seen_phones = set()
    for ln in lines:
        if not ln: continue
        if _rp_re.search(ln) and len(ln.split()) <= 6:
            continue
        m = _phone_re.search(ln)
        if m and (ln.startswith('+') or ln.startswith('0')):
            phone = m.group(0).replace(' ', '').replace('-', '')
            if phone not in seen_phones:
                seen_phones.add(phone)
                rest = ln[m.end():].strip().lstrip(':').strip()
                if rest: cleaned_lines.append(phone); cleaned_lines.append(rest)
                else: cleaned_lines.append(phone)
            continue
        if _is_order_quantity_line(ln): continue
        ln = ln.lstrip(':-•* ')
        if ln and ln not in cleaned_lines:
            cleaned_lines.append(ln)
    result = "\n".join([l.strip() for l in cleaned_lines if l.strip()])
    return result

def copy_wa_chat(driver, wa_xpaths, last_index_path="data/last_index.txt"):
    last = read_last_index(last_index_path)
    if not wa_xpaths:
        print("No WA xpaths provided")
        return ""
    idx = last % len(wa_xpaths)
    for offset in range(len(wa_xpaths)):
        i = (idx + offset) % len(wa_xpaths)
        xp = wa_xpaths[i]
        try:
            el = WebDriverWait(driver, 2).until(EC.presence_of_element_located((By.XPATH, xp)))
            raw = el.get_attribute("text") or el.text or ""
            print(f"Copied WA xpath[{i}]: {xp}")
            cleaned = clean_wa_text(raw)
            save_last_index(i+1, last_index_path)
            print("Cleaned WA text:", repr(cleaned[:120]) + ("..." if len(cleaned) > 120 else ""))
            return cleaned
        except Exception:
            continue
    print("No WA chat matched any xpath")
    return ""

def element_exists(driver, xpath):
    try:
        driver.find_element(By.XPATH, xpath)
        return True
    except NoSuchElementException:
        return False

def get_text(driver, xpath):
    try:
        return driver.find_element(By.XPATH, xpath).text
    except:
        return None

def handle_alert(driver, timeout=5, accept=True):
    try:
        WebDriverWait(driver, timeout).until(EC.alert_is_present())
        alert = driver.switch_to.alert
        print("Alert detected:", alert.text)
        if accept:
            alert.accept()
            print("Alert accepted ✅")
        else:
            alert.dismiss()
            print("Alert dismissed ❎")
        return True
    except NoAlertPresentException:
        print("No alert present ❌")
        return False


# =============================
#  Scroll Utility (multi target)
# =============================
def scroll_until_found_any(driver, xpaths, max_scrolls=10, reverse=False):

    for i in range(max_scrolls):
        for xpath in xpaths:
            try:
                elements = driver.find_elements(By.XPATH, xpath)
                if elements:
                    el = elements[0]
                    print(f"✅ Found target '{xpath}' after {i} scroll(s)")
                    return el
            except Exception as e:
                print(f"⚠️ Error checking xpath: {xpath} ({e})")
                continue

        # Scroll gesture
        try:
            size = driver.get_window_size()
            x = int(size["width"] / 2)
            if not reverse:
                start_y = int(size["height"] * 0.8)
                end_y = int(size["height"] * 0.2)
            else:
                start_y = int(size["height"] * 0.2)
                end_y = int(size["height"] * 0.8)

            driver.swipe(x, start_y, x, end_y, 800)
        except Exception as e:
            print("⚠️ swipe failed:", e)

        print(f"Scrolled {i+1}/{max_scrolls} (reverse={reverse}) ...")
        time.sleep(1)

    print("❌ None of the targets found after max scrolls")
    return None



# =============================
#  MAIN RUNNER
# =============================
def run_steps(driver, steps, wa_xpaths):
    DW, DH = init_scaling(driver)
    for s in steps:
        print("Step:", s["name"])
        try:
            t = s.get("delay", 1)

            if s["type"] == "app":
                driver.activate_app(s["value"])
                time.sleep(t)

            elif s["type"] == "coord":
                x, y = scale_coords(s["x"], s["y"], DW, DH)
                tap(driver, x, y)
                time.sleep(t)

            elif s["type"] == "alert_ok":
                handle_alert(driver)
                time.sleep(t)

            elif s["type"] == "id":
                wait_and_click(driver, By.ID, s["value"])
                time.sleep(t)

            elif s["type"] == "xpath":
                wait_and_click(driver, By.XPATH, s["value"])
                time.sleep(t)

            # =============================
            #  SCROLL XPATH HANDLER (multi target support)
            # =============================
            elif s["type"] == "scroll_xpath":
                value = s["value"]
                reverse = s.get("reverse", False)
                delay = s.get("delay", 1)
                max_scrolls = s.get("max_scrolls", 10)

                # kalau value adalah list → pakai scroll_until_found_any()
                if isinstance(value, list):
                    el = scroll_until_found_any(driver, value, max_scrolls=max_scrolls, reverse=reverse)
                else:
                    el = scroll_until_found_any(driver, value, max_scrolls=max_scrolls, reverse=reverse)

                if el:
                    try:
                        el.click()
                        print("Clicked found element")
                    except Exception as e:
                        print("Found but could not click:", e)
                else:
                    print("No target found after scrolling")

                time.sleep(delay)

            elif s["type"] == "click_if_present":
                click_if_present(driver, s["check"], s["value"])
                time.sleep(t)

            elif s["type"] == "input":
                if s.get("text") == "__FROM_WA__":
                    payload = getattr(driver, "_last_wa_text", "")
                    input_text(driver, s["value"], payload)
                else:
                    input_text(driver, s["value"], s.get("text", ""))
                time.sleep(t)

            elif s["type"] == "custom":
                if s["value"] == "voucher":
                    click_any_voucher(driver)

                elif s["value"] == "copy_wa_chat":
                    txt = copy_wa_chat(driver, wa_xpaths)
                    driver._last_wa_text = txt

                elif s["value"] == "checkout_logic":
                    if element_exists(driver, "//android.widget.TextView[@text='Hemat Kargo']"):
                        print("=== Detected Hemat Kargo → Jalankan Logic 2 ===")
                        wait_and_click(driver, By.XPATH, "//android.widget.TextView[@text='Hemat Kargo']")
                        wait_and_click(driver, By.XPATH, "//android.widget.TextView[@resource-id='labelChannelName' and @text='Reguler']")
                        ship_price = get_text(driver, "//android.widget.TextView[contains(@text,'Rp')]") or ""
                        if ship_price not in ["Rp0", "0", "Rp0,00"]:
                            wait_and_click(driver, By.XPATH, "//android.widget.TextView[@text='Pilihan Kurir']")
                            time.sleep(2)
                            tap(driver, *scale_coords(325, 815, DW, DH)); time.sleep(7)
                            tap(driver, *scale_coords(145, 1915, DW, DH)); time.sleep(7)
                            tap(driver, *scale_coords(490, 2169, DW, DH))
                        print("=== Hemat Kargo selesai ===")
                        break
                    else:
                        print("=== Detected Reguler → Jalankan Logic 1 ===")
                        total = get_text(driver, "//android.widget.TextView[@resource-id='labelTotalPayment']") \
                            or get_text(driver, "//android.widget.TextView[@resource-id='labelShippingFinalPrice']") or ""
                        if total == "Rp97.000":
                            wait_and_click(driver, By.XPATH, "//android.widget.TextView[@text='Buat Pesanan']")
                        else:
                            wait_and_click(driver, By.XPATH, "//android.widget.ScrollView/android.view.ViewGroup/android.view.ViewGroup[9]/android.view.ViewGroup/android.view.ViewGroup[3]")
                            wait_and_click(driver, By.XPATH, "//android.widget.TextView[@resource-id='labelChannelName' and @text='Reguler']")
                            wait_and_click(driver, By.XPATH, "//android.widget.TextView[@text='Pilihan Kurir']")
                            time.sleep(5)
                            tap(driver, *scale_coords(325, 815, DW, DH)); time.sleep(7)
                            tap(driver, *scale_coords(145, 1915, DW, DH)); time.sleep(7)
                            tap(driver, *scale_coords(490, 2169, DW, DH))
                        print("=== Reguler selesai ===")
                        break

            elif s["type"] == "xpath_if_present":
                try:
                    driver.find_element(By.XPATH, s["value"]).click()
                    print("Clicked (if present):", s["value"])
                except:
                    print("Not present:", s["value"])
                time.sleep(t)

            else:
                print("Unknown step type:", s["type"])

        except Exception as e:
            print("ERROR step", s["name"], e)

    print("All steps done")

