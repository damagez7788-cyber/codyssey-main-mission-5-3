# Mini Git — 커밋의 연결을 살펴보는 프로그램

강준권 · 코디세이 본과정 5-3.
파일 본문을 추적하는 실제 Git이 아니라 커밋 메타데이터를 연결하는 Python 표준 라이브러리 프로그램입니다. 네트워크·영구 저장은 없고 종료하면 기록이 사라집니다.

## 과제 목표와 확인 위치

실행 기록에 있는 네 개의 커밋을 예로 들었습니다. 긴 커밋 번호는 읽기 쉽게 마지막 숫자로 줄였습니다. 1에서 갈라진 2와 3이 4에서 다시 합쳐집니다.

### 1. 커밋을 연결한 그래프가 한 바퀴 돌지 않는 이유

**커밋**은 변경 기록 한 건입니다. 새 커밋을 만들 때 바로 앞의 기록을 부모로 저장합니다. 브랜치는 작업 흐름의 끝을 가리키며 두 갈래를 병합할 때는 부모가 둘일 수 있습니다. 새 기록은 이미 존재하는 부모만 가리키므로 부모를 계속 따라가도 출발점으로 돌아올 수 없습니다. 이렇게 방향이 있고 순환이 없는 구조가 **DAG**입니다.

**구현 내용 및 확인 방법**

기록에서 1번 이후 feature의 2번과 main의 3번이 만들어집니다. 4번은 양쪽을 합친 커밋입니다. 코드에서 부모 목록과 부모별 자식 목록을 각각 어떻게 채우는지 비교합니다.

**관련 소스코드**

