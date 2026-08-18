import json

# 카테고리 상수
CATEGORIES = ["텍스트 생성", "이미지 생성", "영상 생성", "페르소나", "자동화", "기타"]
DATA_FILE = "prompts.json"

# 프롬프트 데이터 (프로그램 실행 중에만 유지)
prompts = [
    {
        "title": "지친 직장인 (문제 제시 씬)",
        "content": "어두운 사무실에서 모니터를 바라보는 지친 직장인, 화면에는 반복되는 데이터와 코드가 가득함, 무겁고 피곤한 분위기, 파란빛 조명, 영화적 구도, 고화질",
        "category": "영상 생성",
        "favorite": False,
        "views": 0
    },
    {
        "title": "협업하는 팀 (해결 씬)",
        "content": "A cinematic medium-wide shot of a productive team collaborating around a computer in a modern, open-plan office. One man sits in front of the screen, gesturing toward the monitor and typing. Two and more colleagues (diverse group, mixed gender) stand around him, leaning in closely, looking at the display with focused, enthusiastic expressions. They are actively discussing, laughing, and sharing ideas, pointing at elements on the screen, creating an uplifting and optimistic problem-solving atmosphere. Bright, natural daylight streams in from large windows, illuminating the office and creating soft highlights. Colorful office decor in the background (bookshelves, plants, whiteboards) is softly blurred. Natural skin tones, warm, cozy lighting, realistic film grain, captured in ultra-high definition, photorealistic, 4K resolution. Smooth handheld camera motion panning slightly to follow the interaction.",
        "category": "영상 생성",
        "favorite": True,
        "views": 0
    },
    {
        "title": "항해하는 돛단배 (비전 씬)",
        "content": "A cinematic wide shot of a small wooden sailboat gracefully sailing forward through gentle golden waves on a vast, sunlit ocean that stretches infinitely to the horizon. Warm morning sunlight brilliantly reflects on the undulating water, creating a hopeful and uplifting atmosphere. The camera performs a smooth push-forward motion, tracking the boat. Bright colors, soft lens flare, highly detailed water texture, photorealistic, 4K resolution. (Audio: No music, background music removed, realistic ocean waves and sailing sound effects only, high quality SFX)",
        "category": "영상 생성",
        "favorite": False,
        "views": 0
    },
    {
        "title": "Codyssey 로고 애니메이션",
        "content": "A futuristic metallic chrome \"Codyssey\" logo slowly transforms and lands into its final form, metallic particles dissolve and settle, glowing grid lines fade away, logo becomes clean and solid, smooth cinematic transition, dark background, slow and elegant motion, high quality",
        "category": "영상 생성",
        "favorite": False,
        "views": 0
    }
]

def show_menu():
    print("\n=== 나만의 프롬프트 관리 ===")
    print("1. 프롬프트 추가")
    print("2. 프롬프트 목록")
    print("3. 카테고리별 조회")
    print("4. 프롬프트 검색")
    print("5. 프롬프트 상세 보기")
    print("6. 즐겨찾기 관리")
    print("7. 즐겨찾기 목록")
    print("8. 프롬프트 수정")
    print("9. 프롬프트 삭제")
    print("10. 인기 프롬프트 (조회수 순)")
    print("11. 파일로 저장")
    print("12. 파일에서 불러오기")
    print("13. Markdown 내보내기")
    print("0. 종료")

def input_required(label):
    while True:
        value = input(label).strip()
        if value:
            return value
        print("값을 입력해주세요.")


def select_category():
    print("\n카테고리 선택:")
    for i, name in enumerate(CATEGORIES, 1):
        print(f"{i}) {name}")
    print("0) 직접 입력")

    while True:
        choice = input("선택: ").strip()
        if choice == "0":
            return input_required("카테고리 입력: ")
        if choice.isdigit() and 1 <= int(choice) <= len(CATEGORIES):
            return CATEGORIES[int(choice) - 1]
        print("잘못된 번호입니다.")


