# Mini Git — 커밋의 연결을 살펴보는 프로그램

강준권 · 코디세이 본과정 5-3 · 작성·실행 지원: 루미짱(Codex).
파일 본문을 추적하는 실제 Git이 아니라 커밋 메타데이터를 연결하는 Python 표준 라이브러리 프로그램입니다. 네트워크·영구 저장은 없고 종료하면 기록이 사라집니다.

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
