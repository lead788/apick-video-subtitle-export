#!/usr/bin/env python3
"""유튜브 자막 내보내기 — 영상의 자막을 내려받아 텍스트 파일로 저장합니다. 회의록·요약·번역 전처리에 씁니다."""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

from apick_lib.engine import main  # noqa: E402


def run():
    with open(os.path.join(HERE, "recipe.json"), encoding="utf-8") as fh:
        recipe = json.load(fh)
    return main(recipe, sys.argv[1:])


if __name__ == "__main__":
    sys.exit(run())
