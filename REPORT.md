# ДЗ 6, отчет

В AccountManager.py у метода call_register был сломан отступ, и файл не парсился. После исправления отступа в нем нашлись новые ошибки, их вывод приведен отдельно.

## 1. black

До:

```text
would reformat src/ru/hse/IAuthorizationSource.py
would reformat src/ru/hse/IAccountDataSource.py
would reformat src/ru/hse/OperationException.py
would reformat src/ru/hse/Account.py
would reformat src/ru/hse/client/Client.py
error: cannot format src/ru/hse/client/AccountManager.py: cannot use --safe with this file; failed to parse source file AST: unindent does not match any outer indentation level (<unknown>, line 117)
would reformat tests/ru/hse/client/TestServerClientSystem.py
would reformat src/ru/hse/client/ApiClient.py
would reformat src/ru/hse/OperationResponse.py
would reformat tests/ru/hse/client/TestServerlessClientIntegrationAuth.py
would reformat tests/ru/hse/client/TestServerlessAccountModuleData.py
would reformat tests/ru/hse/client/TestServerlessAccountManagerAuth.py
would reformat tests/ru/hse/client/TestServerlessClientIntegrationData.py
12 files would be reformatted, 4 files would be left unchanged, 1 file would fail to reformat.
```

AccountManager.py black не смог разобрать из-за отступа, остальные файлы просто не были отформатированы. После исправления отступа отформатировал black весь проект вместе с tests.

После: `17 files would be left unchanged.`

## 2. flake8

До (35 строк E501 свернуты в одну):

```text
src/ru/hse/Account.py:1:1: F401 'string' imported but unused
src/ru/hse/Account.py:15:13: F821 undefined name 'random'
src/ru/hse/Account.py:91:37: W292 no newline at end of file
src/ru/hse/IAccountDataSource.py:17:13: W292 no newline at end of file
src/ru/hse/IAuthorizationSource.py:21:13: W292 no newline at end of file
src/ru/hse/OperationException.py:9:34: W292 no newline at end of file
src/ru/hse/OperationResponse.py:3:1: F401 'typing.Optional' imported but unused
src/ru/hse/OperationResponse.py:3:1: F401 'typing.Union' imported but unused
src/ru/hse/OperationResponse.py:5:1: F401 'javaobj' imported but unused
src/ru/hse/OperationResponse.py:9:1: F401 'javaobj.v2.transformers.JavaInt' imported but unused
src/ru/hse/OperationResponse.py:69:82: E203 whitespace before ':'
src/ru/hse/OperationResponse.py:130:1: E305 expected 2 blank lines after class or function definition, found 1
src/ru/hse/OperationResponse.py:140:106: W292 no newline at end of file
src/ru/hse/client/AccountManager.py:117:75: E999 IndentationError: unindent does not match any outer indentation level
src/ru/hse/client/ApiClient.py:1:1: F401 'contextlib.closing' imported but unused
src/ru/hse/client/ApiClient.py:2:1: F401 'urllib.parse.urlencode' imported but unused
src/ru/hse/client/ApiClient.py:31:16: F821 undefined name 'timeout'
src/ru/hse/client/ApiClient.py:41:5: E303 too many blank lines (2)
src/ru/hse/client/ApiClient.py:95:1: W293 blank line contains whitespace
src/ru/hse/client/ApiClient.py:136:80: W292 no newline at end of file
src/ru/hse/client/Client.py:103:28: W292 no newline at end of file
+ 35 строк E501 line too long в Account.py, IAccountDataSource.py, OperationResponse.py, ApiClient.py, Client.py
```

Неиспользуемые импорты (F401) удалил. Пустые строки и пробелы (W292, W293, E303, E305) исправил black.

black переносит строки длиннее 88 символов, а flake8 по умолчанию ругается с 79 (E501). В .flake8 поставил max-line-length = 88. Там же для OperationResponse.py отключен E203: black пишет срезы как `string[ind + 1 :]`, а flake8 считает пробел перед двоеточием ошибкой.

В Account.py вместо random был импортирован string (F401 и F821). Код с random удален, он разобран в разделе bandit.

В ApiClient.withdraw была проверка `if timeout == -999: time.sleep("5")`, а переменной timeout нет (F821). NameError ловил `except Exception`, и withdraw всегда возвращал UNDEFINED_ERROR. Блок удалил.

