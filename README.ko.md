# Task Breakdown

압도적이거나 모호해서 계속 미루는 일을, 지금 시작할 아주 작은 행동 하나와 범위가 제한된 체크리스트로 바꿉니다.

Task Breakdown은 별도 API 키나 작업 관리 서비스가 필요 없는 에이전트 스킬입니다. 현재 에이전트에서 실행 중인 모델을 그대로 사용합니다.

[English](README.md) | 한국어

## 무엇이 다른가

더 많은 도움이 더 긴 할 일 목록을 뜻해서는 안 됩니다. 분해 강도가 높아져도 한 번에 보여주는 범위는 최상위 3–7단계, 실제 행동 12개 이하로 유지합니다.

| 기능 | 효과 |
|---|---|
| 분해 강도 1–5 | 큰 경로 확인부터 한 동작 단위 지원까지 조절합니다 |
| 지금 시작 | 전체 계획보다 마찰이 낮은 첫 행동 하나를 먼저 줍니다 |
| 눈에 보이는 완료 조건 | 각 행동을 실제로 체크할 수 있게 만듭니다 |
| 점진적 공개 | 지금 필요한 범위만 보여주고 이후 세부 작업은 미룹니다 |
| 시간·우선순위 힌트 | 거짓 정밀도 없이 범위와 실행 순서를 표시합니다 |
| 안전 게이트 | 중요한 작업은 사실과 권한을 검증할 때까지 계획으로만 둡니다 |

## 설치

```sh
git clone https://github.com/robfold/task-breakdown.git
cd task-breakdown
mkdir -p ~/.agents/skills
cp -R skills/task-breakdown ~/.agents/skills/
```

스킬이 바로 나타나지 않으면 에이전트를 다시 시작하세요.

## 사용

```text
$task-breakdown 종합소득세 영수증 정리를 계속 미루고 있어. 분해 강도 5로 쪼개고 5분 안에 할 첫 행동부터 줘.
```

```text
$task-breakdown 다음 주 고객 워크숍 준비를 분해 강도 3 체크리스트로 만들고 예상 시간 범위와 우선순위를 표시해줘.
```

기본 출력은 `지금 시작`, 현재 체크리스트, 필요한 경우에만 가정과 안전 게이트를 포함하는 Markdown입니다.

## 분해 강도

| 강도 | 적합한 상황 |
|---|---|
| 1 | 주요 이정표만 보고 싶을 때 |
| 2 | 짧은 실행 계획이 필요할 때 |
| 3 | 실무용 체크리스트가 필요할 때 |
| 4 | 막막해서 시작 마찰을 낮춰야 할 때 |
| 5 | 현재 범위를 물리적·디지털 한 동작 수준까지 줄여야 할 때 |

## 검증

```sh
python3 -m unittest -v tests/test_skill.py
python3 /path/to/skill-creator/scripts/quick_validate.py skills/task-breakdown
```

## 영감과 독립성

이 프로젝트는 [Goblin Tools Magic ToDo](https://goblin.tools/ToDo)의 작업 분해 아이디어에서 영감을 받았습니다. Goblin Tools의 코드나 API를 사용하지 않은 독립 구현이며, Goblin Tools 또는 Skyhook BV와 제휴·승인 관계가 아닙니다. This independent project is not affiliated with Goblin Tools or Skyhook BV.

## 라이선스

MIT. Copyright (c) 2026 Rob.
