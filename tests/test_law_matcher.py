import sys
from src.fire_law_bot import FireLawMatcher, FireLawExplainer


def test_smoke_control_match():
    matcher = FireLawMatcher(data_path="data/fire_laws.json")
    explainer = FireLawExplainer()

    results = matcher.match("부속실 제연설비 차압과 방연풍속 기준", top_k=1)
    assert len(results) == 1
    assert "501A" in results[0]["law_name"]

    explanation = explainer.explain("부속실 제연설비 기준", results)
    assert "0.7 m/s" in explanation


if sys.argv[0].endswith("test_law_matcher.py"):
    test_smoke_control_match()
    print("테스트 통과: 소방 법령 자동 매칭 정상 동작")
