① 入口文件：run.py（1 行）
pytest.main(["-v", "--html=reports/report.html", "--self-contained-html"])
把控制权交给 pytest，并指定 HTML 报告路径
------------------------------------
② pytest 总配置：pytest.ini
[pytest]
testpaths = tests
python_files = test_*.py
addopts = --reruns 2 --reruns-delay 1   # 失败重试
只扫 tests/ 目录下的 test_*.py 文件，重试 2 次
------------------------------------
③ 全局夹具：tests/conftest.py
@pytest.fixture(scope="function")
def driver(request):
    browser = request.config.getoption("--browser")  # 多浏览器参数
    driver = get_driver(browser)                     # → ④ 工厂
    driver.get(config["base_url"])                   # 打开 https://www.saucedemo.com
    yield driver
    driver.quit()
 每个用例启动/退出一次浏览器，自动访问登录页。
------------------------------------
④ WebDriver 工厂：utils/driver_factory.py
def get_driver(browser_name=None):
    browser = browser_name or config.get("browser", "chrome").lower()
    # 自动下载/返回 chromedriver.exe / geckodriver / msedgedriver
    driver = webdriver.Chrome(...)  # or Firefox/Edge
    driver.implicitly_wait(config["implicit_wait"])
    return driver
屏蔽浏览器差异，返回已配置好的 WebDriver 实例。
------------------------------------
⑤ 用例层：以 tests/test_login.py 为例
@pytest.mark.parametrize("username,password,expected", [...])
def test_login(driver, username, password, expected):
    login_page = LoginPage(driver)     # → ⑥ PO
    login_page.login(username, password)
    if expected:
        assert "inventory" in driver.current_url
    else:
        assert "inventory" not in driver.current_url
→ 数据驱动 2 组数据 → 同一套代码 跑 2 次。
------------------------------------
⑥ PageObject：pages/login_page.py
class LoginPage(BasePage):
    USERNAME_INPUT = (By.ID, "user-name")
    def login(self, username, password):
        self.send_keys(self.USERNAME_INPUT, username)
        self.click(self.LOGIN_BUTTON)
        WebDriverWait(...).until(EC.url_contains("inventory"))
 封装页面行为
------------------------------------
⑦ 基类：pages/base_page.py
class BasePage:
    def find_element(self, locator, timeout=10):
        return WebDriverWait(self.driver, timeout).until(EC.presence_of_element_located(locator))
    def click(self, locator):
        logger.info(f"Clicking {locator}")
        self.find_element(locator).click()
统一等待、日志
------------------------------------
⑧ 日志 & 截图：utils/logger.py + take_screenshot()

------------------------------------
⑨ 数据/配置流
| 文件                     | 作用                            |
| ---------------------- | ----------------------------- |
| `config/config.yaml`   | 浏览器类型、headless、等待时间、base\_url |
| `data/*.yaml`          | 参数化测试数据（异常输入、多环境账号）           |
| `utils/yaml_reader.py` | 一行 `read()` 返回 Python 对象      |

------------------------------------

------------------------------------
------------------------------------