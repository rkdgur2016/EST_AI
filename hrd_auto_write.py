import time
from datetime import datetime
from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait as wd
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.common.keys import Keys

def text_input(subject='AI모델링(정형 데이터)__1',  name="임강혁", member=38):

    class_period = [f"{i}교시" for i in range(1, 9)]

    time_table = [9, 10, 11, 13, 14, 15, 16, 17]
    class_time = [f"{str(hour).zfill(2)}:00 ~ {str(hour).zfill(2)}:50" for hour in time_table]

    return class_period, class_time, subject, name, member

# 크롬 드라이버 생성
driver = webdriver.Chrome(service=ChromeService(ChromeDriverManager().install()))

driver.get("http://hrd.acorncampus.co.kr/worknet/TLogin.asp")
print("페이지 로딩 완료")


id = "임강혁"
pw = "1234"
start_date = '2025-02-10'
end_date = '2025-06-24'
today = datetime.now().strftime("%Y-%m-%d")

diary_path = f'C:/Users/windows10/Desktop/EST_AI/hrd_diary/{today}.txt'

f = open(diary_path, "r", encoding="UTF-8")
diary_data = f.readlines()
diary_data = [line.strip() for line in diary_data if line.strip()]
print(f'다이어리 메모 : {diary_data}')

f.close()

id_place = driver.find_element(By.ID, 'strLoginID')
id_place.send_keys('임강혁')

pw_place = driver.find_element(By.ID, 'strLoginPwd')
pw_place.send_keys('1234')


login_btn = driver.find_element(By.CLASS_NAME, 'btn.btn-info.block.full-width')
login_btn.click()

time.sleep(5)

diary_btn = driver.find_element(By.ID, 'big_class_diary')
diary_btn.click()

wd(driver, 10).until(EC.presence_of_element_located((By.CLASS_NAME, 'menuGo')))

diary_list = driver.find_elements(By.CLASS_NAME, 'menuGo')

for element in diary_list:
    print(element)

diary_list[1].click() #보강훈련일지 클릭

driver.execute_script("""goList('W250207001');""") #과정별 보강훈련일지 스크립트 실행
driver.execute_script("""SDiaryReg('W250207001');""") #보강훈련일지 등록 스크립트 실행

wd(driver, 10).until(EC.presence_of_element_located((By.ID, 'strWDate')))
driver.find_element(By.ID, 'strWDate').send_keys(today) #훈련날짜
driver.find_element(By.ID, 'strStart').send_keys(start_date)
driver.find_element(By.ID, 'strEnd').send_keys(end_date)

for i in range(5):
    driver.execute_script("""AnsRow();""") #보강교육사항 추가 스크립트 실행

tbody = driver.find_element(By.TAG_NAME, 'tbody')
tr_elements = tbody.find_elements(By.TAG_NAME, 'tr')
print(f" tr_elements.length : {len(tr_elements)}")

class_period, class_time, subject, name, member = text_input(subject='AI모델링(시계열 데이터)__5',  name="임강혁", member=35)

member_xpath = f'//*[@id="SDiary"]/div/div/table[1]/tbody/tr[1]/td[1]/input'
member_data = driver.find_element(By.XPATH, member_xpath)
member_data.send_keys(member)

for tr_index, tr in enumerate(tr_elements, start=1):  # tr의 인덱스는 1부터 시작 (XPath 기준)
    if tr_index > len(class_period):  # 입력할 값이 없으면 종료
        break  

    # ✅ `td[1]`에 한 번만 입력하도록 루프 제거
    period_xpath = f'//*[@id="addTable"]/tbody[2]/tr[{tr_index}]/td[1]/input[2]'
    class_time_xpath = f'//*[@id="addTable"]/tbody[2]/tr[{tr_index}]/td[1]/input[4]'
    subject_xpath = f'//*[@id="addTable"]/tbody[2]/tr[{tr_index}]/td[2]/input[2]'
    name_xpath = f'//*[@id="addTable"]/tbody[2]/tr[{tr_index}]/td[3]/input[2]'
    content_xpath = f'//*[@id="addTable"]/tbody[2]/tr[{tr_index}]/td[4]/input[2]'

    try:

        period_data = tr.find_element(By.XPATH, period_xpath)  # `tr` 내부에서 찾기
        period_data.clear()
        period_data.send_keys(class_period[tr_index - 1])  # tr_index에 맞는 교시 입력
        period_data.send_keys(Keys.TAB)  # 다음 입력 필드로 이동

        class_time_data = tr.find_element(By.XPATH, class_time_xpath)  
        class_time_data.send_keys(class_time[tr_index - 1])  
        class_time_data.send_keys(Keys.TAB) 

        subject_data = tr.find_element(By.XPATH, subject_xpath)  
        subject_data.send_keys(subject)  
        subject_data.send_keys(Keys.TAB) 

        name_data = tr.find_element(By.XPATH, name_xpath)  
        name_data.send_keys(name)  
        name_data.send_keys(Keys.TAB) 

        content_data = tr.find_element(By.XPATH, content_xpath)
        content_data.send_keys(diary_data[tr_index - 1].split(":")[1].strip())  
        content_data.send_keys(Keys.TAB) 

    except :
        print(f"❌ {period_xpath} 요소를 찾을 수 없음")

driver.execute_script("""check_submit();""") # 저장