- [커밋 구조 · `repository.py` 7~12줄](https://github.com/damagez7788-cyber/codyssey-main-mission-5-3/blob/main/repository.py#L7-L12)
- [부모 연결과 병합 · `repository.py` 28~45줄](https://github.com/damagez7788-cyber/codyssey-main-mission-5-3/blob/main/repository.py#L28-L45)
- [브랜치와 병합 기록 · `evidence/repl.txt` 21~27줄](https://github.com/damagez7788-cyber/codyssey-main-mission-5-3/blob/main/evidence/repl.txt#L21-L27)

### 2. 모든 부모가 먼저 나오는 로그 만들기

커밋이 빠르게 만들어지면 같은 시각을 가질 수 있어 시각만 정렬해서는 부모 순서를 확정하기 어렵습니다. **위상 정렬**은 먼저 나와야 하는 항목을 모두 출력한 뒤 다음 항목을 내보내는 방법입니다. 각 커밋에 아직 출력되지 않은 부모가 몇 개인지 기록합니다.

**구현 내용 및 확인 방법**

부모 수가 0인 1번을 먼저 출력합니다. 2번과 3번 중 하나를 출력해도 4번에는 아직 부모가 하나 남습니다. 둘을 모두 출력해야 4번이 대기열에 들어갑니다. 기본 `LOG`와 날짜순 정렬이 다른 기준을 쓰는 이유입니다.

**관련 소스코드**

- [남은 부모 수 계산 · `algorithms.py` 12~22줄](https://github.com/damagez7788-cyber/codyssey-main-mission-5-3/blob/main/algorithms.py#L12-L22)
- [로그 방식 선택 · `repository.py` 48~52줄](https://github.com/damagez7788-cyber/codyssey-main-mission-5-3/blob/main/repository.py#L48-L52)
- [부모 우선 출력 · `evidence/repl.txt` 28~35줄](https://github.com/damagez7788-cyber/codyssey-main-mission-5-3/blob/main/evidence/repl.txt#L28-L35)

### 3. 두 커밋 사이의 최단 경로와 모든 조상 찾기

`PATH`는 부모와 자식 양쪽으로 이동할 수 있는 연결에서 가까운 곳부터 한 단계씩 확인하는 **너비 우선 탐색(BFS)**을 사용합니다. 각 연결을 한 걸음으로 세므로 처음 도착한 경로가 가장 짧습니다. `ANCESTORS`는 부모 방향으로만 깊이 따라가는 **깊이 우선 탐색(DFS)**을 사용하며 이미 본 조상은 건너뜁니다.

**구현 내용 및 확인 방법**

1번에서 4번으로 가는 경로는 1 → 2 → 4가 출력됩니다. 4번의 조상을 찾으면 다른 갈래인 3번도 포함해 1·2·3이 나옵니다. 공통 조상인 1번은 한 번만 나오고 출발점인 4번은 제외됩니다.

**관련 소스코드**

- [최단 경로와 조상 탐색 · `algorithms.py` 24~44줄](https://github.com/damagez7788-cyber/codyssey-main-mission-5-3/blob/main/algorithms.py#L24-L44)
- [두 결과 비교 · `evidence/repl.txt` 36~42줄](https://github.com/damagez7788-cyber/codyssey-main-mission-5-3/blob/main/evidence/repl.txt#L36-L42)

### 4. 병합 정렬의 시간과 같은 값의 순서

직접 구현한 **병합 정렬**은 목록을 반씩 나누고 작은 목록부터 순서대로 합칩니다. 항목이 n개일 때 나누는 단계는 약 log n번이고 각 단계에서 합쳐 볼 항목은 총 n개입니다. 평균과 최악 모두 O(n log n)입니다.

**구현 내용 및 확인 방법**

날짜나 작성자 이름이 같으면 합치는 과정에서 왼쪽 항목을 먼저 고릅니다. 코드의 `<=`가 이 규칙입니다. 같은 기준값을 가진 항목의 원래 순서를 지키는 방식을 **안정 정렬**이라고 합니다.

**관련 소스코드**

- [반으로 나누고 합치는 코드 · `algorithms.py` 2~10줄](https://github.com/damagez7788-cyber/codyssey-main-mission-5-3/blob/main/algorithms.py#L2-L10)
- [같은 값의 순서 검사 · `tests/test_graph.py` 30~33줄](https://github.com/damagez7788-cyber/codyssey-main-mission-5-3/blob/main/tests/test_graph.py#L30-L33)

### 5. 역색인으로 원하는 기록을 바로 찾는 방법

**역색인**은 단어에서 그 단어가 들어간 기록 번호를 찾는 목록입니다. 커밋을 만들 때 메시지를 소문자로 바꾸고 공백으로 나눈 단어마다 번호를 추가합니다. 작성자 이름은 별도로 관리합니다. 미리 색인을 만드는 시간과 저장 공간을 들여 반복 조회 비용을 줄였습니다.

**구현 내용 및 확인 방법**

`SEARCH login`을 실행하면 `Add login` 기록이 나옵니다. 전체 커밋 n건을 훑는 검색은 최소 n건을 확인합니다. 색인은 단어 길이를 고정하면 평균 O(1)에 번호 목록을 찾고, 일치한 k건을 꺼내는 데 O(k)가 듭니다. 단어의 일부가 아닌 등록한 단어 단위로 찾습니다.

**관련 소스코드**

- [단어와 작성자 색인 · `repository.py` 39~40줄](https://github.com/damagez7788-cyber/codyssey-main-mission-5-3/blob/main/repository.py#L39-L40)
- [검색 결과 구성 · `repository.py` 58~61줄](https://github.com/damagez7788-cyber/codyssey-main-mission-5-3/blob/main/repository.py#L58-L61)
- [전체 순회 방지 검사 · `tests/test_graph.py` 22~29줄](https://github.com/damagez7788-cyber/codyssey-main-mission-5-3/blob/main/tests/test_graph.py#L22-L29)
- [검색 결과 · `evidence/repl.txt` 43~44줄](https://github.com/damagez7788-cyber/codyssey-main-mission-5-3/blob/main/evidence/repl.txt#L43-L44)

## 실행

```sh
python3 main.py
python3 -m unittest discover -s tests -v
```

첫 줄은 main.py를 실행하고 `mini-git>`에서 명령을 기다립니다. 둘째 줄은 tests 폴더의 자동 검사를 자세히 실행합니다. `OK`는 검사 통과, `FAILED`는 실패입니다. Windows에서 실행기 이름이 python이면 python3 대신 사용합니다. quit/exit, Ctrl+C, EOF로 종료합니다.

## 명령 예시와 뜻

```text
INIT "강준권"           # main 브랜치와 작성자 설정
COMMIT "First note"     # 현재 HEAD를 부모로 커밋 생성
BRANCH feature          # 현재 커밋을 가리키는 브랜치 생성
SWITCH feature          # 작업 브랜치 변경
COMMIT "Add login"      # 작업 기록 추가
SWITCH main
COMMIT "Add payment"
MERGE feature           # 선택 보너스: 두 부모 커밋 생성
LOG                     # 모든 브랜치, 부모가 자식보다 먼저
LOG --sort-by=date      # 날짜 오름차순
LOG --sort-by=author    # 작성자 오름차순
SEARCH login            # 공백 토큰 단위·대소문자 무시 검색
SEARCH --author=강준권  # 작성자 정확히 일치하는 기록 검색
ANCESTORS 000000000004  # 지정 커밋의 모든 조상
PATH 000000000001 000000000004 # 부모 간선을 무방향으로 보고 최단 경로
QUIT
```

위는 사용 예시입니다. 실제 출력은 evidence에 기록합니다. `Initialized repository`는 초기화 성공, `Created branch`는 분기 생성, `Switched to branch`는 전환 성공입니다. 커밋 응답의 대괄호는 브랜치와 커밋 식별자입니다. 없는 대상은 `Unknown branch`/`Unknown commit`, 문법 오류는 `Invalid args`, 연결 경로 없음은 `No path`입니다. INIT 재실행은 기존 데이터를 초기화하지 않습니다.

## 설계와 복잡도

- repository.py: Commit은 hash/message/author/timestamp/parents를 가집니다. 12자리 16진수 증가 연번으로 세션 내 유일성을 보장합니다. 이미 존재하는 커밋만 부모로 넣으므로 DAG입니다. SHA 암호 해시의 보안 성질을 주장하지 않습니다. 브랜치는 커밋을 가리키는 포인터입니다.
- algorithms.py: Kahn 위상 정렬 O(V+E), 준비된 노드는 생성 순으로 처리합니다. 기본 LOG는 모든 브랜치를 포함합니다. 날짜·작성자 정렬은 별도 요청이므로 위상 순서를 보장하지 않습니다.
- 직접 구현한 병합 정렬은 평균·최악 O(n log n), 추가 공간 O(n), 동점에 왼쪽 항목을 먼저 선택하는 안정 정렬입니다. 날짜·작성자 동률은 생성 순을 유지합니다. sorted/list.sort를 사용하지 않습니다.
- PATH는 부모·자식 연결을 모두 순회하는 BFS입니다. 인접 해시를 직접 병합 정렬해 사전순 방문하므로 같은 길이 경로 중 전체 hash 경로 문자열이 가장 작은 것을 선택합니다. 고정 폭 식별자라 토큰·전체 문자열 비교가 일치합니다. 복잡도는 O(V+E+Σ d(v) log d(v)), 공간 O(V+E).
- 조상 DFS는 중복을 제거하며 결과 표시만 정렬합니다. 시작 자신은 제외합니다.
- 역색인은 메시지의 split/lower 토큰과 작성자를 저장 시 갱신합니다. 조회는 해시 인덱스 평균 O(1)+결과 수 O(k)이며 전체 커밋을 훑지 않습니다. 검색 인자가 여러 단어일 때는 전체 문자열을 하나의 검색 키로 취급하므로 단일 공백 토큰 검색에만 일치합니다.

## 확인할 질문

브랜치가 파일 복사와 다른 이유는? 부모를 먼저 보이는 LOG는 최신순과 어떻게 다른가? BFS가 최단 경로인 이유는? 역색인을 만들 때와 검색할 때 비용은 어떻게 나뉘는가?

실제 검사·CLI 기록은 evidence에서 확인합니다. 코디세이 공식 평가 요청은 별도 단계입니다. MERGE 외 추가 보너스(파일 diff·복수 정렬 성능 비교)는 이번 필수 범위에 포함하지 않았습니다.

## 커밋 그래프의 방향·정렬·식별자 변경

| 객체 | 책임과 값의 소유권 |
| --- | --- |
| Repository | 브랜치 이름에서 HEAD 해시로 가는 매핑, 커밋과 인덱스를 소유 |
| 논리상 Branch | 이 구현에서는 별도 클래스 없이 이름과 가리키는 해시로 표현 |
| Commit | 변경 불가능한 작성자·메시지·시각·부모 튜플 |

새 프로세스의 main HEAD는 None이며 저장소는 메모리에서 시작합니다. 실행을 다시 하면 이전 커밋을 복원하지 않습니다. CLI BRANCH는 공백 없는 이름을 입력하며 같은 이름은 거부합니다. PATH는 기존 커밋의 12자리 16진 식별자 두 개를 받습니다. 없는 해시는 Unknown commit, 인자 개수가 틀리면 Invalid args를 표시합니다. ANCESTORS는 시작 커밋 자신을 제외하고 해시 사전순으로 반환합니다. SEARCH의 키워드는 공백으로 분리해 소문자로 비교하고 같은 커밋 안의 중복 토큰은 제거합니다. 인덱스의 커밋 순서는 삽입 순이며 여러 토큰을 지원하려면 후보 목록을 교집합(모두 포함) 또는 합집합(하나 이상 포함)으로 합친 뒤 정책을 표시합니다.

현재 무방향 BFS는 부모→자식과 자식→부모를 모두 따라가 공통 부모를 지나는 다른 브랜치 사이의 최단 경로도 찾습니다. A에서 갈라진 B와 C는 B→A→C가 가능합니다. **부모 방향 전용** 탐색은 조상 추적에 적합하며 B→A는 가능하지만 B→C와 A→B는 불가합니다. BFS의 최단성은 허용된 방향의 경로에 대해서만 유지됩니다.

기본 LOG는 부모를 먼저 내보내며, Kahn 알고리즘의 준비 큐에서 초기 준비 순서와 자식 발견 순서가 동점을 결정합니다. 현행 SORT AUTHOR는 안정 병합 정렬로 저자별 보기라 위상 순서를 보장하지 않습니다. 두 조건을 함께 만족시키려면 **진입 차수 0으로 준비된 정점만** 후보로 두고 (author.casefold(), 생성 순번, 해시) 복합 키의 우선순위 큐에서 하나씩 꺼냅니다. 부모 A가 저자 Z이고 자식 B가 저자 A여도 A를 먼저 출력해야 합니다. 독립 정점끼리만 저자 기준을 적용하고, 부모가 늦게 처리되는 병합 사례와 동률에서 회귀 검증합니다.

| ID 방식 | 재현성·시험 | 충돌과 대안 |
| --- | --- | --- |
| 현재 증가 카운터 | 같은 세션 입력 순서에서 같은 번호. 날짜/메시지가 달라도 세션을 다시 시작하면 번호를 재사용 | 같은 세션에서는 새 ID 유일. 여러 세션의 저장소를 합치는 ID로는 부족 |
| 전체 SHA-256 | 부모 순서·메시지·저자·시각을 고정 정규 인코딩하면 재현 가능. 고정 시각을 주입한 테스트가 필요 | 전체 값 보관, 접두 검색 시 둘 이상이면 모호성 표시. 동일 입력과 우연한 충돌은 원본 비교 |
| 짧은 해시 | 화면에서는 읽기 쉬우나 절단 길이에 따라 충돌률이 커짐 | 저장은 전체 해시, 표시는 구분 가능한 길이만 제공 |

존재하는 부모만 연결해 순환을 예방하고 비정상 그래프는 Cycle detected로 알립니다. 인덱스는 평균 상수 시간에 후보를 받으며 해시 충돌이 극단적이면 최악 선형으로 악화됩니다. 규모가 커지면 조회용 역색인과 준비 정점 우선순위 큐부터 검토합니다.