def add_prompt():
    print("\n=== 프롬프트 추가 ===")
    title = input_required("제목: ")
    content = input_required("내용: ")
    category = select_category()

    prompts.append({
        "title": title,
        "content": content,
        "category": category,
        "favorite": False,
        "views": 0
    })
    print("\n프롬프트가 추가되었습니다!")

def show_list():
    print("\n=== 프롬프트 목록 ===")
    if not prompts:
        print("등록된 프롬프트가 없습니다.")
        return
    for i, p in enumerate(prompts, 1):
        star = " ⭐" if p["favorite"] else ""
        print(f"{i}. [{p['category']}] {p['title']}{star}")
    print(f"\n총 {len(prompts)}개의 프롬프트")

def print_prompts(items):
    for i, p in enumerate(items, 1):
        star = " ⭐" if p["favorite"] else ""
        print(f"{i}. [{p['category']}] {p['title']}{star}")
    print(f"\n총 {len(items)}개의 프롬프트")


def show_by_category():
    print("\n=== 카테고리별 조회 ===")
    for i, name in enumerate(CATEGORIES, 1):
        print(f"{i}) {name}")

    choice = input("선택: ").strip()
    if not (choice.isdigit() and 1 <= int(choice) <= len(CATEGORIES)):
        print("잘못된 번호입니다.")
        return

    category = CATEGORIES[int(choice) - 1]
    found = [p for p in prompts if p["category"] == category]

    if not found:
        print(f"\n[{category}] 카테고리에 프롬프트가 없습니다.")
        return

    print(f"\n[{category}] 카테고리 프롬프트:")
    print_prompts(found)

def search_prompt():
    print("\n=== 프롬프트 검색 ===")
    keyword = input_required("검색어: ").lower()

    found = [p for p in prompts
             if keyword in p["title"].lower() or keyword in p["content"].lower()]

    if not found:
        print("\n검색 결과가 없습니다.")
        return

    print("\n검색 결과:")
    print_prompts(found)

def show_detail():
    print("\n=== 프롬프트 상세 보기 ===")
    if not prompts:
        print("등록된 프롬프트가 없습니다.")
        return

    num = input("번호 입력: ").strip()
    if not (num.isdigit() and 1 <= int(num) <= len(prompts)):
        print("잘못된 번호입니다.")
        return

    p = prompts[int(num) - 1]
    p["views"] += 1
    line = "-" * 30
    print(f"\n{line}")
    print(f"제목: {p['title']}")
    print(f"카테고리: {p['category']}")
    print(f"즐겨찾기: {'⭐' if p['favorite'] else '없음'}")
    print(f"조회수: {p['views']}")
    print(line)
    print("내용:")
    print(p["content"])
    print(line)

def edit_prompt():
    print("\n=== 프롬프트 수정 ===")
    if not prompts:
        print("등록된 프롬프트가 없습니다.")
        return

    print_prompts(prompts)
    num = input("\n수정할 번호 입력: ").strip()
    if not (num.isdigit() and 1 <= int(num) <= len(prompts)):
        print("잘못된 번호입니다.")
        return

    p = prompts[int(num) - 1]
    print("\n(빈 값으로 두면 기존 내용이 유지됩니다)")

    title = input(f"제목 [{p['title']}]: ").strip()
    if title:
        p["title"] = title

    content = input("내용 (수정하려면 입력): ").strip()
    if content:
        p["content"] = content

    if input("카테고리를 변경하시겠습니까? (y/n): ").strip().lower() == "y":
        p["category"] = select_category()

    print("\n프롬프트가 수정되었습니다!")

def delete_prompt():
    print("\n=== 프롬프트 삭제 ===")
    if not prompts:
        print("등록된 프롬프트가 없습니다.")
        return

    print_prompts(prompts)
    num = input("\n삭제할 번호 입력: ").strip()
    if not (num.isdigit() and 1 <= int(num) <= len(prompts)):
        print("잘못된 번호입니다.")
        return

    p = prompts[int(num) - 1]
    if input(f"'{p['title']}'을(를) 삭제하시겠습니까? (y/n): ").strip().lower() != "y":
        print("삭제를 취소했습니다.")
        return

    prompts.pop(int(num) - 1)
    print("\n프롬프트가 삭제되었습니다.")

