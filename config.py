from appium.options.android import UiAutomator2Options


class Config:
    APPIUM_SERVER = "http://127.0.0.1:4723"

    @staticmethod
    def get_options():
        caps = {
            "deviceName": "ZA2232VDBR",
            "platformName": "Android",
            "platformVersion": "16",
            "automationName": "UiAutomator2",
            "appPackage": "com.legrand.homecontrol",
            "appActivity": "com.netatmo.legrand.homecontent.MainActivity",
            "newCommandTimeout": 300
        }

        return UiAutomator2Options().load_capabilities(caps)