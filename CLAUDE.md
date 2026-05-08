# MVC Pattern PoC

## 프로젝트 개요
Python을 사용한 MVC Pattern 스켈레톤 코드 작성 PoC

## 기술 스택
- Language: Python 3.x
- 외부 의존성: 없음 (표준 라이브러리만 사용)

## 디렉토리 구조
```
mvcPattern/
├── CLAUDE.md
├── PRD.md
├── main.py                   # 진입점 및 예제 도메인 구현체
├── models/
│   ├── __init__.py
│   └── base_model.py         # Model 기반 클래스 (ABC: get / save / validate)
├── views/
│   ├── __init__.py
│   └── base_view.py          # View 기반 클래스 (ABC: render / render_error)
└── controllers/
    ├── __init__.py
    └── base_controller.py    # Controller 기반 클래스 (ABC: handle)
```
