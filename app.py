from src.fire_law_bot import FireLawMatcher, FireLawExplainer


def main() -> None:
    matcher = FireLawMatcher(data_path="data/fire_laws.json")
    explainer = FireLawExplainer()

    print("=== 소방 법령 자동 연결 AI 도우미 (종료하려면 q 입력) ===")
    while True:
        user_question = input("\n소방 관련 질문을 입력하세요: ").strip()
        if not user_question:
            continue
        if user_question.lower() in {"q", "quit", "exit"}:
            print("프로그램을 종료합니다.")
            break

        matched = matcher.match(user_question, top_k=2)
        print("\n" + explainer.explain(user_question, matched))


if __name__ == "__main__":
    main()