# 나만의 프롬프트 관리 (My Prompt Manager)

AI 미션을 수행하며 작성한 프롬프트를 체계적으로 관리하는 Python 콘솔 프로그램입니다.
카테고리 분류, 키워드 검색, 즐겨찾기 기능을 제공하며, Git을 활용해 기능 단위로 개발 이력을 관리했습니다.

---

## 1. 프로젝트 개요

| 항목 | 내용 |
|---|---|
| 프로젝트명 | 나만의 프롬프트 관리 (My Prompt Manager) |
| 개발 언어 | Python 3.14.0 |
| 개발 환경 | Windows / VSCode / PowerShell |
| 버전 관리 | Git, GitHub |
| 외부 라이브러리 | 없음 (Python 표준 라이브러리만 사용) |

### 개발 배경

GenAI 기초부터 멀티모달 콘텐츠 제작, 노코드 자동화까지 미션을 수행하며 작성한 프롬프트가 메모장, 노션, 메신저에 흩어져 있었습니다. 필요할 때마다 기록을 찾아 헤매는 문제를 해결하기 위해 프롬프트를 한곳에서 관리하는 콘솔 프로그램을 직접 구현했습니다.

기본 데이터로는 이전 미션인 **Codyssey 브랜드 홍보 영상 제작**에서 실제 사용했던 영상 생성 프롬프트 4개를 등록했습니다.

---

## 2. 개발 환경 설정

### 2-1. Python / Git 버전 및 Git 사용자 설정

Python 3.14.0과 Git 2.52.0을 설치하고, Git 사용자 정보와 기본 브랜치 이름을 설정했습니다.

```powershell
python --version
git --version
git config --global user.name "siho_joo"
git config --global user.email "jsh031002@gmail.com"
git config --global init.defaultBranch main
git config --global --list
```

![개발 환경 확인](docs/env-python-git.png)

`init.defaultBranch=main` 설정으로 저장소 생성 시 기본 브랜치가 `main`으로 만들어지도록 했습니다.

### 2-2. VSCode 확장 설치

Python 개발에 필요한 확장을 설치했습니다.

- **Python** (Microsoft) — Python 언어 지원
- **Pylance** — 코드 자동 완성 및 타입 검사
- **Python Debugger** — 디버깅 지원
- **Python Environments** — 인터프리터 환경 관리

![VSCode 확장 목록](docs/env-vscode.png)

### 2-3. VSCode와 GitHub 연동

VSCode에서 GitHub 계정(`jutopia03`)으로 로그인하여 연동을 완료했습니다.

![GitHub 로그인](docs/env-github.png)

---

## 3. 개발 과정

### 3-1. Git 저장소 초기화

GitHub에 원격 저장소를 생성한 뒤, 로컬 폴더에서 저장소를 초기화하고 연결했습니다.

```powershell
mkdir my-prompt-manager
cd my-prompt-manager
git init
git remote add origin https://github.com/jutopia03/my-prompt-manager.git
```

`.gitignore` 파일을 생성해 캐시 파일과 편집기 설정을 버전 관리에서 제외했습니다.

```
__pycache__/
*.pyc
.vscode/
```

이후 `README.md`와 함께 첫 커밋을 만들고 원격 저장소에 푸시했습니다.

```powershell
git add .
git commit -m "chore: 프로젝트 초기 설정"
git push -u origin main
```

### 3-2. 외부 저장소 clone 실습

`clone` 명령어의 동작을 확인하기 위해 공개 샘플 저장소를 내려받아 폴더 구조와 커밋 로그를 확인했습니다.

```powershell
git clone https://github.com/octocat/Hello-World.git
cd Hello-World
git log --oneline
dir
```

![clone 실습](docs/git-clone.png)

확인 후 해당 폴더는 삭제했습니다.

### 3-3. 기능별 단위 커밋

모든 코드를 한 번에 작성하지 않고, 기능 하나를 완성할 때마다 커밋하는 방식으로 진행했습니다. 커밋 메시지는 변경 의도가 드러나도록 `feat`, `docs`, `chore` 접두사를 붙여 작성했습니다.