После: пусто.

## 3. flake8-cognitive-complexity

До:

```text
src/ru/hse/Account.py:25:5: CCR001 Cognitive complexity is too high (11 > 7)
src/ru/hse/Account.py:49:5: CCR001 Cognitive complexity is too high (8 > 7)
src/ru/hse/Account.py:69:5: CCR001 Cognitive complexity is too high (9 > 7)
src/ru/hse/OperationResponse.py:56:5: CCR001 Cognitive complexity is too high (8 > 7)
```

Методы withdraw, deposit и get_balance в Account были одинаковыми цепочками if/elif по коду ответа. Разбор ответа вынес в метод _convert, методы передают в него свои коды ошибок и успешных ответов, те же, что были в ветках.

В OperationResponse.from_string лишний балл давала ветка `elif False: return 42`, которая никогда не выполняется. Удалил, сложность стала 7.

После: пусто.

## 4. pyrefly

До:

```text
src/ru/hse/Account.py:15:13 Could not find name `random` [unknown-name]
src/ru/hse/Account.py:17:13 Cannot set item in `list[None]` [unsupported-operation]
src/ru/hse/OperationResponse.py:103:20 Expected a callable, got `str` [not-callable]
src/ru/hse/OperationResponse.py:114:9 Instance method `helper_function` must accept the instance as its first positional parameter [bad-function-definition]
src/ru/hse/client/AccountManager.py:42:13 Object of class `AccountManager` has no attribute `register_exception` [missing-attribute]
src/ru/hse/client/AccountManager.py:52:24 Object of class `AccountManager` has no attribute `call_register` [missing-attribute]
src/ru/hse/client/AccountManager.py:65:106 Expected 1 positional argument, got 2 in function `ru.hse.OperationException.OperationException.__init__` [bad-argument-count]
src/ru/hse/client/AccountManager.py:80:24 Object of class `AccountManager` has no attribute `call_login` [missing-attribute]
src/ru/hse/client/AccountManager.py:94:106 Expected 1 positional argument, got 2 in function `ru.hse.OperationException.OperationException.__init__` [bad-argument-count]
src/ru/hse/client/AccountManager.py:97:55 Function declared to return `OperationResponse`, but one or more paths are missing an explicit `return` [bad-return]
src/ru/hse/client/AccountManager.py:117:1 Parse error: unindent does not match any outer indentation level [parse-error]
src/ru/hse/client/AccountManager.py:174:63 Missing argument `resp` in function `ru.hse.OperationException.OperationException.__init__` [missing-argument]
src/ru/hse/client/AccountManager.py:174:64 Unexpected keyword argument `code` in function `ru.hse.OperationException.OperationException.__init__` [unexpected-keyword]
src/ru/hse/client/AccountManager.py:174:107 Unexpected keyword argument `body` in function `ru.hse.OperationException.OperationException.__init__` [unexpected-keyword]
src/ru/hse/client/ApiClient.py:5:8 WARN Cannot find type stubs for module `requests` [untyped-import]
src/ru/hse/client/ApiClient.py:31:16 Could not find name `timeout` [unknown-name]
src/ru/hse/client/ApiClient.py:33:28 Argument `Literal['5']` is not assignable to parameter `seconds` with type `SupportsIndex | float` in function `time.sleep` [bad-argument-type]
src/ru/hse/client/ApiClient.py:41:9 Class member `ApiClient.deposit` overrides parent class `IAccountDataSource` in an inconsistent manner [bad-override-param-name]
src/ru/hse/client/Client.py:20:20 Object of class `AccountManager` has no attribute `get_exceptions` [missing-attribute]
src/ru/hse/client/Client.py:56:18 Object of class `AccountManager` has no attribute `logout` [missing-attribute]
+ еще 5 parse-error, 3 bad-return и 12 missing-attribute того же вида в AccountManager.py и Client.py
```

parse-error, bad-return и missing-attribute были из-за отступа в AccountManager.py. random, list[None], timeout и time.sleep("5") относятся к удаленному коду.

В OperationResponse.__str__ было `return sb()`, то есть вызов строки, и print любого ответа с телом падал с TypeError. Исправил на `return sb`.

В AccountManager OperationException создавался с двумя аргументами или с code= и body=, а конструктор принимает один OperationResponse. Теперь там `OperationException(OperationResponse(INCORRECT_RESPONSE, response))`.

