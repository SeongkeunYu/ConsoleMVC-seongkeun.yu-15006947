# ConsoleMVC

Python MVC 패턴 스켈레톤 코드 PoC

## 개요

Model-View-Controller 패턴의 구조와 역할 분리를 Python으로 검증하는 프로젝트입니다.  
외부 의존성 없이 표준 라이브러리만 사용합니다.

## 아키텍처

```
User Input
    ↓
Controller
  ├── → Model  (데이터 조회/변경)
  └── → View   (결과 렌더링)
```

| 레이어 | 역할 |
|--------|------|
| Model | 데이터 구조 정의 및 비즈니스 로직 처리 |
| View | 사용자에게 데이터를 출력하는 표현 계층 |
| Controller | 사용자 입력을 받아 Model 조작 후 View 렌더링 |

## 디렉토리 구조

```
ConsoleMVC/
├── main.py                   # 진입점 및 예제 도메인 구현체
├── models/
│   └── base_model.py         # Model 기반 클래스 (ABC)
├── views/
│   └── base_view.py          # View 기반 클래스 (ABC)
└── controllers/
    └── base_controller.py    # Controller 기반 클래스 (ABC)
```

## 실행

```bash
python main.py
```

## 기술 스택

- Python 3.x
- 외부 의존성 없음 (표준 라이브러리만 사용)
