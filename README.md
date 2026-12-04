<div align="center">

# 🔍 V LIVE 댓글 탐색기 (vlive-comment-explorer)
**Python · Selenium · BeautifulSoup 기반 네이버 V LIVE 영상 댓글 수집 · 검색 도구**

![Python](https://img.shields.io/badge/Python-3.x-3776AB?style=flat-square&logo=python&logoColor=white)
![Selenium](https://img.shields.io/badge/Selenium-43B02A?style=flat-square&logo=selenium&logoColor=white)
![BeautifulSoup](https://img.shields.io/badge/BeautifulSoup4-1F2937?style=flat-square)


<p><strong>📅 최초 개발: <code>2019.08.14</code></strong></p>

</div>

---

## ✨ 주요 기능

| 기능 | 설명 |
| :--- | :--- |
| **전체 댓글 수집** | Headless Chrome으로 댓글 페이지를 끝까지 순회하며 닉네임·내용·이모티콘(스티커 URL)·작성 시각을 수집해 `chat_list.txt`로 저장 |
| **1. 챗 내용 검색** | 수집된 댓글 본문에서 특정 키워드가 포함된 내역 조회 (`$back`으로 이전 메뉴 복귀) |
| **2. 게시자 이름 검색** | 특정 닉네임(부분 일치 포함)이 작성한 댓글 목록 조회 |
| **3. 유저 리포트 작성** | 대상 유저의 전체 댓글 내역을 `user report_<유저명>~YYYY-M-D-H-M.txt` 파일로 별도 저장 |

---

## 💡 구현 포인트

- **렌더링 부하 완화**: 페이지네이션을 반복하며 수천~만 건의 댓글을 불러올 때, 이미 로드된 댓글 노드(`li.u_cbox_comment`)를 숨김 처리(`hide()`)해 브라우저 DOM 렌더링 부담을 줄였습니다.
- **1회 수집 후 인메모리 탐색**: 웹 요청에 시간이 오래 걸리는 점을 고려해, 최초 1회 전체 댓글을 수집·저장(`chat_list.txt`)한 뒤 검색과 리포트 생성은 메모리 내 데이터에서 바로 처리하도록 구성했습니다.
- **수집 속도 실측 검증**: 실제 영상 기준으로 댓글 약 1,000건 수집 시 약 1분, 약 10,000건 수집 시 약 40~50분이 소요되는 것을 확인하고 사용 안내서에 명시했습니다.

---

## 📂 프로젝트 구조

```text
├── vlive_comment_explorer.py   # Selenium 댓글 수집, CLI 검색 및 리포트 생성 로직
├── 설명서.txt                   # 사용자 안내서 (UTF-8)
└── README.md
```

---

## 🚀 사용 방법

1. Google Chrome 및 버전에 맞는 `chromedriver.exe`를 `chromedriver_win32/chromedriver.exe` 경로에 준비합니다.
2. 프로그램을 실행한 뒤 V LIVE 영상 URL을 입력합니다.
   ```bash
   python vlive_comment_explorer.py
   ```
3. 댓글 수집이 끝나면 같은 폴더에 `chat_list.txt`가 생성됩니다.
4. 프로그램을 종료하지 않은 상태에서 번호(`1`~`3`)를 선택해 댓글 검색이나 유저 리포트 생성을 진행합니다.

---

## 📌 참고 사항

- **실행 환경**: Windows + Google Chrome + `chromedriver_win32/chromedriver.exe` (`selenium`, `beautifulsoup4` 필요)
- **서비스 상태 안내**: 대상 플랫폼(V LIVE) 서비스가 종료되어 현재는 아카이브 용도로 보관 중인 프로젝트입니다.
