# 소방 법령 자동 연결 AI 도우미 (FireLaw-Bot)

## 1. 프로젝트 개요
사용자의 소방 관련 질문에 대해 관련 화재안전기술기준(NFTC) 조항을 자동으로 찾아 연결하고 해설을 제공하는 오픈소스 SW입니다.
`src/fire_law_bot` 커스텀 패키지를 통해 법령 데이터 로딩(`law_loader.py`), 유사도/임베딩 기반 법령 매칭(`law_matcher.py`), 설명 생성(`explainer.py`) 기능을 분리했습니다.

## 2. 데모 및 실행 예시
- 터미널 실행 결과 스크린샷: `data/demo_result.png`

## 3. 사용한 패키지 및 버전
Python 3.10+ 표준 라이브러리를 기반으로 동작하며, 선택적으로 HuggingFace 임베딩 모델(`jhgan/ko-sroberta-multitask`) 라우터를 연동합니다.
별도 외부 패키지 설치 없이 실행 가능하며, 로컬 `transformers`/`gradio` 환경 사용 시 해당 패키지를 활용할 수 있습니다.

## 4. 실행 방법
```bash
git clone <https://github.com/Mmisdnfuja/fire-law-bot.git>
cd fire-law-bot
python app.py