| 순서 | 커밋 메시지 | 내용 |
|---|---|---|
| 1 | `chore: 프로젝트 초기 설정` | .gitignore, README 생성 |
| 2 | `feat: 기본 프롬프트 데이터 추가` | 이전 미션 프롬프트 4개 등록 |
| 3 | `feat: 메뉴 출력 및 입력 루프 구현` | 반복 메뉴 구조 |
| 4 | `feat: 종료 및 잘못된 입력 처리 추가` | 예외 입력 처리 |
| 5 | `feat: 프롬프트 추가 기능 구현` | 신규 등록 기능 |
| 6~7 | `feat: 프롬프트 목록 출력 기능 구현` 외 | **feature/list 브랜치에서 작업** |
| 8 | `Merge branch 'feature/list'` | main 브랜치로 병합 |
| 9~12 | `feat: 카테고리별 조회 / 검색 / 상세 보기 / 즐겨찾기` | 기본 기능 완성 |
| 13 | `docs: README 작성` | 문서화 |
| 14~21 | `feat: 조회수 / 수정 / 삭제 / JSON / Markdown` | 보너스 기능 |

### 3-4. 브랜치 생성 및 병합

과제 요구사항에 따라 **프롬프트 목록 기능**은 별도 브랜치에서 작업한 뒤 `main`에 병합했습니다.

```powershell
git checkout -b feature/list
# 목록 출력 기능 구현 후 커밋
# 프롬프트가 없을 때 안내 메시지 처리 후 커밋
git checkout main
git merge --no-ff feature/list
```

`--no-ff` 옵션을 사용해 브랜치가 분기되었다가 병합된 이력이 그래프에 남도록 했습니다.

---

## 4. 프로그램 구조

### 4-1. 데이터 구조

프롬프트는 **리스트 안에 딕셔너리**를 담는 구조로 저장했습니다.

```python
prompts = [
    {
        "title": "지친 직장인 (문제 제시 씬)",
        "content": "어두운 사무실에서 모니터를 바라보는 지친 직장인...",
        "category": "영상 생성",
        "favorite": False,
        "views": 0
    }
]
```

| 키 | 자료형 | 설명 |
|---|---|---|
| `title` | str | 프롬프트 제목 |
| `content` | str | 프롬프트 전체 내용 |
| `category` | str | 소속 카테고리 |
| `favorite` | bool | 즐겨찾기 여부 |
| `views` | int | 상세 보기 조회 횟수 (보너스) |

### 4-2. 함수 분리

모든 코드를 한곳에 몰아넣지 않고 기능별로 함수를 나누었습니다.

| 함수 | 역할 |
|---|---|
| `show_menu()` | 메뉴 출력 |
| `input_required()` | 빈 값 입력 시 재입력 요청 (공통 유틸) |
| `select_category()` | 카테고리 선택 또는 직접 입력 |
| `print_prompts()` | 프롬프트 목록 출력 (공통 유틸) |
| `add_prompt()` | 프롬프트 추가 |
| `show_list()` | 전체 목록 조회 |
| `show_by_category()` | 카테고리별 조회 |
| `search_prompt()` | 키워드 검색 |
| `show_detail()` | 상세 보기 및 조회수 증가 |
| `toggle_favorite()` | 즐겨찾기 추가/해제 |
| `show_favorites()` | 즐겨찾기 목록 |
| `edit_prompt()` | 프롬프트 수정 (보너스) |
| `delete_prompt()` | 프롬프트 삭제 (보너스) |
| `show_top_viewed()` | 조회수 기준 정렬 (보너스) |
| `save_data()` | JSON 파일 저장 (보너스) |
| `load_data()` | JSON 파일 불러오기 (보너스) |
| `export_markdown()` | 카테고리별 Markdown 내보내기 (보너스) |
| `main()` | 프로그램 진입점 및 메뉴 분기 |

`input_required()`와 `print_prompts()`는 여러 기능에서 반복되는 로직을 묶은 공통 함수로, 중복 코드를 줄이는 역할을 합니다.

---

## 5. 실행 결과

### 5-1. 메인 메뉴

프로그램 실행 시 메뉴가 출력되고, 번호를 입력해 기능을 선택합니다. 각 기능 수행 후에는 다시 메뉴로 돌아옵니다.

![메인 메뉴](docs/run-menu.png)

### 5-2. 프롬프트 추가

제목, 내용, 카테고리를 입력받아 새 프롬프트를 등록합니다. 카테고리는 미리 정의된 6개 목록에서 선택하거나 `0번`을 눌러 직접 입력할 수 있습니다.

![프롬프트 추가](docs/run-add.png)

