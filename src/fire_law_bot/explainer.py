class FireLawExplainer:
    def explain(self, query: str, matched_laws: list[dict]) -> str:
        if not matched_laws:
            return "질문을 입력해 주세요. 관련된 소방 법령 및 기술기준을 찾아 설명해 드립니다."

        main_law = matched_laws[0]
        output = [
            f"[입력 질문] {query}",
            f"[연결 법령] {main_law['law_name']} - {main_law['article']} (유사도: {main_law['similarity']})",
            f"[법령 내용] {main_law['content']}",
            f"[해설] 위 기준에 따르면 '{main_law['article']}' 항목이 직접 관련됩니다. "
            f"실제 설계·점검 시 대상 건축물 용도와 예외 규정을 함께 확인해야 합니다.",
        ]

        if len(matched_laws) > 1:
            output.append("\n[함께 볼 조항]")
            for extra in matched_laws[1:]:
                output.append(f"- {extra['law_name']} ({extra['article']}): {extra['content']}")

        return "\n".join(output)