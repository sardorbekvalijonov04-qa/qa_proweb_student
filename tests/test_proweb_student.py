import time
from time import sleep

from pages.auth_page import AuthPage
from pages.home_page import HomePage

#Chrome
def test_auth_chrome(driver_chrome):
    driver_chrome.get("https://my.proweb.uz/log-in?q=/home")
    auth_page = AuthPage(driver_chrome)
    auth_page.enter_login("998903084927")
    time.sleep(2)
    auth_page.click_btn_login()
    time.sleep(2)
    auth_page.enter_password("Mashaalah")
    time.sleep(2)
    auth_page.click_btn_password()
    time.sleep(2)
    try:
        auth_page.click_btn_session()
        time.sleep(2)
        auth_page.click_btn_finish()
        time.sleep(2)
    except:
        pass


    home_page = HomePage(driver_chrome)
    home_page.click_video_instruction()
    time.sleep(5)
    home_page.click_fullscreen_btn()
    time.sleep(10)
    home_page.click_pause()
    time.sleep(2)
    home_page.click_fullscreen_exit()
    time.sleep(2)
    home_page.click_play_btn()
    time.sleep(2)

    home_page.click_profile_icon()
    time.sleep(2)
    home_page.click_exit_btn()
    time.sleep(2)
    home_page.click_confirm_exit()
    time.sleep(15)

    driver_chrome.get("https://my.proweb.uz/log-in?q=/home")
    auth_page = AuthPage(driver_chrome)
    auth_page.enter_login("998903084927")
    time.sleep(2)
    auth_page.click_btn_login()
    time.sleep(2)
    auth_page.enter_password("InvalidPassword")
    time.sleep(2)
    auth_page.click_btn_password()
    time.sleep(10)





#Edge
def test_auth_edge(driver_edge):
    driver_edge.get("https://my.proweb.uz/log-in?q=/home")
    time.sleep(5)
    auth_page = AuthPage(driver_edge)
    auth_page.enter_login_edge("998903084927")
    time.sleep(2)
    auth_page.click_btn_password_edge()
    time.sleep(2)
    auth_page.enter_password_edge("Mashaalah")
    time.sleep(2)
    auth_page.click_btn_password_edge()
    time.sleep(2)
    try:
        auth_page.click_btn_session_edge()
        time.sleep(2)
        auth_page.click_btn_finish_edge()
        time.sleep(2)
    except:
        pass


    home_page = HomePage(driver_edge)
    home_page.click_video_instruction_edge()
    time.sleep(5)
    home_page.click_fullscreen_btn_edge()
    time.sleep(10)
    home_page.click_pause_edge()
    time.sleep(2)
    home_page.click_fullscreen_exit_edge()
    time.sleep(2)

    home_page.click_profile_icon_edge()
    time.sleep(2)
    home_page.click_exit_btn_edge()
    time.sleep(2)
    home_page.click_confirm_exit_edge()
    time.sleep(12)

    driver_edge.get("https://my.proweb.uz/log-in?q=/home")
    time.sleep(5)
    auth_page = AuthPage(driver_edge)
    auth_page.enter_login_edge("998903084927")
    time.sleep(2)
    auth_page.click_btn_password_edge()
    time.sleep(2)
    auth_page.enter_password_edge("asrhdjmgndfbdfndgf")
    time.sleep(2)
    auth_page.click_btn_password_edge()
    time.sleep(10)




#Firefox
def test_auth_firefox(driver_firefox):
    driver_firefox.get("https://my.proweb.uz/log-in?q=/home")
    auth_page = AuthPage(driver_firefox)
    auth_page.enter_login_firefox("998903084927")
    time.sleep(5)
    auth_page.click_btn_login_firefox()
    time.sleep(5)
    auth_page.enter_password_firefox("Mashaalah")
    time.sleep(3)
    auth_page.click_btn_password_firefox()
    time.sleep(5)
    try:
        auth_page.click_btn_session_firefox()
        time.sleep(5)
        auth_page.click_btn_finish_firefox()
        time.sleep(7)
    except:
        pass

    home_page = HomePage(driver_firefox)
    home_page.click_video_instruction_firefox()
    time.sleep(4)
    home_page.click_fullscreen_btn_firefox()
    time.sleep(15)
    home_page.click_pause_firefox()
    time.sleep(3)
    home_page.click_fullscreen_exit_firefox()
    time.sleep(5)
    home_page.click_profile_icon_firefox()
    time.sleep(3)
    home_page.click_exit_btn_firefox()
    time.sleep(3)
    home_page.click_confirm_exit_firefox()
    time.sleep(10)

    driver_firefox.get("https://my.proweb.uz/log-in?q=/home")
    auth_page = AuthPage(driver_firefox)
    auth_page.enter_login_firefox("998903084927")
    time.sleep(5)
    auth_page.click_btn_login_firefox()
    time.sleep(5)
    auth_page.enter_password_firefox("ASDFGHJKeref")
    time.sleep(3)
    auth_page.click_btn_password_firefox()
    time.sleep(10)

