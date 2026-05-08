from abc import ABC, abstractmethod
from typing import Any, Optional


class BaseModel(ABC):
    """
    Model 레이어 기반 클래스.
    데이터 구조 정의 및 비즈니스 로직 처리를 담당한다.
    Controller만 이 클래스를 참조하며, View는 참조하지 않는다.
    """

    @abstractmethod
    def get(self, id: Any) -> Optional[dict]:
        """
        주어진 id에 해당하는 데이터를 조회한다.

        Args:
            id: 조회할 데이터의 식별자

        Returns:
            조회된 데이터 딕셔너리, 없으면 None
        """
        raise NotImplementedError

    @abstractmethod
    def save(self, data: dict) -> bool:
        """
        데이터를 저장한다.

        Args:
            data: 저장할 데이터 딕셔너리

        Returns:
            저장 성공 여부
        """
        raise NotImplementedError

    @abstractmethod
    def validate(self, data: dict) -> bool:
        """
        데이터의 유효성을 검사하는 비즈니스 로직.

        Args:
            data: 검증할 데이터 딕셔너리

        Returns:
            유효성 검사 통과 여부
        """
        raise NotImplementedError