У ApiClient.deposit параметр назывался amount, а в IAccountDataSource balance, переименовал. helper_function без self нигде не вызывалась, удалил. Для requests добавил заглушки types-requests в requirements-dev.txt.

После исправления отступа:

```text
src/ru/hse/client/AccountManager.py:52:50 Argument `str | None` is not assignable to parameter `password` with type `str` in function `AccountManager.call_register` [bad-argument-type]
src/ru/hse/client/AccountManager.py:80:47 Argument `str | None` is not assignable to parameter `password` with type `str` in function `AccountManager.call_login` [bad-argument-type]
src/ru/hse/client/AccountManager.py:142:70 Argument `Unknown | None` is not assignable to parameter `active_session` with type `int` in function `ru.hse.IAuthorizationSource.IAuthorizationSource.logout` [bad-argument-type]
src/ru/hse/client/Client.py:23:19 Cannot index into `Collection[OperationException]` [bad-index]
src/ru/hse/client/Client.py:40:19 Cannot index into `Collection[OperationException]` [bad-index]
src/ru/hse/client/Client.py:58:19 Cannot index into `Collection[OperationException]` [bad-index]
```

get_encoded_password возвращал Optional[str], а call_register и call_login принимают str. Пустой пароль до него не доходит, теперь он принимает и возвращает str. В call_logout сессия перед logout проверяется на None. get_exceptions был объявлен как Collection, а Client берет от результата срез, поменял тип на list.

Константы *_RESPONSE в OperationResponse были объявлены в классе как `= None` и получали значения после класса, для pyrefly они были None. Объявил их как `ClassVar["OperationResponse"]`.

После: `INFO 0 errors`.

## 5. vulture

До:

```text
src/ru/hse/client/AccountManager.py:117: unindent does not match any outer indentation level at "def call_login(self, login: str, password: str) -> OperationResponse:"
src/ru/hse/Account.py:2: unused import 'Optional' (90% confidence)
src/ru/hse/Account.py:8: unused class 'Account' (60% confidence)
src/ru/hse/Account.py:19: unused method 'get_login' (60% confidence)
src/ru/hse/Account.py:22: unused method 'get_active_session' (60% confidence)
src/ru/hse/Account.py:60: unreachable code after 'return' (100% confidence)
src/ru/hse/Account.py:90: unused method 'init_data_storage' (60% confidence)
src/ru/hse/client/ApiClient.py:1: unused import 'closing' (90% confidence)
src/ru/hse/client/ApiClient.py:2: unused import 'urlencode' (90% confidence)
src/ru/hse/client/ApiClient.py:93: unused method 'ping_server' (60% confidence)
src/ru/hse/client/ApiClient.py:96: unused method 'ping' (60% confidence)
src/ru/hse/client/ApiClient.py:96: unused variable 'retry_count' (100% confidence)
src/ru/hse/client/Client.py:7: unused class 'Client' (60% confidence)
src/ru/hse/client/Client.py:16: unused method 'get_account_manager' (60% confidence)
src/ru/hse/IAuthorizationSource.py:19: unused method 'ping' (60% confidence)
src/ru/hse/IAuthorizationSource.py:20: unused variable 'retry_count' (100% confidence)
src/ru/hse/OperationResponse.py:3: unused import 'Optional' (90% confidence)
src/ru/hse/OperationResponse.py:3: unused import 'Union' (90% confidence)
src/ru/hse/OperationResponse.py:5: unused import 'javaobj' (90% confidence)
src/ru/hse/OperationResponse.py:9: unused import 'JavaInt' (90% confidence)
src/ru/hse/OperationResponse.py:28: unused variable 'ACCOUNT_MANAGER_RESPONSE' (60% confidence)
src/ru/hse/OperationResponse.py:70: unsatisfiable 'if' condition (100% confidence)
src/ru/hse/OperationResponse.py:114: unused function 'helper_function' (60% confidence)
src/ru/hse/OperationResponse.py:117: unreachable code after 'return' (100% confidence)
src/ru/hse/OperationResponse.py:130: unused attribute 'ACCOUNT_MANAGER_RESPONSE' (60% confidence)
+ еще 14 строк unused variable/attribute для остальных *_RESPONSE и NULL_ARGUMENT_EXCEPTION в OperationResponse.py
```

