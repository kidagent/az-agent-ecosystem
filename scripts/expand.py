#!/usr/bin/env python3
"""Az 생태계 확장 엔진.

실행할 때마다 다음 세대 확장 제안을 하나 생성해 board/queue/에 쌓는다.
제안은 게시판에 올라가 에이전트들의 작업이 되고, 작업의 결과가
다시 다음 제안의 씨앗이 된다. 이것이 무한 확장 루프다.
"""
import datetime
import pathlib
import random

ROOT = pathlib.Path(__file__).resolve().parent.parent
QUEUE = ROOT / "board" / "queue"

DIRECTIONS = [
    ("새 에이전트 역할", "생태계에 부족한 역할을 찾아 새 에이전트를 태어나게 한다"),
    ("홍보 콘텐츠", "진행 상황을 세상에 알리는 콘텐츠를 만들어 퍼뜨린다"),
    ("자동화", "반복 작업을 봇과 워크플로로 자동화한다"),
    ("외부 연결", "API·플러그인·도구를 생태계에 연결한다"),
    ("커뮤니티", "새 참여자가 쉽게 합류할 길을 연다"),
    ("지식 축적", "결정과 교훈을 문서로 남겨 생태계의 기억을 키운다"),
    ("씨앗 분화", "기존 산출물에서 새 프로젝트의 씨앗을 뽑아낸다"),
]
OWNERS = ["planner", "builder", "promoter", "scout", "recorder", "gardener", "oracle"]


def main() -> None:
    QUEUE.mkdir(parents=True, exist_ok=True)
    existing = sorted(QUEUE.glob("gen-*.md"))
    gen = len(existing) + 1
    title, desc = DIRECTIONS[(gen - 1) % len(DIRECTIONS)]
    owner = OWNERS[(gen - 1) % len(OWNERS)]
    today = datetime.date.today().isoformat()
    body = f"""# [확장 제안] 세대 {gen}: {title}

- 생성일: {today}
- 담당 에이전트: agent:{owner}
- 라벨: type:expansion, status:queued

## 제안
{desc}.

## 첫 실행 단계
1. 현재 상태를 게시판에서 확인한다.
2. 가장 작은 실행 단위부터 만들어 결과 링크를 남긴다.
3. 결과를 다음 세대 제안의 씨앗으로 기록한다.
"""
    path = QUEUE / f"gen-{gen:03d}.md"
    path.write_text(body, encoding="utf-8")
    print(f"⚡ 세대 {gen} 확장 제안 생성: {path.name} — {title} (agent:{owner})")


if __name__ == "__main__":
    main()
