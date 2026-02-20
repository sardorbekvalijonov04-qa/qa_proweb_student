from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait

class HomePage():
    def __init__(self, driver):
        self.driver = driver
#Chrome
        self.video_instruction = (By.CSS_SELECTOR, "#app > div > div.home-content > div > div > div > div > div.home__education > div.home__education-page > div > div.home-card.pointer")
        self.fullscreen_btn = (By.CSS_SELECTOR, "#app > div > div.home-instruction > div > div.home-instruction__content-main > div > div > div.video-player-proweb__controlls > div.video-player-proweb__controllers > div.video-player-proweb__controllers-right > button:nth-child(5)")
        self.play_btn = (By.CSS_SELECTOR, "#app > div > div.home-instruction > div > div.home-instruction__content-main > div > div > div.video-player-proweb__controlls > div.video-player-proweb__controllers > div.video-player-proweb__controllers-left > button.video-player-proweb__controllers-play")
        self.fullscreen_exit = (By.CSS_SELECTOR, "#app > div > div.home-instruction > div > div.home-instruction__content-main > div > div > div.video-player-proweb__controlls > div.video-player-proweb__controllers > div.video-player-proweb__controllers-right > button:nth-child(5)")
        self.pause = (By.CSS_SELECTOR, "#app > div > div.home-instruction > div > div.home-instruction__content-main > div > div > div.video-player-proweb__actinview")
        self.profile_icon = (By.CSS_SELECTOR, "#app > div > div.header > div > div.header__avatar")
        self.exit_btn = (By.CSS_SELECTOR, "#app > div > div.inforation > div > div > div:nth-child(5) > div")
        self.confirm_exit = (By.CSS_SELECTOR, "#dialog > div > div > div.material-dialog__window-actions > button:nth-child(2)")

# Edge
        self.video_instruction_edge = (By.CSS_SELECTOR, "#app > div > div.home-content > div > div > div > div > div.home__education > div.home__education-page > div > div.home-card.pointer")
        self.fullscreen_btn_edge = (By.XPATH, '//*[@id="app"]/div/div[3]/div/div[1]/div/div/div[2]/div[2]/div[2]/button[4]')
        self.pause_edge = (By.CSS_SELECTOR, "#app > div > div.home-instruction > div > div.home-instruction__content-main > div > div > div.video-player-proweb__actinview")
        self.fullscreen_exit_edge = (By.CSS_SELECTOR, "#app > div > div.home-instruction > div > div.home-instruction__content-main > div > div > div.video-player-proweb__controlls > div.video-player-proweb__controllers > div.video-player-proweb__controllers-right > button:nth-child(5)")
        self.profile_icon_edge = (By.CSS_SELECTOR, "#app > div > div.header > div > div.header__avatar")
        self.exit_btn_edge = (By.CSS_SELECTOR, "#app > div > div.inforation > div > div > div:nth-child(5) > div")
        self.confirm_exit_edge = (By.CSS_SELECTOR, "#dialog > div > div > div.material-dialog__window-actions > button:nth-child(2)")


#Firefox
        self.video_instruction_firefox = (By.CSS_SELECTOR, "div.home-card:nth-child(1)")
        self.fullscreen_btn_firefox = (By.CSS_SELECTOR, 'button.video-player-proweb__controllers-container:nth-child(4)')
        self.pause_firefox = (By.CSS_SELECTOR, '.video-player-proweb__actinview')
        # self.play_btn_firefox = (By.CSS_SELECTOR, '.video-player-proweb__controllers-play')
        self.fullscreen_exit_firefox = (By.CSS_SELECTOR, 'button.video-player-proweb__controllers-container:nth-child(4)')
        self.profile_icon_firefox = (By.CSS_SELECTOR, '.avatar__hover')
        self.exit_btn_firefox = (By.CSS_SELECTOR, 'div.inforation-user__container-block:nth-child(5) > div:nth-child(1)')
        self.confirm_exit_firefox = (By.CSS_SELECTOR, 'button.material-text-button:nth-child(2)')