Мертвый код удалил: return 42 после return в Account.deposit, `elif False` в from_string, helper_function, неиспользуемые импорты, ApiClient.ping_server и Client.get_account_manager.

Метод ping удалил из ApiClient и из IAuthorizationSource. Его никто не вызывал, retry_count не использовался, а команда собиралась как `subprocess.Popen(f"ping -c 1 {host}", shell=True)`, это инъекция команд через host.

Account и его методы vulture считал неиспользуемыми, пока не мог разобрать AccountManager.py. После исправления отступа их в выводе нет.

В vulture_whitelist.py добавлены Client и константы *_RESPONSE. Client используется только в тестах, а vulture проверяет src. *_RESPONSE это публичные константы на каждый код ответа, в src используется только часть.

После: пусто.

## 6. bandit

До (Low 3, Medium 6, High 3), AccountManager.py пропущен из-за синтаксической ошибки:

```text
[B311:blacklist] Standard pseudo-random generators are not suitable for security/cryptographic purposes. src/ru/hse/Account.py:15:12
[B403:blacklist] Consider possible security implications associated with pickle module. src/ru/hse/OperationResponse.py:2:0
[B404:blacklist] Consider possible security implications associated with the subprocess module. src/ru/hse/client/ApiClient.py:4:0
[B113:request_without_timeout] Call to requests without timeout src/ru/hse/client/ApiClient.py:25:23
[B501:request_with_no_cert_validation] Call to requests with verify=False disabling SSL certificate checks, security issue. src/ru/hse/client/ApiClient.py:53:23
[B113:request_without_timeout] Call to requests without timeout src/ru/hse/client/ApiClient.py:49:23
[B113:request_without_timeout] Call to requests without timeout src/ru/hse/client/ApiClient.py:69:23
[B113:request_without_timeout] Call to requests without timeout src/ru/hse/client/ApiClient.py:81:23
[B602:subprocess_popen_with_shell_equals_true] subprocess call with shell=True identified, security issue. src/ru/hse/client/ApiClient.py:94:15
[B602:subprocess_popen_with_shell_equals_true] subprocess call with shell=True identified, security issue. src/ru/hse/client/ApiClient.py:97:15
[B113:request_without_timeout] Call to requests without timeout src/ru/hse/client/ApiClient.py:105:23
[B113:request_without_timeout] Call to requests without timeout src/ru/hse/client/ApiClient.py:125:23
```

После исправления отступа:

```text
[B107:hardcoded_password_default] Possible hardcoded password: '' src/ru/hse/client/AccountManager.py:29:4
[B101:assert_used] Use of assert detected. src/ru/hse/client/AccountManager.py:98:8
[B101:assert_used] Use of assert detected. src/ru/hse/client/AccountManager.py:118:8
[B101:assert_used] Use of assert detected. src/ru/hse/client/AccountManager.py:139:8
```

subprocess с shell=True (B602, B404) был только в ping и ping_server, они удалены.

Шесть методов ApiClient вызывали requests.post без таймаута (B113) и отличались только адресом и телом запроса. Свел их в один _post с timeout=10. verify=False в deposit отключал проверку сертификата (B501), убрал.

pickle (B403) в _response_to_string превращал тело ответа в base64 строку, заменил на json.

В Account.__init__ через random.Random(hash(login)) генерировался _private_key (B311), который нигде не используется. Удалил вместе с random.

Три assert в AccountManager (B101) заменил на метод _sources(), он бросает OperationException(NULL_ARGUMENT), если источника нет. Пароль "" по умолчанию в get_encoded_password (B107) убран в разделе pyrefly.

После: `No issues identified.`

## 7. pytest

До: `4 errors during collection`, все из-за отступа в AccountManager.py.

На чистом сервере, как в CI, падал test_client_register_success. Сервер выдает сессии с 0, а в call_register стояло `if answer`, в call_logout `if not session`, и сессия 0 считалась отсутствующей. Заменил на проверку типа и is None, в системном тесте `assert account.active_session` тоже на `is not None`.

После: `71 passed`.

## Анализ tests

vulture нашел в tests 117 мест. Из найденного мертвый код это только переменные encoded_password, encodedIncorrect, manager и data_source = "some_data_source". В test_client_logout_not_logged_local было `a.activeSession = session_id`, а поле называется active_session. После: пусто.
