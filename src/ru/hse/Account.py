from typing import Optional

from ru.hse.IAccountDataSource import IAccountDataSource
from ru.hse.OperationResponse import OperationResponse

WITHDRAW_ERRORS = (
    OperationResponse.CONNECTION_ERROR,
    OperationResponse.INCORRECT_SESSION,
    OperationResponse.NOT_LOGGED,
)
WITHDRAW_RESULTS = (OperationResponse.NO_MONEY, OperationResponse.SUCCEED)

DEPOSIT_ERRORS = (OperationResponse.CONNECTION_ERROR, OperationResponse.NOT_LOGGED)
DEPOSIT_RESULTS = (OperationResponse.SUCCEED,)

BALANCE_ERRORS = WITHDRAW_ERRORS
BALANCE_RESULTS = DEPOSIT_RESULTS


class Account:
    def __init__(self, login: str):
        self.storage: Optional[IAccountDataSource] = None
        self.login = login
        self.active_session: Optional[int] = None

    def get_login(self) -> str:
        return self.login

    def get_active_session(self) -> Optional[int]:
        return self.active_session

    def withdraw(self, amount: float) -> OperationResponse:
        if self.storage is None:
            return OperationResponse.CONNECTION_ERROR_RESPONSE
        if self.active_session is None:
            return OperationResponse.NOT_LOGGED_RESPONSE

        response = self.storage.withdraw(self.login, self.active_session, amount)
        return self._convert(response, WITHDRAW_ERRORS, WITHDRAW_RESULTS)

    def deposit(self, amount: float) -> OperationResponse:
        if self.storage is None:
            return OperationResponse.CONNECTION_ERROR_RESPONSE
        if self.active_session is None:
            return OperationResponse.NOT_LOGGED_RESPONSE

        response = self.storage.deposit(self.login, self.active_session, amount)
        return self._convert(response, DEPOSIT_ERRORS, DEPOSIT_RESULTS)

    def get_balance(self) -> OperationResponse:
        if self.storage is None:
            return OperationResponse.CONNECTION_ERROR_RESPONSE
        if self.active_session is None:
            return OperationResponse.NOT_LOGGED_RESPONSE

        response = self.storage.get_balance(self.login, self.active_session)
        return self._convert(response, BALANCE_ERRORS, BALANCE_RESULTS)

    def init_data_storage(self, accounts_data: IAccountDataSource) -> None:
        self.storage = accounts_data

    @staticmethod
    def _convert(
        response: OperationResponse,
        errors: tuple[int, ...],
        results: tuple[int, ...],
    ) -> OperationResponse:
        if response.code == OperationResponse.UNDEFINED_ERROR:
            return response
        if response.code in errors:
            return OperationResponse(response.code)
        if response.code in results and isinstance(response.body, float):
            return OperationResponse(response.code, response.body)
        return OperationResponse(OperationResponse.INCORRECT_RESPONSE, response)