#Chrome
    def click_video_instruction(self):
        wait = WebDriverWait(self.driver, 10)
        wait.until(EC.element_to_be_clickable(self.video_instruction)).click()

    def click_play_btn(self):
        wait = WebDriverWait(self.driver, 10)
        wait.until(EC.element_to_be_clickable(self.play_btn)).click()

    def click_fullscreen_btn(self):
        wait = WebDriverWait(self.driver, 10)
        wait.until(EC.element_to_be_clickable(self.fullscreen_btn)).click()

    def click_pause(self):
        wait = WebDriverWait(self.driver, 10)
        wait.until(EC.element_to_be_clickable(self.pause)).click()

    def click_fullscreen_exit(self):
        wait = WebDriverWait(self.driver, 10)
        wait.until(EC.element_to_be_clickable(self.fullscreen_exit)).click()

    def click_profile_icon(self):
        wait = WebDriverWait(self.driver, 10)
        wait.until(EC.element_to_be_clickable(self.profile_icon)).click()

    def click_exit_btn(self):
        wait = WebDriverWait(self.driver, 10)
        wait.until(EC.element_to_be_clickable(self.exit_btn)).click()

    def click_confirm_exit(self):
        wait = WebDriverWait(self.driver, 10)
        wait.until(EC.element_to_be_clickable(self.confirm_exit)).click()



#Edge
    def click_video_instruction_edge(self):
        wait = WebDriverWait(self.driver, 10)
        wait.until(EC.element_to_be_clickable(self.video_instruction_edge)).click()

    def click_fullscreen_btn_edge(self):
        wait = WebDriverWait(self.driver, 10)
        wait.until(EC.element_to_be_clickable(self.fullscreen_btn_edge)).click()

    def click_pause_edge(self):
        wait = WebDriverWait(self.driver, 10)
        wait.until(EC.element_to_be_clickable(self.pause_edge)).click()

    def click_fullscreen_exit_edge(self):
        wait = WebDriverWait(self.driver, 10)
        wait.until(EC.element_to_be_clickable(self.fullscreen_exit_edge)).click()

    def click_profile_icon_edge(self):
        wait = WebDriverWait(self.driver, 10)
        wait.until(EC.element_to_be_clickable(self.profile_icon_edge)).click()

    def click_exit_btn_edge(self):
        wait = WebDriverWait(self.driver, 10)
        wait.until(EC.element_to_be_clickable(self.exit_btn_edge)).click()

    def click_confirm_exit_edge(self):
        wait = WebDriverWait(self.driver, 10)
        wait.until(EC.element_to_be_clickable(self.confirm_exit_edge)).click()





#Firefox
    def click_video_instruction_firefox(self):
        wait = WebDriverWait(self.driver, 10)
        wait.until(EC.element_to_be_clickable(self.video_instruction_firefox)).click()

    def click_fullscreen_btn_firefox(self):
        wait = WebDriverWait(self.driver, 10)
        wait.until(EC.element_to_be_clickable(self.fullscreen_btn_firefox)).click()

    def click_pause_firefox(self):
        wait = WebDriverWait(self.driver, 10)
        wait.until(EC.element_to_be_clickable(self.pause_firefox)).click()

    def click_play_btn_firefox(self):
        wait = WebDriverWait(self.driver, 10)
        wait.until(EC.element_to_be_clickable(self.play_btn_firefox)).click()

    def click_fullscreen_exit_firefox(self):
        wait = WebDriverWait(self.driver, 10)
        wait.until(EC.element_to_be_clickable(self.fullscreen_exit_firefox)).click()

    def click_profile_icon_firefox(self):
        wait = WebDriverWait(self.driver, 10)
        wait.until(EC.element_to_be_clickable(self.profile_icon_firefox)).click()

    def click_exit_btn_firefox(self):
        wait = WebDriverWait(self.driver, 10)
        wait.until(EC.element_to_be_clickable(self.exit_btn_firefox)).click()

    def click_confirm_exit_firefox(self):
        wait = WebDriverWait(self.driver, 10)
        wait.until(EC.element_to_be_clickable(self.confirm_exit_firefox)).click()
