# conftest.py

import os
import base64
from datetime import datetime

import pytest
import allure
from appium import webdriver

from config import Config


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    setattr(item, "rep_" + report.when, report)


@pytest.fixture
def driver(request):

    driver = webdriver.Remote(
        Config.APPIUM_SERVER,
        options=Config.get_options()
    )

    os.makedirs("report/screenshots", exist_ok=True)
    os.makedirs("report/videos", exist_ok=True)
    os.makedirs("report/logs", exist_ok=True)

    # Start video recording
    driver.start_recording_screen()

    yield driver

    test_failed = request.node.rep_call.failed
    test_name = request.node.name
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

    # Screenshot
    screenshot_path = f"report/screenshots/{test_name}_{timestamp}.png"
    driver.save_screenshot(screenshot_path)

    allure.attach.file(
        screenshot_path,
        name="Screenshot",
        attachment_type=allure.attachment_type.PNG
    )

    # Video only if failed
    if test_failed:
        video = driver.stop_recording_screen()

        video_path = f"report/videos/{test_name}_{timestamp}.mp4"

        with open(video_path, "wb") as f:
            f.write(base64.b64decode(video))

        allure.attach.file(
            video_path,
            name="Video",
            attachment_type=allure.attachment_type.MP4
        )

        # Device logs
        try:
            logs = driver.get_log("logcat")

            log_path = f"report/logs/{test_name}_{timestamp}.txt"

            with open(log_path, "w", encoding="utf-8") as f:
                for log in logs:
                    f.write(str(log) + "\n")

            allure.attach.file(
                log_path,
                name="Logcat",
                attachment_type=allure.attachment_type.TEXT
            )

        except Exception as e:
            print("Unable to fetch logs:", e)

    driver.quit()