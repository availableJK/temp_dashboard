# Plotly Dash Sales Dashboard

Python Plotly Dash 기반의 샘플 매출 대시보드입니다. 클라우드 배포를 위해 `server = app.server`를 포함하고, Gunicorn 실행 명령을 제공합니다.

## 구성

- `app.py`: Dash 애플리케이션 본문
- `requirements.txt`: 설치 패키지 목록
- `.gitignore`: Python/Dash 프로젝트용 제외 파일

## 주요 기능

- 샘플 매출 데이터 내장
- KPI 카드 3개: 총 매출, 총 주문 수, 평균 주문 금액
- 지역 필터 드롭다운
- Plotly 그래프 2개: 월별 매출 추이, 카테고리별 매출
- 클라우드 서버 배포용 WSGI 서버 객체: `server = app.server`

## 로컬 실행

Python 3.10 이상을 권장합니다.

```bash
python -m venv .venv
```

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

macOS/Linux:

```bash
source .venv/bin/activate
```

패키지 설치:

```bash
pip install -r requirements.txt
```

앱 실행:

```bash
python app.py
```

브라우저에서 다음 주소를 엽니다.

```text
http://127.0.0.1:8050
```

## Gunicorn 배포 실행

Linux 기반 클라우드 서버 또는 컨테이너 환경에서 다음 명령으로 실행할 수 있습니다.

```bash
gunicorn app:server --bind 0.0.0.0:$PORT
```

`$PORT` 환경 변수가 없는 서버에서는 예를 들어 다음처럼 포트를 직접 지정합니다.

```bash
gunicorn app:server --bind 0.0.0.0:8050
```

## 설치 패키지

`requirements.txt` 기준 설치 패키지는 다음과 같습니다.

- `dash`: Dash 웹 애플리케이션 프레임워크
- `plotly`: 인터랙티브 차트
- `pandas`: 샘플 매출 데이터 처리
- `gunicorn`: 클라우드 Linux 환경용 WSGI 서버
