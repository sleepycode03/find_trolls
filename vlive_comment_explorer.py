#-*- coding:utf-8 -*-
__author__ = 'happydw03@naver.com'

from selenium import webdriver
from bs4 import BeautifulSoup as bs
import sys, os
import time
from datetime import datetime

def get_search_word():
    print('검색어 입력')
    print('검색어를 정확하게 입력해주세요.')
    print('"$back"라고 입력시 이전 메뉴로 돌아갑니다.')
    user_search = input('-->')
    return user_search

def get_user():
    print('리포트를 작성할 유저 이름을 입력해주세요.')
    print('해당 유저의 이 동영상 댓글 내용을 텍스트 파일로 정리합니다.')
    print('검색어에 해당하는 유저가 여러 명이면 모두 포함해 정리합니다.')
    print('"$back"라고 입력시 이전 메뉴로 돌아갑니다.')
    user_search = input('-->')
    os.system('cls')
    return user_search

def make_user_list(U_I_list):
    nowtime = datetime.now()
    with open("chat_list.txt", "w", encoding='UTF-8') as f:
        f.write('')
        f.write('Now: %s-%s-%s-%s-%s\n' % ( nowtime.year, nowtime.month, nowtime.day,nowtime.hour,nowtime.minute))
        f.write('제목:%s\n'%(video_title))
        f.write(str(len(U_I_list))+'\n')
        for ul in U_I_list:
            f.write('\n-------------------------------------------------------------------------------------------------------\n')
            f.write('%s.닉네임:%s\n'%(ul['chat_count'],ul['name'])) 
            f.write('챗 내용:%s\n'%(ul['message']))
            f.write('이모티콘:%s\n'%(ul['sticker']))
            f.write('작성 시간:%s\n'%(ul['time']))
            f.write('자세한 작성 시각:%s'%(ul['detail_time']))
    
    print('생성 완료되었습니다.')
    time.sleep(1)
    print("'chat_list.txt'를 확인해주세요.")

def upload_vapp_date(u_url):
    global video_title

    options = webdriver.ChromeOptions()
    options.add_argument('-headless')
    options.add_argument('window-size=1920x1080')
    options.add_argument("--disable-gpu")
    options.add_argument('–no-sandbox')
    options.add_argument("--log-level=3")

    driver = webdriver.Chrome('chromedriver_win32/chromedriver.exe',chrome_options=options)
    driver.implicitly_wait(4)

    os.system('cls')
    print('사이트 연동중...')

    driver.get(u_url)

    button_available = driver.find_element_by_css_selector('#cbox_module > div > div.u_cbox_content_wrap > div.u_cbox_paginate')

    print('채팅 리스트 로딩중....')

    no_num = 1
    next_botton = driver.find_element_by_xpath('//*[@id="cbox_module"]/div/div[4]/div[1]/a')
    while not button_available.get_attribute('style') == 'display: none;':
        next_botton.click()
        driver.execute_script("""
                            $("#cbox_module > div > div.u_cbox_content_wrap > ul > li").hide();
                    """)
        print(no_num)
        time.sleep(0.05)
        no_num += 1

    print('채팅 리스트 다운중...')

    html = driver.page_source
    soup = bs(html, 'html.parser')
    video_title = soup.select('#content > div.vlive_section > div > div.vlive_cont > div.vlive_area > div.vlive_info > strong')[0].text.strip()

    user_plus = soup.select('#cbox_module > div > div.u_cbox_content_wrap > ul > li.u_cbox_comment')
    user_list = []

    print('채팅 가져오는중....')
    count = 1
    for n in user_plus:
        user_imformation = {}

        detailed_soup = bs(str(n), 'html.parser')

        user_name = detailed_soup.select_one('div.u_cbox_comment_box.u_cbox_type_profile > div > div.u_cbox_info > span.u_cbox_info_main > span > span > span > span')
        user_imformation['name'] = user_name.text.strip()
        
        user_message = detailed_soup.select_one('div.u_cbox_comment_box.u_cbox_type_profile > div > div.u_cbox_text_wrap > span')
        if not user_message == None:
            user_imformation['message'] = user_message.text.strip()
        else:
            user_imformation['message'] = '없음'
              
        user_sticker = detailed_soup.select_one('div.u_cbox_comment_box.u_cbox_type_profile > div > div.u_cbox_text_wrap > span.u_cbox_sticker_wrap > a > img')
        if not user_sticker == None:
            user_imformation['sticker'] = user_sticker['src']
        else:
            user_imformation['sticker'] = '없음'
        
        user_time = detailed_soup.select_one('div.u_cbox_comment_box.u_cbox_type_profile > div > div.u_cbox_info_base > span.u_cbox_date')
        user_imformation['time'] = user_time.text.strip()
        user_imformation['detail_time'] = user_time['data-value'][:-5]

        user_imformation['chat_count'] = str(count) 

        user_list.append(user_imformation)
        count += 1

    driver.quit()
    return user_list