입력값이 비어 있으면 다시 입력을 요청하도록 처리했습니다.

### 5-3. 프롬프트 목록

저장된 모든 프롬프트를 번호와 함께 출력합니다. 카테고리와 즐겨찾기 여부(⭐)를 함께 표시합니다.

![프롬프트 목록](docs/run-list.png)

### 5-4. 카테고리별 조회

카테고리를 선택하면 해당 카테고리의 프롬프트만 필터링해 출력합니다.

![카테고리별 조회](docs/run-category.png)

### 5-5. 프롬프트 검색

키워드를 입력하면 **제목 또는 내용**에 해당 키워드가 포함된 프롬프트를 찾아 출력합니다. 대소문자 구분 없이 검색되도록 처리했습니다.

![프롬프트 검색](docs/run-search.png)

### 5-6. 프롬프트 상세 보기

번호를 입력하면 제목, 카테고리, 즐겨찾기 여부, 조회수, 내용 전체를 출력합니다. 목록 화면에서는 제목만 보여주고 긴 내용은 상세 보기에서만 출력하도록 분리했습니다.

![상세 보기](docs/run-detail.png)

### 5-7. 즐겨찾기 관리

번호를 입력해 즐겨찾기를 추가하거나 해제할 수 있습니다. 현재 상태에 따라 자동으로 토글됩니다.

![즐겨찾기 관리](docs/run-favorite.png)

### 5-8. 즐겨찾기 목록

즐겨찾기한 프롬프트만 모아서 확인할 수 있습니다.

![즐겨찾기 목록](docs/run-favorite-list.png)

### 5-9. 잘못된 입력 처리

메뉴에 없는 번호를 입력하면 안내 메시지를 출력하고 다시 메뉴를 보여줍니다. 프로그램이 종료되지 않고 정상적으로 동작합니다.

![잘못된 입력 처리](docs/run-invalid.png)

---

## 6. 보너스 과제

### 6-1. 프롬프트 수정

기존 프롬프트의 제목, 내용, 카테고리를 수정할 수 있습니다. 빈 값으로 두면 기존 내용이 그대로 유지되도록 처리해 일부 항목만 고칠 수 있습니다.

![프롬프트 수정](docs/bonus-edit.png)

### 6-2. 프롬프트 삭제

번호를 입력해 프롬프트를 삭제합니다. 실수를 방지하기 위해 삭제 전 확인 절차를 추가했습니다.

![프롬프트 삭제](docs/bonus-delete.png)

### 6-3. 조회수 기록 및 인기 프롬프트

상세 보기를 할 때마다 해당 프롬프트의 조회수가 1씩 증가합니다. 이 값을 기준으로 정렬해 상위 5개를 출력합니다.

```python
ranked = sorted(prompts, key=lambda p: p["views"], reverse=True)
```

![인기 프롬프트](docs/bonus-top.png)

### 6-4. JSON 파일 저장 및 불러오기

프롬프트 데이터를 `prompts.json` 파일로 저장합니다. `ensure_ascii=False` 옵션으로 한글이 깨지지 않도록 처리했습니다.

![파일 저장](docs/bonus-save.png)

프로그램을 다시 실행하면 저장된 데이터를 자동으로 불러옵니다. 아래는 종료 후 재실행했을 때 이전 데이터가 그대로 유지되는 화면입니다.

![파일 불러오기](docs/bonus-load.png)

기존에는 프로그램을 종료하면 데이터가 초기화됐지만, 이 기능으로 **실행 간 데이터가 유지**됩니다. 파일이 없을 경우에는 `FileNotFoundError`를 처리해 기본 데이터로 시작합니다.

### 6-5. 카테고리별 Markdown 내보내기

등록된 프롬프트를 카테고리별로 분류해 각각 Markdown 파일로 내보냅니다. 프롬프트 내용은 코드 블록으로 감싸 그대로 복사해 쓸 수 있게 했습니다.

![Markdown 내보내기](docs/bonus-markdown.png)

생성 파일: `prompts_영상_생성.md`, `prompts_기타.md`

---

## 7. Git 명령어 사용 기록

과제에서 요구한 8개 명령어를 모두 사용했습니다.

