from abc import ABC, abstractmethod
from typing import Any, Optional


class BaseView(ABC):
    """
    View 레이어 기반 클래스.
    Model 데이터를 입력받아 사용자에게 출력하는 표현 계층을 담당한다.
    Model과 Controller를 직접 참조하지 않는다.
    """

    @abstractmethod
    def render(self, data: Any) -> None:
        """
        데이터를 사용자에게 출력한다.

        Args:
            data: 렌더링할 데이터
        """
        raise NotImplementedError

    @abstractmethod
    def render_error(self, message: str, code: Optional[int] = None) -> None:
        """
        에러 메시지를 사용자에게 출력한다.

        Args:
            message: 출력할 에러 메시지
            code: 에러 코드 (선택)
        """
        raise NotImplementedError
