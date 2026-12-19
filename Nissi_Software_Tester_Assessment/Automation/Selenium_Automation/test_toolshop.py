from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.edge.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

BASE_URL = "https://practicesoftwaretesting.com"

options = Options()
options.add_argument("--start-maximized")
options.page_load_strategy = "eager"

driver = webdriver.Edge(options=options)
wait = WebDriverWait(driver, 30)

try:
    driver.set_page_load_timeout(45)

    # TEST 1 - Homepage
    driver.get(BASE_URL)

    wait.until(EC.visibility_of_element_located(
        (By.CSS_SELECTOR, "input[data-test='search-query']")
    ))

    print("TEST 1 - Homepage loading: PASS")

    # TEST 2 - Product search
    search = driver.find_element(
        By.CSS_SELECTOR, "input[data-test='search-query']"
    )
    search.clear()
    search.send_keys("Combination Pliers")
    search.send_keys(Keys.ENTER)

    product = wait.until(EC.element_to_be_clickable(
        (By.CSS_SELECTOR, "[data-test='product-name']")
    ))

    print("TEST 2 - Product search: PASS")

    # TEST 3 - Product details
    product.click()

    add_button = wait.until(EC.element_to_be_clickable(
        (By.XPATH,
         "//button[contains(translate(., "
         "'ABCDEFGHIJKLMNOPQRSTUVWXYZ', "
         "'abcdefghijklmnopqrstuvwxyz'), 'add to cart')]")
    ))

    print("TEST 3 - Product details: PASS")

    # TEST 4 - Add to cart
    add_button.click()

    wait.until(EC.visibility_of_element_located(
        (By.CSS_SELECTOR, "[data-test='cart-quantity']")
    ))

    print("TEST 4 - Add product to cart: PASS")

    # TEST 5 - Open cart
    cart = wait.until(EC.element_to_be_clickable(
        (By.CSS_SELECTOR, "[data-test='nav-cart']")
    ))
    cart.click()

    wait.until(EC.visibility_of_element_located(
        (By.CSS_SELECTOR, "[data-test='cart-total']")
    ))

    print("TEST 5 - Shopping cart opened: PASS")

    # TEST 6 - Product verification
    cart_text = driver.find_element(By.TAG_NAME, "body").text
    assert "Combination Pliers" in cart_text

    print("TEST 6 - Product displayed: PASS")

    # TEST 7 - Price verification
    assert "$14.15" in cart_text

    print("TEST 7 - Product price: PASS")

    # TEST 8 - Cart total
    total = driver.find_element(
        By.CSS_SELECTOR, "[data-test='cart-total']"
    ).text

    assert "14.15" in total

    print("TEST 8 - Cart total verification: PASS")

    # TEST 9 - Cart quantity display
    quantity_text = driver.find_element(
        By.TAG_NAME, "body"
    ).text

    assert "Quantity for Combination Pliers" in quantity_text

    print("TEST 9 - Cart quantity information: PASS")

    # TEST 10 - Invalid product search
    driver.get(BASE_URL)

    search = wait.until(EC.visibility_of_element_located(
        (By.CSS_SELECTOR, "input[data-test='search-query']")
    ))

    search.clear()
    search.send_keys("XYZ12345")
    search.send_keys(Keys.ENTER)

    wait.until(lambda d:
        "0 products found" in
        d.find_element(By.TAG_NAME, "body").text.lower()
        or
        "no products found" in
        d.find_element(By.TAG_NAME, "body").text.lower()
    )

    print("TEST 10 - Invalid product search: PASS")

except Exception as error:
    print("\nAUTOMATION ERROR:")
    print(type(error).__name__, "-", error)

    if driver.session_id:
        driver.save_screenshot("selenium_error.png")

    raise

finally:
    print("\nAutomation execution completed.")
    driver.quit()
    print("Browser closed successfully.")