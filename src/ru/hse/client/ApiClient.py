from typing import Any

import requests

from ru.hse.IAccountDataSource import IAccountDataSource
from ru.hse.IAuthorizationSource import IAuthorizationSource
from ru.hse.OperationResponse import OperationResponse

REQUEST_TIMEOUT = 10


class ApiClient(IAccountDataSource, IAuthorizationSource):
    def __init__(self, url: str):
        self.connection_uri = url

    def withdraw(self, login: str, session: int, balance: float) -> OperationResponse:
        body = {"login": login, "session": session, "amount": balance}
        return self._post("/account/withdraw", body)

    def deposit(self, login: str, session: int, balance: float) -> OperationResponse:
        body = {"login": login, "session": session, "amount": balance}
        return self._post("/account/deposit", body)

    def get_balance(self, login: str, session: int) -> OperationResponse:
        body = {"login": login, "session": session}
        return self._post("/account/balance", body)

    def register(self, login: str, password: str) -> OperationResponse:
        body = {"login": login, "password": password}
        return self._post("/register", body)

    def login(self, login: str, password: str) -> OperationResponse:
        body = {"login": login, "password": password}
        return self._post("/login", body)

    def logout(self, login: str, active_session: int) -> OperationResponse:
        body = {"login": login, "session": active_session}
        return self._post("/account/logout", body)

    def _post(self, path: str, body: dict[str, Any]) -> OperationResponse:
        headers = {"Content-Type": "application/json"}
        try:
            response = requests.post(
                f"{self.connection_uri}{path}",
                json=body,
                headers=headers,
                timeout=REQUEST_TIMEOUT,
            )
            response.raise_for_status()
            return OperationResponse.from_string(response.text)
        except requests.ConnectionError as ce:
            return OperationResponse(OperationResponse.CONNECTION_ERROR, str(ce))
        except Exception as e:
            return OperationResponse(OperationResponse.UNDEFINED_ERROR, str(e))
