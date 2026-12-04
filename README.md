<div align="center">

# 🔍 V LIVE 댓글 탐색기 (vlive-comment-explorer)
**Python · Selenium · BeautifulSoup 기반 네이버 V LIVE 영상 댓글 수집 · 검색 도구**

![Python](https://img.shields.io/badge/Python-3.x-3776AB?style=flat-square&logo=python&logoColor=white)
![Selenium](https://img.shields.io/badge/Selenium-43B02A?style=flat-square&logo=selenium&logoColor=white)
![BeautifulSoup](https://img.shields.io/badge/BeautifulSoup4-1F2937?style=flat-square)

<p><strong>📅 <code>2019.08.14</code></strong></p>

</div>

---

## 📌 프로젝트 소개

특정 영상 페이지에 달린 수천~수만 건의 댓글을 자동으로 수집한 뒤, 원하는 키워드나 특정 작성자의 댓글만 빠르게 필터링해 텍스트 리포트로 추출할 수 있도록 만든 **Python CLI 크롤링·분석 도구**입니다.

---

## 🛠 기술 스택

| 구분 | 기술 | 사용 목적 |
| :--- | :--- | :--- |
| **Language** | Python 3.x | CLI 메뉴 루프, 문자열 검색 및 파일 출력 |
| **Browser Automation** | Selenium (`ChromeOptions`, Headless) | 동적 댓글 더보기 버튼 반복 클릭 및 DOM 제어 |
| **HTML Parsing** | BeautifulSoup4 (`bs4`) | 수집된 페이지 소스에서 닉네임·본문·이모티콘·시각 추출 |
| **Standard Library** | `os`, `sys`, `time`, `datetime` | 파일 저장, 대기 제어 및 리포트 타임스탬프 생성 |

---

## ⚙️ 작동 흐름

1. **Headless Chrome 연동 및 페이지네이션 (`upload_vapp_date`)**
   - 사용자가 입력한 V LIVE 영상 URL로 접속한 뒤, 더보기 영역(`.u_cbox_paginate`)이 `display: none`이 될 때까지 다음 버튼(`next_botton`)을 반복 클릭합니다.
   - 대량 댓글 로딩 시 이미 로드된 `<li>` 노드를 `hide()` 처리해 브라우저 렌더링 부하를 완화합니다.
2. **HTML 파싱 및 전체 저장 (`BeautifulSoup` → `make_user_list`)**
   - 페이지 전체 소스를 파싱해 각 댓글의 `chat_count`, `name`, `message`, `sticker`(이모티콘 이미지 URL), `time`, `detail_time`을 추출합니다.
   - 전체 댓글 데이터를 같은 폴더의 `chat_list.txt` 파일로 저장합니다.
3. **인메모리 CLI 탐색 및 유저 리포트 생성**
   - 최초 1회 수집된 메모리 리스트(`user_imfor_list`)를 유지한 채 아래 3가지 메뉴를 반복 실행합니다.
     - **`1. 챗 내용으로 검색하기`**: 키워드 포함 댓글 콘솔 출력 (`$back`으로 복귀)
     - **`2. 게시자 이름으로 검색하기`**: 닉네임 포함 댓글 콘솔 출력
     - **`3. 유저 리포트 작성`**: 대상 유저의 모든 댓글을 모아 `user report_<유저명>~YYYY-M-D-H-M.txt` 파일 생성

---

## 💡 구현 포인트

- **렌더링 부하 완화**: 수천 건 이상의 동적 댓글을 한 페이지에 누적 로딩할 때 발생하는 DOM 렌더링 지연을 줄이기 위해 스크립트로 이전 댓글 노드를 숨김 처리했습니다.
- **실측 성능 검증**: 실제 영상 기준 댓글 약 1,000건 약 1분, 약 10,000건 약 40~50분 소요됨을 측정해 `설명서.txt`에 안내했습니다.

---

## 📂 프로젝트 구조

```text
├── vlive_comment_explorer.py   # Selenium 댓글 수집, CLI 검색 및 리포트 생성 로직
├── 설명서.txt                   # 사용자 안내서 (UTF-8)
└── README.md
```

---

## 🚀 사용 방법

1. Windows 환경에서 Google Chrome과 버전에 맞는 `chromedriver.exe`를 `chromedriver_win32/chromedriver.exe` 경로에 배치합니다.
2. 의존 패키지 설치 후 스크립트를 실행합니다.
   ```bash
   pip install selenium beautifulsoup4
   python vlive_comment_explorer.py
   ```
3. 영상 URL을 입력해 댓글 수집이 완료되면(`chat_list.txt` 생성 확인), 프로그램을 종료하지 않고 메뉴 번호(`1`~`3`)를 선택해 검색·리포트 추출을 진행합니다.

> 📌 **참고**: 대상 플랫폼(V LIVE) 서비스가 종료되어 현재는 아카이브 용도로 보관 중인 프로젝트입니다.