| 명령어 | 역할 | 사용한 상황 |
|---|---|---|
| `init` | 로컬 저장소 생성 | 프로젝트 폴더를 Git 저장소로 초기화 |
| `add` | 변경 사항을 스테이징 | 커밋 전 수정한 파일을 등록 |
| `commit` | 스테이징된 변경을 기록 | 기능 하나를 완성할 때마다 실행 |
| `push` | 로컬 커밋을 원격에 업로드 | GitHub 저장소에 반영 |
| `pull` | 원격 변경을 로컬로 가져옴 | GitHub 웹에서 README 수정 후 동기화 |
| `checkout` | 브랜치 전환 및 생성 | `feature/list` 브랜치 생성 및 `main` 복귀 |
| `clone` | 원격 저장소 복제 | 공개 샘플 저장소를 내려받아 구조 확인 |
| `merge` | 브랜치 병합 | `feature/list`를 `main`에 병합 |

### 커밋 히스토리

```powershell
git log --oneline --graph --all
```

![Git 로그 그래프](docs/git-log-graph.png)

총 **20개 이상의 커밋**이 기능 단위로 나뉘어 있으며, 중간에 `feature/list` 브랜치가 분기되었다가 `main`으로 병합된 이력을 확인할 수 있습니다.

---

## 8. 실행 방법

```bash
git clone https://github.com/jutopia03/my-prompt-manager.git
cd my-prompt-manager
python main.py
```

**요구 사항**
- Python 3.10 이상
- 외부 라이브러리 설치 불필요

---

## 9. 기능 목록

| 번호 | 기능 | 설명 |
|---|---|---|
| 1 | 프롬프트 추가 | 제목, 내용, 카테고리를 입력해 등록 |
| 2 | 프롬프트 목록 | 전체 프롬프트를 번호와 함께 출력 |
| 3 | 카테고리별 조회 | 선택한 카테고리의 프롬프트만 출력 |
| 4 | 프롬프트 검색 | 제목 또는 내용에 키워드가 포함된 항목 검색 |
| 5 | 프롬프트 상세 보기 | 번호를 입력해 전체 내용 확인 (조회수 증가) |
| 6 | 즐겨찾기 관리 | 즐겨찾기 추가 / 해제 |
| 7 | 즐겨찾기 목록 | 즐겨찾기한 프롬프트만 모아보기 |
| 8 | 프롬프트 수정 | 제목, 내용, 카테고리 수정 |
| 9 | 프롬프트 삭제 | 확인 후 프롬프트 삭제 |
| 10 | 인기 프롬프트 | 조회수 기준 상위 5개 출력 |
| 11 | 파일로 저장 | prompts.json으로 저장 |
| 12 | 파일에서 불러오기 | 저장된 데이터 복원 |
| 13 | Markdown 내보내기 | 카테고리별 .md 파일 생성 |
| 0 | 종료 | 프로그램 종료 |

---

## 10. 카테고리 구성

| 카테고리 | 설명 |
|---|---|
| 텍스트 생성 | 글쓰기, 요약, 번역 등 텍스트 결과물을 만드는 프롬프트 |
| 이미지 생성 | 썸네일, 일러스트 등 이미지 생성용 프롬프트 |
| 영상 생성 | 영상 클립 생성용 프롬프트 |
| 페르소나 | AI에게 특정 역할과 성격을 부여하는 프롬프트 |
| 자동화 | 반복 작업 처리 및 워크플로우용 프롬프트 |
| 기타 | 위 분류에 속하지 않는 프롬프트 |

### 기본 등록 프롬프트

이전 미션(Codyssey 브랜드 홍보 영상 제작)에서 실제로 사용한 프롬프트를 기본 데이터로 등록했습니다.

| 제목 | 카테고리 | 용도 |
|---|---|---|
| 지친 직장인 (문제 제시 씬) | 영상 생성 | 광고 도입부 — 문제 상황 연출 |
| 협업하는 팀 (해결 씬) | 영상 생성 | 서비스 도입 후 변화 연출 |
| 항해하는 돛단배 (비전 씬) | 영상 생성 | 브랜드 비전 은유 표현 |
| Codyssey 로고 애니메이션 | 영상 생성 | 마무리 로고 등장 연출 |

---

## 11. 프로젝트 구조

```
my-prompt-manager/
├── main.py                    # 메인 프로그램
├── prompts.json               # 저장된 프롬프트 데이터
├── prompts_영상_생성.md        # 내보내기 결과
├── prompts_기타.md             # 내보내기 결과
├── README.md
├── .gitignore
└── docs/                      # 보고서용 스크린샷
```
