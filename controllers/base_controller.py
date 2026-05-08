from abc import ABC, abstractmethod
from typing import Any

from models.base_model import BaseModel
from views.base_view import BaseView


class BaseController(ABC):
    """
    Controller 레이어 기반 클래스.
    사용자 입력을 받아 Model을 조작하고 View를 통해 결과를 반환한다.
    의존성 주입 방식으로 Model과 View 인스턴스를 주입받는다.
    """

    def __init__(self, model: BaseModel, view: BaseView) -> None:
        """
        Args:
            model: 데이터 처리를 담당하는 Model 인스턴스
            view: 결과 출력을 담당하는 View 인스턴스
        """
        self.model = model
        self.view = view

    @abstractmethod
    def handle(self, request: Any) -> None:
        """
        사용자 요청을 처리한다.
        처리 흐름: 입력 수신 → Model 조작 → View 렌더링

        Args:
            request: 사용자 요청 데이터
        """
        raise NotImplementedError
