from typing import Any, Optional

from models.base_model import BaseModel
from views.base_view import BaseView
from controllers.base_controller import BaseController


# ── 예제 도메인: User ────────────────────────────────────────────────────────

class UserModel(BaseModel):
    """인메모리 사용자 데이터를 관리하는 Model 구현체."""

    _store: dict = {
        1: {"id": 1, "name": "Alice", "email": "alice@example.com"},
        2: {"id": 2, "name": "Bob",   "email": "bob@example.com"},
    }

    def get(self, id: Any) -> Optional[dict]:
        return self._store.get(id)

    def save(self, data: dict) -> bool:
        if not self.validate(data):
            return False
        self._store[data["id"]] = data
        return True

    def validate(self, data: dict) -> bool:
        return "id" in data and "name" in data and "email" in data


class UserView(BaseView):
    """사용자 데이터를 콘솔에 출력하는 View 구현체."""

    def render(self, data: Any) -> None:
        if data is None:
            self.render_error("데이터가 존재하지 않습니다.")
            return
        print(f"  [User] id={data['id']} | name={data['name']} | email={data['email']}")

    def render_error(self, message: str, code: Optional[int] = None) -> None:
        prefix = f"[ERROR {code}]" if code else "[ERROR]"
        print(f"  {prefix} {message}")


class UserController(BaseController):
    """UserModel과 UserView를 조합하여 사용자 요청을 처리하는 Controller 구현체."""

    def handle(self, request: Any) -> None:
        """
        request 형식:
            {"action": "get",  "id": <int>}
            {"action": "save", "data": <dict>}
        """
        action = request.get("action")

        if action == "get":
            user = self.model.get(request["id"])
            self.view.render(user)

        elif action == "save":
            success = self.model.save(request["data"])
            if success:
                print(f"  [저장 완료] id={request['data']['id']}")
            else:
                self.view.render_error("유효하지 않은 데이터입니다.", code=400)

        else:
            self.view.render_error(f"알 수 없는 액션: {action}", code=404)


# ── 진입점 ───────────────────────────────────────────────────────────────────

def main() -> None:
    controller = UserController(model=UserModel(), view=UserView())

    scenarios = [
        ("존재하는 사용자 조회 (id=1)",   {"action": "get",  "id": 1}),
        ("존재하지 않는 사용자 조회 (id=99)", {"action": "get",  "id": 99}),
        ("새 사용자 저장",               {"action": "save", "data": {"id": 3, "name": "Charlie", "email": "charlie@example.com"}}),
        ("저장된 사용자 조회 (id=3)",     {"action": "get",  "id": 3}),
        ("유효하지 않은 데이터 저장",      {"action": "save", "data": {"id": 4}}),
        ("알 수 없는 액션",              {"action": "delete", "id": 1}),
    ]

    for title, request in scenarios:
        print(f"\n[시나리오] {title}")
        controller.handle(request)


if __name__ == "__main__":
    main()
