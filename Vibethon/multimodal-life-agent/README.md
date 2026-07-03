# 멀티모달 라이프 에이전트 - 손 제스처 기반 캘린더 관리 시스템

## 프로젝트 소개
컴퓨터 비전과 딥러닝을 활용하여 손 제스처로 캘린더를 직관적으로 관리할 수 있는 멀티모달 인터페이스 시스템입니다. 웹캠을 통해 실시간으로 손동작을 인식하고, 자연스러운 제스처로 일정을 추가, 수정, 삭제할 수 있습니다.

## 주요 기능
- **실시간 손 제스처 인식**: 웹캠을 통한 실시간 손동작 감지 및 분석
- **직관적인 캘린더 조작**: 
  - 스와이프로 월/주 간 이동
  - 핀치 제스처로 일정 확대/축소
  - 드래그 앤 드롭으로 일정 이동
  - 특정 제스처로 일정 생성/삭제
- **멀티모달 입력**: 제스처와 음성 명령 동시 지원
- **AI 기반 일정 관리**: 자연어 처리를 통한 스마트 일정 추천

## 기술 스택
### 프론트엔드
- React.js / Next.js
- Three.js (3D 인터랙션)
- TailwindCSS

### 백엔드
- FastAPI (Python)
- PostgreSQL
- Redis (캐싱)

### AI/ML
- MediaPipe (손 추적)
- TensorFlow/PyTorch (제스처 분류)
- OpenAI API (자연어 처리)

### 인프라
- Docker
- AWS/GCP
- GitHub Actions (CI/CD)

## 시스템 아키텍처
```
사용자 입력 (웹캠/마이크)
        ↓
  멀티모달 처리 엔진
   ├── 비전 모듈 (손 제스처)
   └── 음성 모듈 (음성 명령)
        ↓
    통합 처리 레이어
        ↓
    캘린더 API
        ↓
    데이터베이스
```

## 설치 방법

### 필수 요구사항
- Python 3.9+
- Node.js 18+
- 웹캠
- PostgreSQL

### 백엔드 설정
```bash
# 가상환경 생성 및 활성화
python -m venv venv
source venv/bin/activate  # Mac/Linux
# venv\Scripts\activate  # Windows

# 의존성 설치
pip install -r requirements.txt

# 환경변수 설정
cp .env.example .env
# .env 파일 수정

# 데이터베이스 마이그레이션
python manage.py migrate

# 서버 실행
uvicorn main:app --reload
```

### 프론트엔드 설정
```bash
# 의존성 설치
npm install

# 개발 서버 실행
npm run dev
```

## 사용 방법

### 지원 제스처
| 제스처 | 기능 | 설명 |
|--------|------|------|
| 👋 손 흔들기 | 시스템 활성화 | 제스처 인식 모드 시작 |
| ☝️ 포인팅 | 날짜 선택 | 특정 날짜 선택 |
| ✌️ V 사인 | 일정 생성 | 새 일정 추가 모드 |
| ✊ 주먹 | 일정 삭제 | 선택된 일정 제거 |
| 🤏 핀치 | 확대/축소 | 캘린더 뷰 조절 |
| 👈👉 스와이프 | 월 이동 | 이전/다음 달로 이동 |
| 🤚 정지 | 취소 | 현재 작업 취소 |

### 음성 명령 예시
- "내일 오후 2시에 회의 일정 추가해줘"
- "이번 주 금요일 일정 모두 보여줘"
- "다음 주 월요일 미팅 취소해줘"

## 프로젝트 구조
```
multimodal-life-agent/
├── frontend/              # React 프론트엔드
│   ├── src/
│   │   ├── components/   # UI 컴포넌트
│   │   ├── hooks/       # 커스텀 훅
│   │   ├── services/    # API 서비스
│   │   └── utils/       # 유틸리티
│   └── public/
├── backend/              # FastAPI 백엔드
│   ├── api/             # API 엔드포인트
│   ├── models/          # 데이터 모델
│   ├── services/        # 비즈니스 로직
│   └── ml/              # ML 모델
├── ml/                  # 머신러닝 모델
│   ├── gesture/         # 제스처 인식
│   ├── voice/          # 음성 처리
│   └── training/       # 학습 스크립트
└── docs/               # 문서
```

## API 문서
- REST API: `http://localhost:8000/docs`
- WebSocket: `ws://localhost:8000/ws`

## 개발 로드맵
- [x] 프로젝트 초기 설정
- [ ] MediaPipe 손 추적 통합
- [ ] 기본 제스처 인식 구현
- [ ] 캘린더 UI 개발
- [ ] 제스처-캘린더 연동
- [ ] 음성 인식 추가
- [ ] 멀티모달 통합
- [ ] 성능 최적화
- [ ] 사용자 테스트
- [ ] 배포

## 기여 방법
1. Fork the Project
2. Create your Feature Branch (`git checkout -b feature/AmazingFeature`)
3. Commit your Changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the Branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 라이선스
MIT License

## 개발자 정보
- **이름**: 이성민
- **학교**: 고려대학교 컴퓨터학과
- **GitHub**: [@danlee-dev](https://github.com/danlee-dev)
- **이메일**: [연락처]

## 참고 자료
- [MediaPipe 공식 문서](https://mediapipe.dev/)
- [TensorFlow.js Hand Pose Detection](https://github.com/tensorflow/tfjs-models/tree/master/hand-pose-detection)
- [Web Speech API](https://developer.mozilla.org/en-US/docs/Web/API/Web_Speech_API)