def show_top_viewed():
    print("\n=== 인기 프롬프트 (조회수 순) ===")
    if not prompts:
        print("등록된 프롬프트가 없습니다.")
        return

    ranked = sorted(prompts, key=lambda p: p["views"], reverse=True)
    for i, p in enumerate(ranked[:5], 1):
        star = " ⭐" if p["favorite"] else ""
        print(f"{i}. [{p['category']}] {p['title']}{star} - 조회수 {p['views']}")

def toggle_favorite():
    print("\n=== 즐겨찾기 관리 ===")
    if not prompts:
        print("등록된 프롬프트가 없습니다.")
        return

    print_prompts(prompts)
    num = input("\n프롬프트 번호 입력: ").strip()
    if not (num.isdigit() and 1 <= int(num) <= len(prompts)):
        print("잘못된 번호입니다.")
        return

    p = prompts[int(num) - 1]
    p["favorite"] = not p["favorite"]

    if p["favorite"]:
        print(f"\n'{p['title']}' 프롬프트를 즐겨찾기에 추가했습니다!")
    else:
        print(f"\n'{p['title']}' 프롬프트를 즐겨찾기에서 해제했습니다.")

def show_favorites():
    print("\n=== 즐겨찾기 목록 ===")
    found = [p for p in prompts if p["favorite"]]

    if not found:
        print("즐겨찾기한 프롬프트가 없습니다.")
        return

    print_prompts(found)

def save_data():
    try:
        with open(DATA_FILE, "w", encoding="utf-8") as f:
            json.dump(prompts, f, ensure_ascii=False, indent=2)
        print(f"\n{DATA_FILE} 파일에 저장되었습니다. (총 {len(prompts)}개)")
    except Exception as e:
        print(f"\n저장 실패: {e}")


def load_data():
    global prompts
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            prompts = json.load(f)
        print(f"\n{DATA_FILE} 파일을 불러왔습니다. (총 {len(prompts)}개)")
    except FileNotFoundError:
        print(f"\n{DATA_FILE} 파일이 없습니다. 기본 데이터를 사용합니다.")
    except Exception as e:
        print(f"\n불러오기 실패: {e}")

def export_markdown():
    print("\n=== Markdown 내보내기 ===")
    if not prompts:
        print("등록된 프롬프트가 없습니다.")
        return

    used = []
    for p in prompts:
        if p["category"] not in used:
            used.append(p["category"])

    for category in used:
        items = [p for p in prompts if p["category"] == category]
        filename = f"prompts_{category.replace(' ', '_')}.md"

        try:
            with open(filename, "w", encoding="utf-8") as f:
                f.write(f"# {category}\n\n")
                for p in items:
                    star = " ⭐" if p["favorite"] else ""
                    f.write(f"## {p['title']}{star}\n\n")
                    f.write(f"- 조회수: {p['views']}\n\n")
                    f.write(f"```\n{p['content']}\n```\n\n")
            print(f"{filename} 생성 완료 ({len(items)}개)")
        except Exception as e:
            print(f"{filename} 생성 실패: {e}")

def main():
    load_data()
    while True:
        show_menu()
        choice = input("선택: ").strip()
        if choice == "0":
            print("프로그램을 종료합니다.")
            break
        elif choice == "1":
            add_prompt()
        elif choice == "2":
            show_list()
        elif choice == "3":
            show_by_category()
        elif choice == "4":
            search_prompt()
        elif choice == "5":
            show_detail()
        elif choice == "6":
            toggle_favorite()
        elif choice == "7":
            show_favorites()
        elif choice == "8":
            edit_prompt()
        elif choice == "9":
            delete_prompt()
        elif choice == "10":
            show_top_viewed()
        elif choice == "11":
            save_data()
        elif choice == "12":
            load_data()
        elif choice == "13":
            export_markdown()
        else:
            print("잘못된 번호입니다. 다시 선택해주세요.")

main()