def print_user_list(obj_list):
    os.system('cls')
    for OL in obj_list:
        print('%s.닉네임:%s\n'%(OL['chat_count'],OL['name'])) 
        print('챗 내용:%s\n'%(OL['message']))
        print('이모티콘:%s\n'%(OL['sticker']))
        print('작성 시간:%s\n'%(OL['time']))
        print('자세한 작성 시각:%s'%(OL['detail_time']))
        print('\n-------------------------------------------------------------------------------------------------------\n')

def search_chat(user_imformation_list):
    os.system('cls')
    while True:
        search_chat_result = []
        user_chat_search = get_search_word()

        if user_chat_search == '$back':
            os.system('cls')
            return 0

        for UIL in user_imformation_list:
            if user_chat_search in UIL['message']:
                search_chat_result.append(UIL)
        print_user_list(search_chat_result)

def search_user(user_imformation_list):
    os.system('cls')
    while True:
        search_user_result = []
        user_user_search = get_search_word()

        if user_user_search == '$back':
            os.system('cls')
            return 0

        for UIL in user_imformation_list:
            if user_user_search in UIL['name']:
                search_user_result.append(UIL)
        print_user_list(search_user_result)

def make_text_file(RUL, user_imformation_list):
    nowtime = datetime.now()
    user_chat_list = []
    for UN in RUL:
        print('리포트 작성 중...')
        user_chat_list = []
        with open('user report~%s-%s-%s-%s-%s.txt' % (str(nowtime.year), str(nowtime.month), str(nowtime.day),str(nowtime.hour),str(nowtime.minute)), "w", encoding='utf-8') as f:
            f.write('video title: %s\n' % (video_title))
            f.write('video URL: %s\n' % (video_url))
            f.write('user name: %s\n\n' % (UN))

            for UIL in user_imformation_list:
                if UIL['name'] == UN:
                    user_chat_list.append(UIL)
            for UCL in user_chat_list:
                f.write('/////////////////////////////////////////////////////////////////////////////////////////////////////////\n')
                f.write('chat number: %s\n'% (UCL['chat_count']))
                f.write('time: %s\n'% (UCL['detail_time']))
                f.write('message: %s\n'% (UCL['message']))
                f.write('sticker: %s\n'% (UCL['sticker']))
        print('완료')

def make_user_report(user_imformation_list):
    os.system('cls')
    while True:
        report_user_name = get_user()
        report_user_list = []

        if report_user_name == '$back':
            os.system('cls')
            return 0

        for UIL in user_imformation_list:
            if report_user_name in UIL['name']:
                if UIL['name'] not in report_user_list:
                    report_user_list.append(UIL['name'])

        make_text_file(report_user_list, user_imformation_list)


def main():
    global video_url
    os.system('cls')
    print("V LIVE 댓글 탐색기")
    print("beta version: 1.0.0")
    print("이 프로그램은 Vapp전용입니다.")
    print("이 프로그램은 '구글크롬'을 사용하기 때문에 크롬이 필요합니다.")
    print("이 프로그램은 Vlive 영상의 댓글을 수집·검색하기 위해 만들어졌습니다.\n")
    print("-----------------------------------------------------------------------------------------------------\n")
    print("댓글을 수집할 영상의 URL(링크)를 입력해주세요.")
    video_url = input('-->')

    os.system('cls')
    user_imfor_list = upload_vapp_date(video_url)
    make_user_list(user_imfor_list)
    while True: #메뉴 루프
        print('다음중 사용할 기능을 선택해주세요.(번호 사용)')
        print('1.챗 내용으로 검색하기')
        print('2.게시자 이름으로 검색하기')
        print('3.유저 리포트 작성')
        user_command = input('-->')
        if user_command == '1':
            search_chat(user_imfor_list)
        elif user_command == '2':
            search_user(user_imfor_list)
        elif user_command == '3':
            make_user_report(user_imfor_list)
        else:
            print('다시 입력해주세요.')

if __name__ == '__main__':
    # try:
    #     try:
            main()
    #     except Exception:
    #         print('오류 발생!!')
    #         sys.exit()
    #         driver.quit()

    # except KeyboardInterrupt:
    #     print('강제 종료')
    #     sys.exit()
    #     driver.quit()