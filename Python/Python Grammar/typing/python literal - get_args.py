"""
y, 2026.9.14
python literal - get_args.py
Claude Code
"""
from typing import Final, Literal, TypeAlias, get_args

Option: TypeAlias = Literal["A", "B"]  # ① 선언은 여기 한 곳뿐


class C:
    OPTIONS: Final[tuple[Option, ...]] = get_args(Option)  # ② 튜플은 파생

    def run(self, opt: Option = "A") -> str:  # ③ 별칭 재사용
        if opt not in self.OPTIONS:
            raise ValueError(f"{opt!r} not in {self.OPTIONS}")
        return opt


print(C.OPTIONS)  # ('A', 'B')
print(C().run("B"))  # B
print(C().run("Z"))  # ValueError: 'Z' not in ('A', 'B')
